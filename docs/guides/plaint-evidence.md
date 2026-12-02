# Plaintiff evidence and lists

The ordinary plaint example accompanies a summary of evidence and lists of documents, witnesses and authorities.

[All guides](../index.md) · [Judiciary source PDF](https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf)

## When to use and limits

Use this as a starting checklist for the corresponding example in the source, not as a filing-ready form. Confirm the correct procedure, jurisdiction, applicable law, court practice, deadlines and required accompanying documents with a Ugandan lawyer and the registry. Facts and relief depend on the case. Do not copy sample names, amounts, addresses or conclusions as facts.

## Drafting directions

- Summarise the evidence supporting each material issue without replacing the pleading.
- Identify documents accurately by date and description, witnesses by name and expected evidence, and authorities by precise current citation.
- Check disclosure requirements and permissions before relying on later evidence; do not list materials that do not exist.

## Working checklist

- [ ] Court.
- [ ] Case number.
- [ ] Plaintiff.
- [ ] Defendant.
- [ ] Summary of evidence.
- [ ] Documents.
- [ ] Witnesses.
- [ ] Authorities.
- [ ] Date.
- [ ] Signature.
- [ ] Filing address.

<!-- illustration:start -->
## Annotated document illustration

This is a **schematic, unexecuted example**, not a prescribed form or a completed pleading. Replace each `{{field}}` only with supported case information; leave unknowns unresolved. Numbering and wording must be adapted to the actual case and current court requirements.

[Download the structured template](../templates/plaint-evidence.json) for retrieval-assisted drafting.

### 1. Caption

```text
THE REPUBLIC OF UGANDA
IN {{court}}
CASE NO. {{case number}}

{{plaintiff}} ........................ PLAINTIFF

VERSUS
{{defendant}} ........................ DEFENDANT

PLAINTIFF EVIDENCE AND LISTS
```

→ **Fill / review:** Insert the court, case reference and party names and roles exactly as in the court record. Leave the case number unresolved if not assigned.

→ **Placeholders:** `{{court}}`, `{{case number}}`, `{{plaintiff}}`, `{{defendant}}`.

### 2. Evidence

```text
SUMMARY OF EVIDENCE

The party will adduce evidence to establish:

{{summary of evidence}}.
```

→ **Fill / review:** Explain what evidence establishes each material issue.

→ **Placeholders:** `{{summary of evidence}}`.

### 3. Documents

```text
LIST OF DOCUMENTS

{{documents}}

[Number each document and identify its date and description.]
```

→ **Fill / review:** Identify each document by title, date and relevance.

→ **Placeholders:** `{{documents}}`.

### 4. Witnesses

```text
LIST OF WITNESSES

{{witnesses}}

[Number each witness and identify the evidence they can give.]
```

→ **Fill / review:** Identify witnesses and the matters each can address.

→ **Placeholders:** `{{witnesses}}`.

### 5. Authorities

```text
LIST OF AUTHORITIES

{{authorities}}

[List verified current authorities and their precise citations.]
```

→ **Fill / review:** Provide accurate, verified current citations, not invented cases.

→ **Placeholders:** `{{authorities}}`.

### 6. Execution and filing

```text
DATED: {{date}}

____________________________
{{signature}}

DRAWN AND FILED BY:
{{filing address}}
```

→ **Fill / review:** Insert the actual date, signer and capacity and, where required, filing and service address. A placeholder is not a signature.

→ **Placeholders:** `{{date}}`, `{{signature}}`, `{{filing address}}`.

<!-- illustration:end -->

## Review before filing or service

Check party names and case references against the record; verify chronology, amounts, annexures, signature and service requirements. Resolve missing facts with the client rather than inventing them. Court-issued forms must be issued by the court; an affidavit must be properly sworn or affirmed. The Python checker only checks whether supplied information is present, not whether it is accurate, legally sufficient or timely.
