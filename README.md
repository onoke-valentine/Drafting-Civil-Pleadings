# Drafting civil pleadings: Uganda

A Python checklist engine and Markdown drafting guides based on the [Uganda Judiciary Civil Proceedings examples](https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf). The examples cover pre-action notices, ordinary and summary suits, service, evidence, applications and supporting affidavits. [Browse the guides](docs/index.md); when GitHub Pages is enabled they are published at https://onoke-valentine.github.io/Drafting-Civil-Pleadings/.

**Important:** This is educational drafting support, not legal advice or a substitute for a lawyer. The examples may be outdated. Verify current Ugandan law, court forms, service requirements, deadlines, practice directions and citations before relying on them. Do not assume a sample deadline is current. Court-issued documents require issuance by the court; affidavits must be properly sworn or affirmed. Do not invent facts or submit unreviewed output.

## Run locally

Requires Python 3.9 or newer, with no external dependencies. From the repository root:

```sh
python -m civil_pleadings list
python -m civil_pleadings show plaint
python -m civil_pleadings check plaint example.json
python -m unittest discover -s tests
```

`example.json` is an object whose keys match the fields returned by `show`:

```json
{"court": "High Court at Kampala", "plaintiff": "A", "defendant": "B"}
```

The command prints missing fields as JSON. Exit status 0 means all prompts have nonempty values, 1 means prompts are missing, and 2 means invalid input. These are **presence checks only**: they do not check factual accuracy, legal sufficiency, jurisdiction, time limits or filing readiness. Fields such as “case number” and “court seal” may not exist until the registry issues process; use the checklist at the appropriate stage. Keep sensitive case information out of the repository; the program runs locally and does not transmit it.

## Publishing the guides

The included GitHub Actions workflow renders `docs/` to HTML and deploys the result to GitHub Pages on pushes to `main` and can also be run manually from the Actions tab. A repository administrator must enable Pages with **Source: GitHub Actions**, and the workflow must run successfully. A workflow on a feature branch alone does not publish the main branch automatically. Relative links work locally and on Pages. No legal source is vendored; consult the original PDF above.

## Scope and source

The source contains multiple related documents; each distinct example or variant has a separate guide, including the two types of service affidavit and the separate motion/affidavit pairs. Guidance adapts the sample structure rather than endorsing its dates, addresses, procedural statements or statutory references. The PDF extraction available for this project is limited to its first 30 pages; verify the original for additional material. Contributions should cite authoritative current sources and receive legal review.

## Templates for retrieval-assisted drafting

Every guide includes an annotated skeleton with paragraph-level filling directions. The corresponding structured records in [`docs/templates`](docs/templates) are also published alongside the guides. The single source of truth is `civil_pleadings/templates.py`; after changing it run `python scripts/update_guides.py` to regenerate the illustrations and JSON exports.

```sh
python -m civil_pleadings template plaint > plaint-template.json
python -m civil_pleadings render plaint example.json
```

Template schema 1.1 uses annexure field names; integrations using older field names must update their mappings. The versioned JSON record contains the document ID, jurisdiction, example-source URL, ordered sections, text with `{{field}}` placeholders, fields and paragraph-level drafting instructions. Use each section as a retrieval chunk with its document ID, section ID and source metadata. Retrieve verified, current legal material and case evidence separately; the example PDF is provenance for the skeleton, not authority for current law. The repository supplies templates, **not** a vector database, retrieval pipeline or AI model. Do not send confidential client data to an external model without appropriate safeguards.

`render` substitutes nonempty string values once and leaves all other placeholders intact. It does not generate missing facts or validate them, resolve conditional paragraphs, compute deadlines, supply current legal authorities, issue court documents or execute affidavits. Case number, jurat, signature and seal placeholders may be unresolved until the proper stage. Have a qualified Ugandan lawyer review every output before use.


## Website PDF templates and worked examples

