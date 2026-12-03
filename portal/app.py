"""Local portal. Run: python -m portal.app"""
import hmac
import os
from pathlib import Path

from flask import Flask, abort, jsonify, render_template, request
from werkzeug.exceptions import RequestEntityTooLarge
from .engine import Engine
from .drive import DriveScanner

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 25 * 1024 * 1024


def create_app(data_dir=None, workers=None, extractor=None):
    app = Flask(__name__)
    app.config['MAX_CONTENT_LENGTH'] = MAX_BYTES + 256 * 1024
    opts = {'workers': workers if workers is not None else int(os.environ.get('PORTAL_WORKERS', '50'))}
    if extractor:
        opts['extractor'] = extractor
    engine = Engine(data_dir or os.environ.get('PORTAL_DATA_DIR', ROOT / '.portal-data'), **opts)
    app.extensions['document_engine'] = engine
    token = os.environ.get('PORTAL_TOKEN', '')
    folder = os.environ.get('DRIVE_FOLDER_ID', '')
    if folder:
        scanner = DriveScanner(engine, folder, interval=int(os.environ.get('DRIVE_SCAN_INTERVAL', '300')))
        app.extensions['drive_scanner'] = scanner
        scanner.start()

    @app.get('/')
    def index():
        return render_template('index.html', writes_enabled=bool(token))

    @app.get('/api/status')
    def status():
        result = engine.stats()
        guide_slugs = ('land-witness-statement', 'land-neighbour-witness', 'land-community-witness')
        guide_slugs += ('chattel-originating-summons', 'chattel-supporting-affidavit', 'family-investment-plaint', 'family-investment-evidence', 'disability-compensation-plaint', 'vehicle-dispute-defence', 'vehicle-dispute-reply', 'loan-dispute-plaint', 'vehicle-dispute-evidence', 'wrongful-arrest-plaint', 'land-sale-specific-performance', 'taxi-park-eviction-plaint', 'estate-bank-account-plaint', 'property-rates-recovery-plaint', 'vehicle-sale-fraud-plaint', 'construction-guarantee-plaint', 'bank-title-negligence-plaint', 'mistaken-transfer-plaint', 'title-processing-plaint', 'truck-hire-guarantee-plaint', 'dishonoured-cheque-summary-plaint', 'coerced-vehicle-transfer-plaint', 'employment-reference-defamation-plaint', 'utility-billing-detention-plaint', 'conditional-offer-employment-defence', 'project-funds-mismanagement-defence', 'fatal-road-accident-dependency-plaint', 'insurance-premium-summary-plaint', 'summary-suit-default-application', 'unpaid-vehicle-sale-price-plaint', 'mortgage-sale-notice-plaint', 'unpaid-parts-summary-plaint', 'execution-service-refund-plaint')
        result['source_guides_prepared'] = sum((ROOT / 'docs' / 'guides' / (slug + '.md')).exists() for slug in guide_slugs)
        scanner = app.extensions.get('drive_scanner')
        result['drive'] = scanner.status() if scanner else {'state': 'not_configured'}
        result['writes_enabled'] = bool(token)
        return jsonify(result)

    @app.post('/api/documents')
    def upload():
        if not token:
            return jsonify(error='Uploads are disabled. Set PORTAL_TOKEN before starting the portal.'), 503
        supplied = request.headers.get('X-Portal-Token', '')
        if not hmac.compare_digest(supplied, token):
            abort(403)
        uploaded = request.files.get('file')
        if not uploaded:
            return jsonify(error='Select one PDF file.'), 400
        content = uploaded.stream.read(MAX_BYTES + 1)
        if len(content) > MAX_BYTES:
            return jsonify(error='PDF exceeds 25 MB.'), 413
        try:
            job_id, created = engine.enqueue(content)
        except ValueError as exc:
            return jsonify(error=str(exc)), 400
        return jsonify(id=job_id, created=created), 202 if created else 200

    @app.errorhandler(RequestEntityTooLarge)
    def too_large(_exc):
        return jsonify(error='Request exceeds the upload limit.'), 413

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=8080, debug=False, threaded=True, use_reloader=False)
