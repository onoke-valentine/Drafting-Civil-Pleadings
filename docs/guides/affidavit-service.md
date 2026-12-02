# Affidavit of service

The source records service of a hearing notice and application by a process server.

[All guides](../index.md) · [Judiciary source PDF](https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf)

## When to use and limits

Use this as a starting checklist for the corresponding example in the source, not as a filing-ready form. Confirm the correct procedure, jurisdiction, applicable law, court practice, deadlines and required accompanying documents with a Ugandan lawyer and the registry. Facts and relief depend on the case. Do not copy sample names, amounts, addresses or conclusions as facts.

## Drafting directions

- Identify the process server, the process received and every document served.
- Describe when, where and how each recipient was identified and served, acknowledgement or refusal, and any identifying witness; exhibit proof where appropriate.
- Separate personal knowledge from sourced information and complete the oath or affirmation before an authorised commissioner; do not assert service that did not occur.

## Working checklist

- [ ] Court.
- [ ] Case number.
- [ ] Deponent.
- [ ] Capacity.
- [ ] Documents served.
- [ ] Recipient.
- [ ] Service date.
- [ ] Service place.
- [ ] Method.
- [ ] Jurat.
- [ ] Commissioner.

<!-- illustration:start -->
## Annotated document illustration

This is a **schematic, unexecuted example**, not a prescribed form or a completed pleading. Replace each `{{field}}` only with supported case information; leave unknowns unresolved. Numbering and wording must be adapted to the actual case and current court requirements.

[Download the structured template](../templates/affidavit-service.json) for retrieval-assisted drafting.

### 1. Caption

```text
THE REPUBLIC OF UGANDA
IN {{court}}
CASE NO. {{case number}}
AFFIDAVIT OF SERVICE
```

→ **Fill / review:** Insert the court, case reference and party names and roles exactly as in the court record. Leave the case number unresolved if not assigned.

→ **Placeholders:** `{{court}}`, `{{case number}}`.

### 2. Identity

```text
I, {{deponent}}, state on oath or affirmation that my capacity is {{capacity}}.
```

→ **Fill / review:** Identify the process server and relevant authority.

→ **Placeholders:** `{{deponent}}`, `{{capacity}}`.

### 3. Process

```text
1. I received {{documents served}} for service on {{recipient}}.
```

→ **Fill / review:** Identify each document and person to be served.

→ **Placeholders:** `{{documents served}}`, `{{recipient}}`.

### 4. Service

```text
2. On {{service date}}, at {{service place}}, I served the documents by {{method}}.
```

→ **Fill / review:** Give identification, exact method, acknowledgment or refusal, witnesses and supporting exhibits.

→ **Placeholders:** `{{service date}}`, `{{service place}}`, `{{method}}`.

### 5. Truth

```text
3. The foregoing is true to my knowledge except where a source is identified.
```

→ **Fill / review:** Disclose the source for facts not personally known.

### 6. Jurat

```text
SWORN / AFFIRMED: {{jurat}}
BEFORE: {{commissioner}}
```

→ **Fill / review:** Insert the actual place and date and complete the jurat only before an authorised commissioner; do not generate an executed oath.

→ **Placeholders:** `{{jurat}}`, `{{commissioner}}`.

<!-- illustration:end -->

## Review before filing or service

Check party names and case references against the record; verify chronology, amounts, annexures, signature and service requirements. Resolve missing facts with the client rather than inventing them. Court-issued forms must be issued by the court; an affidavit must be properly sworn or affirmed. The Python checker only checks whether supplied information is present, not whether it is accurate, legally sufficient or timely.
