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

The optional monitor can locally queue PDF uploads, extract embedded text or use local OCR, classify documents, and display persistent job status. It allows up to 50 concurrent worker tasks; OCR is serialized to limit memory and because the PDF renderer is not thread-safe. It is a single-instance development tool, not a production multi-user service. The status page hides original filenames and source text. PDFs and job metadata are stored under `.portal-data/`, which is excluded from Git; treat that directory and machine as confidential.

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

**Current limits:** The conversation's Google Drive connector is not exposed to this standalone process, and this sandbox cannot directly connect to Google Drive. There is no autonomous Drive discovery or download. OCR can miss or reorder text; mixed and empty pages are flagged. Classification is a basic keyword heuristic. The portal does **not** generate document-specific guides or redact case details, and it does **not** publish automatically. Completed extraction jobs are marked as needing review, not published. Local deletion is manual: stop the server and remove `.portal-data/` when the data is no longer needed. Do not copy source PDFs or unreviewed case facts into the repository.
