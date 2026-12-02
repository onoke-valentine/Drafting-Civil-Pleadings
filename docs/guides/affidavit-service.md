# Affidavit of service

The source records service of a hearing notice and application by a process server.

[All guides](../index.md) · [Judiciary source PDF](https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf)

## When to use and limits

Use this as a starting checklist for the corresponding example in the source, not as a filing-ready form. Confirm the correct procedure, jurisdiction, applicable law, court practice, deadlines and required accompanying documents with a Ugandan lawyer and the registry. Facts and relief depend on the case. Do not copy sample names, amounts, addresses or conclusions as facts.

## Drafting directions

- Identify the process server, the process received and every document served.
- Describe when, where and how each recipient was identified and served, acknowledgement or refusal, and any identifying witness; attach proof as an annexure where appropriate.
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
- [ ] Date process received.
- [ ] Service response and witnesses.
- [ ] Service annexures.
- [ ] Filing address.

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
1. I am the process server identified above and received {{documents served}} for service upon {{recipient}} on {{date process received}}.
```

→ **Fill / review:** Identify each document and person to be served.

→ **Placeholders:** `{{documents served}}`, `{{recipient}}`, `{{date process received}}`.

### 4. Service

```text
2. On {{service date}}, I went to {{service place}} for the purpose of service.

3. I identified the recipient and effected service as follows: {{method}}.

4. The recipient’s response, acknowledgement or refusal, and any identifying witness were: {{service response and witnesses}}.

5. A copy of the proof of service is attached and marked as follows: {{service annexures}}.
```

→ **Fill / review:** Give identification, exact method, acknowledgment or refusal, witnesses and supporting annexures.

→ **Placeholders:** `{{service date}}`, `{{service place}}`, `{{method}}`, `{{service response and witnesses}}`, `{{service annexures}}`.

### 5. Truth

```text
3. The foregoing is true to my knowledge except where a source is identified.
```

→ **Fill / review:** Disclose the source for facts not personally known.

### 6. Jurat

```text
What is stated above is true to the best of my knowledge, except where a source is identified.

SWORN / AFFIRMED by the deponent
At the place and on the date stated: {{jurat}}

____________________________
DEPONENT

BEFORE ME:
{{commissioner}}
COMMISSIONER FOR OATHS
```

→ **Fill / review:** Insert the actual place and date and complete the jurat only before an authorised commissioner; do not generate an executed oath.

→ **Placeholders:** `{{jurat}}`, `{{commissioner}}`.

### 7. Drawn and filed by

```text
DRAWN AND FILED BY:
{{filing address}}
```

→ **Fill / review:** Identify the actual filing party or representative and their address.

→ **Placeholders:** `{{filing address}}`.

<!-- illustration:end -->

## Review before filing or service

Check party names and case references against the record; verify chronology, amounts, annexures, signature and service requirements. Resolve missing facts with the client rather than inventing them. Court-issued forms must be issued by the court; an affidavit must be properly sworn or affirmed. The Python checker only checks whether supplied information is present, not whether it is accurate, legally sufficient or timely.
