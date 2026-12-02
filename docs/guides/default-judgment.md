# Application for judgment in summary suit

The plaintiff’s example requests judgment after failure to seek leave to defend.

[All guides](../index.md) · [Judiciary source PDF](https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf)

## When to use and limits

Use this as a starting checklist for the corresponding example in the source, not as a filing-ready form. Confirm the correct procedure, jurisdiction, applicable law, court practice, deadlines and required accompanying documents with a Ugandan lawyer and the registry. Facts and relief depend on the case. Do not copy sample names, amounts, addresses or conclusions as facts.

## Drafting directions

- Identify the summary suit, summons and service date, and reference the affidavit proving service.
- Verify the applicable deadline, computation and court record for any application or extension before alleging default.
- Specify judgment and costs sought and the legal basis after verifying current law; leave the court’s judgment and signature to the authorised officer.

## Working checklist

- [ ] Court.
- [ ] Case number.
- [ ] Plaintiff.
- [ ] Defendant.
- [ ] Service date.
- [ ] Proof of service.
- [ ] Default.
- [ ] Relief.
- [ ] Date.
- [ ] Signature.
- [ ] Served process.
- [ ] Deadline calculation.
- [ ] Legal basis.
- [ ] Filing address.

<!-- illustration:start -->
## Annotated document illustration

This is a **schematic, unexecuted example**, not a prescribed form or a completed pleading. Replace each `{{field}}` only with supported case information; leave unknowns unresolved. Numbering and wording must be adapted to the actual case and current court requirements.

[Download the structured template](../templates/default-judgment.json) for retrieval-assisted drafting.

### 1. Caption

```text
THE REPUBLIC OF UGANDA
IN {{court}}
CASE NO. {{case number}}

{{plaintiff}} ........................ PLAINTIFF

VERSUS
{{defendant}} ........................ DEFENDANT

APPLICATION FOR JUDGMENT IN SUMMARY SUIT
```

→ **Fill / review:** Insert the court, case reference and party names and roles exactly as in the court record. Leave the case number unresolved if not assigned.

→ **Placeholders:** `{{court}}`, `{{case number}}`, `{{plaintiff}}`, `{{defendant}}`.

### 2. Service

```text
The defendant was served with {{served process}} on {{service date}}. Proof of service on the court record is {{proof of service}}.
```

→ **Fill / review:** Identify the actual service and the affidavit or other proof on record.

→ **Placeholders:** `{{served process}}`, `{{service date}}`, `{{proof of service}}`.

### 3. Default

```text
The applicable response period and how it was calculated are {{deadline calculation}}. The alleged default, after checking the court record for an application or extension, is {{default}}.
```

→ **Fill / review:** Verify the current response period, computation, record and any extension before asserting default.

→ **Placeholders:** `{{deadline calculation}}`, `{{default}}`.

### 4. Application

```text
The plaintiff therefore applies for judgment for {{relief}}, on the verified procedural basis {{legal basis}}.

[The entry of judgment is reserved for the authorised court officer.]
```

→ **Fill / review:** Identify the exact judgment, amount, interest and costs sought, with verified legal basis.

→ **Placeholders:** `{{relief}}`, `{{legal basis}}`.

### 5. Execution and filing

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
