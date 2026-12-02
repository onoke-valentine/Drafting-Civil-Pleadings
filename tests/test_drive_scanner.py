import tempfile
import unittest
from portal.engine import Engine
from portal.drive import DriveScanner, PDF, FOLDER, MAX_DOWNLOAD

class FakeDrive:
    def __init__(self):
        self.calls = []
        self.version = '1'
        self.fail = False
    def children(self, folder):
        if folder == 'root':
            return iter([{'id':'sub','mimeType':FOLDER}, {'id':'huge','mimeType':PDF,'version':'1','size':str(MAX_DOWNLOAD+1)}])
        return iter([{'id':'file','mimeType':PDF,'version':self.version,'size':'100'}, {'id':'loop','mimeType':'text/plain'}])
    def download(self, file_id):
        self.calls.append(file_id)
        if self.fail:
            raise OSError('private details should not be recorded')
        return b'%PDF-contents-' + self.version.encode()

class ScannerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.engine = Engine(self.tmp.name, workers=2, extractor=lambda _: ('PLAINT', 1, 0))
        self.drive = FakeDrive()
        self.scanner = DriveScanner(self.engine, 'root', client_factory=lambda:self.drive)
    def tearDown(self):
        self.scanner.close()
        self.engine.close()
        self.tmp.cleanup()
    def wait(self):
        for future in list(self.engine.futures.values()):
            future.result(timeout=5)
    def test_recursive_import_deduplicate_and_revision(self):
        self.scanner.scan_once(); self.wait()
        self.assertEqual(self.scanner.status()['counts'], {'imported':1, 'too_large':1})
        self.assertEqual(self.engine.stats()['counts']['needs_review'], 1)
        self.assertEqual(self.engine.stats()['counts']['published'], 0)
        self.scanner.scan_once(); self.wait()
        self.assertEqual(self.drive.calls, ['file'])
        self.drive.version='2'; self.scanner.scan_once(); self.wait()
        self.assertEqual(self.drive.calls, ['file','file'])
        self.assertEqual(self.engine.stats()['total'], 2)
    def test_retry_without_sensitive_error(self):
        self.drive.fail=True
        self.scanner.scan_once()
        self.assertEqual(self.scanner.status()['counts']['retry'], 1)
        self.assertNotIn('private details', str(self.scanner.status()))
        self.drive.fail=False
        self.scanner.scan_once(); self.wait()
        self.assertEqual(self.scanner.status()['counts']['imported'], 1)
    def test_connection_failure(self):
        self.scanner.client_factory=lambda: (_ for _ in ()).throw(RuntimeError('secret'))
        self.scanner.scan_once()
        self.assertEqual(self.scanner.status()['state'], 'connection_error')
        self.assertNotIn('secret', str(self.scanner.status()))
    def test_folder_id_validation(self):
        with self.assertRaises(ValueError): DriveScanner(self.engine, "bad'query")
