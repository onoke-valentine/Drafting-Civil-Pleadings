"""Optional read-only Google Drive discovery for a long-running portal instance.

Credentials are resolved by Google Application Default Credentials locally, never
from HTTP requests, UI, source code or the job database. No publication occurs.
"""
import threading
import time

MAX_DOWNLOAD = 25 * 1024 * 1024
FOLDER = 'application/vnd.google-apps.folder'
PDF = 'application/pdf'


class DriveClient:
    def __init__(self):
        import google.auth
        from google.auth.transport.requests import AuthorizedSession
        credentials, _ = google.auth.default(scopes=['https://www.googleapis.com/auth/drive.readonly'])
        self.session = AuthorizedSession(credentials)

    def children(self, folder_id):
        page = None
        while True:
            params = {'q': "'%s' in parents and trashed = false" % folder_id,
                      'pageSize': 1000, 'fields': 'nextPageToken,files(id,mimeType,version,size)',
                      'supportsAllDrives': 'true', 'includeItemsFromAllDrives': 'true'}
            if page:
                params['pageToken'] = page
            response = self.session.get('https://www.googleapis.com/drive/v3/files', params=params, timeout=30)
            response.raise_for_status()
            result = response.json()
            yield from result.get('files', [])
            page = result.get('nextPageToken')
            if not page:
                break

    def download(self, file_id):
        response = self.session.get('https://www.googleapis.com/drive/v3/files/' + file_id,
                                    params={'alt': 'media', 'supportsAllDrives': 'true'},
                                    timeout=60, stream=True)
        try:
            response.raise_for_status()
            data = bytearray()
            for chunk in response.iter_content(65536):
                data.extend(chunk)
                if len(data) > MAX_DOWNLOAD:
                    raise ValueError('File exceeds the local import limit')
            return bytes(data)
        finally:
            response.close()


class DriveScanner:
    """Periodically import PDF revisions; private sources never become site content."""
    def __init__(self, engine, folder_id, interval=300, client_factory=DriveClient):
        if not folder_id or not all(c.isalnum() or c in '-_' for c in folder_id):
            raise ValueError('Invalid Drive folder ID')
        if interval < 10:
            raise ValueError('Drive scan interval must be at least 10 seconds')
        self.engine, self.folder_id, self.interval = engine, folder_id, interval
        self.client_factory = client_factory
        self.stop_event = threading.Event()
        self.lock = threading.Lock()
        self.state = 'starting'
        self.last_scan = None
        self.thread = None
        with self.engine.db() as db:
            db.execute('''CREATE TABLE IF NOT EXISTS drive_imports (
                file_id TEXT PRIMARY KEY, version TEXT NOT NULL,
                outcome TEXT NOT NULL, job_id TEXT, updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)''')

    def status(self):
        with self.lock:
            state, last = self.state, self.last_scan
        with self.engine.db() as db:
            rows = db.execute('SELECT outcome,COUNT(*) AS n FROM drive_imports GROUP BY outcome').fetchall()
        return {'state': state, 'last_scan': last, 'counts': {row['outcome']: row['n'] for row in rows},
                'interval_seconds': self.interval}

    def _record(self, file_id, version, outcome, job_id=None):
        with self.engine.db() as db:
            db.execute('''INSERT INTO drive_imports(file_id,version,outcome,job_id) VALUES(?,?,?,?)
                       ON CONFLICT(file_id) DO UPDATE SET version=excluded.version,
                       outcome=excluded.outcome,job_id=excluded.job_id,updated_at=CURRENT_TIMESTAMP''',
                       (file_id, version, outcome, job_id))

    def scan_once(self):
        with self.lock:
            self.state = 'scanning'
        try:
            client = self.client_factory()
            pending, visited = [self.folder_id], set()
            while pending and not self.stop_event.is_set():
                folder = pending.pop()
                if folder in visited:
                    continue
                visited.add(folder)
                for item in client.children(folder):
                    if self.stop_event.is_set():
                        break
                    file_id = item.get('id')
                    if not file_id or not all(c.isalnum() or c in '-_' for c in file_id):
                        continue
                    if item.get('mimeType') == FOLDER:
                        pending.append(file_id)
                        continue
                    if item.get('mimeType') != PDF:
                        continue
                    version = str(item.get('version', ''))
                    # A missing revision must never be silently treated as stable.
                    with self.engine.db() as db:
                        previous = db.execute('SELECT version,outcome FROM drive_imports WHERE file_id=?', (file_id,)).fetchone()
                    if version and previous and previous['version'] == version and previous['outcome'] in ('imported', 'too_large'):
                        continue
                    counts = self.engine.stats()['counts']
                    if counts['queued'] + counts['processing'] >= 2 * self.engine.workers:
                        with self.lock:
                            self.state = 'backpressure'
                            self.last_scan = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
                        return
                    try:
                        if int(item.get('size', '0')) > MAX_DOWNLOAD:
                            self._record(file_id, version, 'too_large')
                            continue
                        job_id, _ = self.engine.enqueue(client.download(file_id))
                        self._record(file_id, version, 'imported', job_id)
                    except ValueError:
                        self._record(file_id, version, 'needs_attention')
                    except Exception:
                        # Do not store private IDs, names, URLs or exception messages.
                        self._record(file_id, version, 'retry')
            with self.lock:
                self.state = 'stopped' if self.stop_event.is_set() else 'idle'
                self.last_scan = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
        except Exception:
            with self.lock:
                self.state = 'connection_error'
                self.last_scan = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())

    def start(self):
        if self.thread is not None:
            raise RuntimeError('Scanner already started')
        def run():
            while not self.stop_event.is_set():
                self.scan_once()
                self.stop_event.wait(self.interval)
        self.thread = threading.Thread(target=run, name='drive-discovery', daemon=True)
        self.thread.start()

    def close(self):
        self.stop_event.set()
        if self.thread:
            self.thread.join(timeout=70)
