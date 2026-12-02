"""Bounded concurrent ingestion. Source documents remain local and unpublished."""
import hashlib
from contextlib import contextmanager
import os
import re
import sqlite3
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from pypdf import PdfReader

MAX_WORKERS = 100
OCR_LOCK = threading.Lock()
OCR_ENGINE = None


def ocr_pages(path, indexes):
    """OCR image-only pages locally. Serialized because renderer is not thread-safe."""
    global OCR_ENGINE
    try:
        import pymupdf
        from rapidocr_onnxruntime import RapidOCR
    except ImportError as exc:
        raise PipelineError('Scanned pages require the optional OCR dependencies.') from exc
    with OCR_LOCK:
        if OCR_ENGINE is None:
            OCR_ENGINE = RapidOCR()
        results = {}
        with pymupdf.open(path) as doc:
            for page_index in indexes:
                page = doc[page_index]
                if page.rect.width > 4000 or page.rect.height > 4000:
                    raise PipelineError('A scan page exceeds the OCR size limit.')
                pix = page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5), alpha=False)
                lines, _ = OCR_ENGINE(pix.tobytes('png'))
                results[page_index] = '\n'.join(item[1] for item in (lines or []))
        return results


CATEGORIES = [
    ('Witness statement', re.compile(r'witness\s*statement', re.I)),
    ('Affidavit', re.compile(r'\baffidavit\b', re.I)),
    ('Written statement of defence', re.compile(r'\bwritten\s+statement\s+of\s+defen[cs]e\b', re.I)),
    ('Plaint', re.compile(r'\bplaint\b', re.I)),
    ('Notice of motion', re.compile(r'\bnotice\s+of\s+motion\b', re.I)),
]


def classify(text):
    for label, pattern in CATEGORIES:
        if pattern.search(text[:12000]):
            return label
    return 'Unclassified'


# Prefer actual document headings over keywords embedded in captions or body text.
# These are intentionally conservative: a scanner must not treat a mere mention
# of a plaint as a main pleading or publish an evidence summary as one.
HEADING_TYPES = [
    ('Supporting document', re.compile(r'^\s*(?:SUMMARY OF EVIDENCE|LIST OF (?:DOCUMENTS|WITNESSES|AUTHORITIES)|SCHEDULING NOTES|TRIAL BUNDLE|WITNESS\s*STATEMENT|AFFIDAVIT(?: IN SUPPORT)?)\s*[:.]*\s*$', re.I | re.M)),
    ('Originating summons', re.compile(r'^\s*ORIGINATING\s+SUMMONS\s*[:.]*\s*$', re.I | re.M)),
    ('Written statement of defence', re.compile(r'^\s*WRITTEN\s+STATEMENT\s+OF\s+DEFEN[CS]E\s*[:.]*\s*$', re.I | re.M)),
    ('Reply to defence', re.compile(r'^\s*REPLY\s+TO\s+(?:WRITTEN\s+STATEMENT\s+OF\s+)?DEFEN[CS]E\s*[:.]*\s*$', re.I | re.M)),
    ('Notice of motion', re.compile(r'^\s*NOTICE\s+OF\s+MOTION\s*[:.]*\s*$', re.I | re.M)),
    ('Plaint', re.compile(r'^\s*PLAINT\s*[:.]*\s*$', re.I | re.M)),
]


def main_document_kind(text):
    # Use the first recognised document heading: later annexures in a combined
    # PDF must not change its primary classification. Unknown OCR is not skipped.
    matches = [(m.start(), label) for label, pattern in HEADING_TYPES
               if (m := pattern.search(text[:12000]))]
    return min(matches, default=(0, 'Uncertain'))[1]


class PipelineError(Exception):
    pass


def extract_pdf(path):
    reader = PdfReader(path)
    if reader.is_encrypted:
        raise PipelineError('Encrypted PDF requires manual handling')
    if len(reader.pages) > 250:
        raise PipelineError('PDF exceeds the 250-page processing limit')
    chunks = [page.extract_text() or '' for page in reader.pages]
    missing = [i for i, chunk in enumerate(chunks) if not chunk.strip()]
    if missing:
        try:
            for index, value in ocr_pages(path, missing).items():
                chunks[index] = value
        except PipelineError:
            pass
    text = '\n\n'.join(chunks).strip()
    if not text:
        raise PipelineError('No text could be extracted. Check the scan and local OCR dependencies.')
    return text, len(reader.pages), sum(not chunk.strip() for chunk in chunks)


