import importlib.util
import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

AVAILABLE = importlib.util.find_spec('flask') and importlib.util.find_spec('pypdf')


@unittest.skipUnless(AVAILABLE, 'portal requires Flask and pypdf')
class PortalTests(unittest.TestCase):
    def setUp(self):
        from portal.app import create_app
        self.tmp = tempfile.TemporaryDirectory()
        self.token_patch = patch.dict(os.environ, {'PORTAL_TOKEN': 'test-token'})
        self.token_patch.start()
        self.app = create_app(self.tmp.name, workers=2, extractor=lambda _: ('PLAINTIFF WITNESS STATEMENT private content', 1, 0))
        self.client = self.app.test_client()

    def tearDown(self):
        self.app.extensions['document_engine'].close()
        self.token_patch.stop()
        self.tmp.cleanup()

    def test_upload_and_deduplication(self):
        def send():
            return self.client.post('/api/documents', headers={'X-Portal-Token':'test-token'}, data={'file': (io.BytesIO(b'%PDF-test content'), 'private-filename.pdf')}, content_type='multipart/form-data')
        self.assertEqual(send().status_code, 202)
        engine = self.app.extensions['document_engine']
        for future in list(engine.futures.values()):
            future.result(timeout=5)
        result = self.client.get('/api/status').get_json()
        self.assertEqual(result['counts']['needs_review'], 1)
        self.assertEqual(result['counts']['published'], 0)
        self.assertEqual(result['jobs'][0]['category'], 'Witness statement')
        self.assertNotIn('private content', str(result))
        self.assertNotIn('private-filename', str(result))
        self.assertEqual(send().get_json()['created'], False)
        self.assertEqual(len(list(Path(self.tmp.name, 'sources').glob('*'))), 1)

    def test_authorisation_and_invalid_pdf(self):
        response = self.client.post('/api/documents', data={'file': (io.BytesIO(b'%PDF-1'), 'file.pdf')})
        self.assertEqual(response.status_code, 403)
        response = self.client.post('/api/documents', headers={'X-Portal-Token':'test-token'}, data={'file': (io.BytesIO(b'bad'), 'file.pdf')})
        self.assertEqual(response.status_code, 400)

    def test_incomplete_extraction_never_published(self):
        engine = self.app.extensions['document_engine']
        engine.extractor = lambda _: ('some embedded text', 3, 2)
        job_id, _ = engine.enqueue(b'%PDF-partial')
        engine.futures[job_id].result(timeout=5)
        status = engine.stats()
        self.assertEqual(status['counts']['needs_attention'], 1)
        self.assertEqual(status['counts']['published'], 0)
        self.assertIn('OCR', status['jobs'][0]['error'])

    def test_ocr_classification_handles_lost_spaces(self):
        from portal.engine import classify
        self.assertEqual(classify('PLAINTIFFWITNESSSTATEMENT'), 'Witness statement')

    def test_worker_limit(self):
        from portal.engine import Engine
        with self.assertRaises(ValueError):
            Engine(self.tmp.name, workers=51)

    def test_dashboard(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Publishing is not connected', response.data)
        self.assertEqual(self.client.get('/api/status').get_json()['workers'], 2)

if __name__ == '__main__':
    unittest.main()