The site build requires `Markdown==3.7` and `reportlab==4.4.3`. Install them in a virtual environment and run `python scripts/build_site.py`; `_site/` contains the website and one printable, selectable-text PDF template per guide. Each guide also displays a separate fictional worked illustration. Names, events, court details and dates in those examples are invented, and official signatures, seals and oaths are not supplied. PDF templates adapt the historical source examples and are not official forms. JSON records remain available for RAG use.

## Processing monitor on port 8080

The optional monitor can locally queue PDF uploads, extract embedded text or use local OCR, classify documents, and display persistent job status. It allows up to 100 concurrent worker tasks; OCR is serialized to limit memory and because the PDF renderer is not thread-safe. It is a single-instance development tool, not a production multi-user service. The status page hides original filenames and source text. PDFs and job metadata are stored under `.portal-data/`, which is excluded from Git; treat that directory and machine as confidential.

```sh
python -m venv .venv
.venv/bin/pip install -r requirements-portal.txt
# Linux servers without libGL can use the headless OpenCV build instead:
.venv/bin/pip uninstall -y opencv-python
.venv/bin/pip install opencv-python-headless==4.12.0.88
# Set PORTAL_TOKEN in your own environment before starting to enable uploads.
.venv/bin/python -m portal.app
```

Open port 8080. Upload requests require the configured `PORTAL_TOKEN`; when it is unset the dashboard is read-only. Do not use the Flask development server for a public or production deployment. Add authentication, TLS, access control and resource limits before exposing sensitive documents. The current preview is not an authenticated private dashboard.

### Optional automatic Drive intake

The portal can poll a Drive folder and its subfolders for PDFs, using **Google Application Default Credentials** (ADC) on the machine running it. Configure an ADC identity with read-only Drive access to the source folder. The conversation's connected Drive app is separate and is not shared with this process. Never paste OAuth access tokens, refresh tokens, credential JSON or private keys into this repository, the portal or chat. For an OAuth identity, configure ADC through Google's local authentication flow with the Drive read-only scope; for a service account, grant that account read access to the folder and configure its credential file outside the repository. Follow Google's documentation for the identity type used. Access credentials and source documents must be protected on the host.

```sh
# After configuring ADC locally and granting it access to the source folder:
export DRIVE_FOLDER_ID='your-folder-id'
export DRIVE_SCAN_INTERVAL=300  # seconds, minimum 10
export PORTAL_WORKERS=100  # 1 to 100, default 50
export PORTAL_TOKEN='a-long-random-local-upload-token'
.venv/bin/python -m portal.app
```

The scanner runs while the portal process is running. It traverses subfolders, paginates listings, periodically retries failed transfers and remembers imported Drive file revisions in the local private SQLite database. Duplicate PDF contents are queued once; revisions are reimported. It applies backpressure when twice the worker count is queued or processing. PDFs larger than 25 MiB are counted as needing attention. Scans can take longer than the configured interval, which is measured after each scan. Other formats are skipped. The monitor shows scan state, counts and last-scan time without file names or source text. Original PDF bytes and Drive file IDs remain in `.portal-data/`; protect it. The scanner does not delete or modify Drive files.

**Important limits:** This sandbox restricts outbound traffic to Google APIs, so the new Drive scanner cannot be verified against the real folder here. Run it on a machine with Google API access and valid local credentials. It is a single-instance development tool, not a production multi-user service, and does not survive process or host shutdown without external hosting and supervision. A green connection only indicates a successful listing, not that all files are readable. Downloads and OCR can fail, PDFs above 25 MiB are not imported, and Drive or credential changes can disrupt access. OCR can miss or reorder text. Classification uses conservative document-heading heuristics. Main pleadings (plaints, defences, replies, originating summonses and notices of motion) are separated from supporting material such as summaries of evidence and witness statements. Ambiguous OCR is flagged for attention rather than silently excluded. Existing previously classified jobs are not automatically reclassified. The portal does **not** generate document-specific guides or anonymise and publish automatically: extracted jobs are marked as needing review, never published. Do not expose the status or upload service to untrusted networks. Local deletion is manual: stop the server and remove `.portal-data/` when the data is no longer needed. Do not copy source PDFs or unreviewed case facts into the repository.
