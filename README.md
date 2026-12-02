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