class Engine:
    """SQLite-backed job ledger with up to 100 concurrent extraction tasks."""
    def __init__(self, data_dir, workers=MAX_WORKERS, extractor=extract_pdf):
        if not 1 <= workers <= MAX_WORKERS:
            raise ValueError('Worker count must be between 1 and 100')
        self.root = Path(data_dir).resolve()
        self.root.mkdir(parents=True, exist_ok=True, mode=0o700)
        self.sources = self.root / 'sources'
        self.sources.mkdir(exist_ok=True, mode=0o700)
        self.db_path = self.root / 'jobs.sqlite3'
        self.workers = workers
        self.extractor = extractor
        self.pool = ThreadPoolExecutor(max_workers=workers, thread_name_prefix='document')
        self.futures = {}
        self.lock = threading.Lock()
        with self.db() as db:
            db.execute('''CREATE TABLE IF NOT EXISTS jobs (
                id TEXT PRIMARY KEY, digest TEXT UNIQUE NOT NULL,
                status TEXT NOT NULL, stage TEXT NOT NULL, category TEXT,
                pages INTEGER, missing_pages INTEGER, error TEXT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)''')
            db.execute("UPDATE jobs SET status='queued', stage='Awaiting worker', updated_at=CURRENT_TIMESTAMP WHERE status='processing'")
            jobs = db.execute("SELECT id FROM jobs WHERE status='queued'").fetchall()
        for job in jobs:
            self._submit(job['id'])

    @contextmanager
    def db(self):
        db = sqlite3.connect(self.db_path, timeout=30)
        db.row_factory = sqlite3.Row
        try:
            with db:
                yield db
        finally:
            db.close()

    def _set(self, job_id, **fields):
        allowed = {'status', 'stage', 'category', 'pages', 'missing_pages', 'error'}
        if not fields.keys() <= allowed:
            raise ValueError('Invalid job field')
        query = ', '.join(f'{key}=?' for key in fields)
        with self.db() as db:
            db.execute(f'UPDATE jobs SET {query}, updated_at=CURRENT_TIMESTAMP WHERE id=?', (*fields.values(), job_id))

    def enqueue(self, content):
        if not content.startswith(b'%PDF-'):
            raise ValueError('Only PDF files are accepted')
        digest = hashlib.sha256(content).hexdigest()
        job_id = uuid.uuid4().hex
        with self.lock, self.db() as db:
            existing = db.execute('SELECT id FROM jobs WHERE digest=?', (digest,)).fetchone()
            if existing:
                return existing['id'], False
            path = self.sources / (job_id + '.pdf')
            # The original name never enters the queue, database or published site.
            with path.open('xb') as stream:
                os.chmod(path, 0o600)
                stream.write(content)
            try:
                db.execute('INSERT INTO jobs(id,digest,status,stage) VALUES(?,?,?,?)', (job_id, digest, 'queued', 'Awaiting worker'))
            except Exception:
                path.unlink(missing_ok=True)
                raise
        self._submit(job_id)
        return job_id, True

    def _submit(self, job_id):
        self.futures[job_id] = self.pool.submit(self._process, job_id)

    def _process(self, job_id):
        try:
            self._set(job_id, status='processing', stage='Extracting text', error=None)
            text, pages, missing_pages = self.extractor(self.sources / (job_id + '.pdf'))
            self._set(job_id, stage='Classifying', pages=pages, missing_pages=missing_pages)
            category = main_document_kind(text)
            # Do not persist extracted source text or publish unreviewed case details.
            if missing_pages:
                self._set(job_id, status='needs_attention', stage='Incomplete extraction', category=category,
                          error=f'{missing_pages} page(s) had no extractable text; OCR is required.')
            elif category == 'Supporting document':
                self._set(job_id, status='excluded', stage='Supporting material excluded', category=category,
                          error='Excluded from main-pleading workflow; no document was published.')
            elif category == 'Uncertain':
                self._set(job_id, status='needs_attention', stage='Classification uncertain', category=category,
                          error='Could not confidently identify a main pleading. Inspect the source privately.')
            else:
                self._set(job_id, status='needs_review', stage='Main pleading identified', category=category,
                          error='Source-specific drafting, anonymisation and publishing are not configured; nothing was published.')
        except Exception as exc:
            # Library exceptions can contain private text or paths. Store only known safe messages.
            safe = str(exc) if isinstance(exc, PipelineError) else 'PDF processing failed. Inspect the source privately.'
            self._set(job_id, status='failed', stage='Processing failed', error=safe)

    def stats(self):
        with self.db() as db:
            rows = db.execute('SELECT status, COUNT(*) AS n FROM jobs GROUP BY status').fetchall()
            jobs = db.execute('''SELECT id,status,stage,category,pages,missing_pages,error,created_at,updated_at
                               FROM jobs ORDER BY created_at DESC, rowid DESC LIMIT 100''').fetchall()
        counts = {status: 0 for status in ('queued', 'processing', 'needs_review', 'needs_attention', 'excluded', 'failed', 'published')}
        for row in rows:
            counts[row['status']] = row['n']
        return {'counts': counts, 'total': sum(counts.values()), 'workers': self.workers,
                'jobs': [dict(row) for row in jobs],
                'drive': 'unavailable', 'ocr': 'local OCR when available', 'publishing': 'blocked'}

    def close(self):
        self.pool.shutdown(wait=True)
