# Defendant evidence and lists

The defence example includes an evidence summary and lists.

[All guides](../index.md) · [Judiciary source PDF](https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf)

## When to use and limits

Use this as a starting checklist for the corresponding example in the source, not as a filing-ready form. Confirm the correct procedure, jurisdiction, applicable law, court practice, deadlines and required accompanying documents with a Ugandan lawyer and the registry. Facts and relief depend on the case. Do not copy sample names, amounts, addresses or conclusions as facts.

## Drafting directions

- Summarise evidence supporting each defence and identify the witnesses who can give it.
- List and describe documents and current authorities accurately, including any allocation or title records relevant to the case.
- Check consistency with the defence and disclosure obligations; obtain leave where required for later material.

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

[Download the structured template](../templates/defence-evidence.json) for retrieval-assisted drafting.

### 1. Caption

```text
THE REPUBLIC OF UGANDA
IN {{court}}
CASE NO. {{case number}}

{{plaintiff}} ........................ PLAINTIFF

VERSUS
{{defendant}} ........................ DEFENDANT

DEFENDANT EVIDENCE AND LISTS
```

→ **Fill / review:** Insert the court, case reference and party names and roles exactly as in the court record. Leave the case number unresolved if not assigned.

→ **Placeholders:** `{{court}}`, `{{case number}}`, `{{plaintiff}}`, `{{defendant}}`.

### 2. Evidence

```text
SUMMARY OF EVIDENCE

The party will adduce evidence to establish:

{{summary of evidence}}.
```

→ **Fill / review:** Summarise evidence supporting each disputed issue and defence.

→ **Placeholders:** `{{summary of evidence}}`.

### 3. Documents

```text
LIST OF DOCUMENTS

{{documents}}

[Number each document and identify its date and description.]
```

→ **Fill / review:** Identify relevant defence records, dates and descriptions.

→ **Placeholders:** `{{documents}}`.

### 4. Witnesses

```text
LIST OF WITNESSES

{{witnesses}}

[Number each witness and identify the evidence they can give.]
```

→ **Fill / review:** List the witnesses and their expected evidence.

→ **Placeholders:** `{{witnesses}}`.

### 5. Authorities

```text
LIST OF AUTHORITIES

{{authorities}}

[List verified current authorities and their precise citations.]
```

→ **Fill / review:** List precise, verified current authorities.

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
