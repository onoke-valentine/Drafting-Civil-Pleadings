# Affidavit supporting leave to defend

The source supports the application with the defendant’s account and draft defence.

[All guides](../index.md) · [Judiciary source PDF](https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf)

## When to use and limits

Use this as a starting checklist for the corresponding example in the source, not as a filing-ready form. Confirm the correct procedure, jurisdiction, applicable law, court practice, deadlines and required accompanying documents with a Ugandan lawyer and the registry. Facts and relief depend on the case. Do not copy sample names, amounts, addresses or conclusions as facts.

## Drafting directions

- Identify the deponent and the underlying suit; state when and how the deponent learned of it.
- Set out concrete facts establishing the proposed defence and any service issue, with documents and a draft defence where appropriate.
- Disclose sources of information and swear or affirm before an authorised commissioner; avoid merely asserting a good defence.

## Working checklist

- [ ] Court.
- [ ] Case number.
- [ ] Deponent.
- [ ] Capacity.
- [ ] Service facts.
- [ ] Defence facts.
- [ ] Annexures.
- [ ] Jurat.
- [ ] Commissioner.
- [ ] Information sources.
- [ ] Defence evidence.
- [ ] Filing address.

<!-- illustration:start -->
## Annotated document illustration

This is a **schematic, unexecuted example**, not a prescribed form or a completed pleading. Replace each `{{field}}` only with supported case information; leave unknowns unresolved. Numbering and wording must be adapted to the actual case and current court requirements.

[Download the structured template](../templates/leave-defend-affidavit.json) for retrieval-assisted drafting.

### 1. Caption

```text
THE REPUBLIC OF UGANDA
IN {{court}}
CASE NO. {{case number}}

AFFIDAVIT SUPPORTING LEAVE TO DEFEND
```

→ **Fill / review:** Insert the court, case reference and party names and roles exactly as in the court record. Leave the case number unresolved if not assigned.

→ **Placeholders:** `{{court}}`, `{{case number}}`.

### 2. Identity

```text
I, {{deponent}}, state on oath or affirmation that my capacity is {{capacity}}.
```

→ **Fill / review:** Identify deponent and relationship to the application.

→ **Placeholders:** `{{deponent}}`, `{{capacity}}`.

### 3. Service

```text
1. The facts about service and how I learned of the suit are {{service facts}}.

2. The relevant dates and sources of my information are {{information sources}}.
```

→ **Fill / review:** State dates, personal knowledge and the source of any information.

→ **Placeholders:** `{{service facts}}`, `{{information sources}}`.

### 4. Defence

```text
3. My proposed defence is based on {{defence facts}}.

4. The evidence supporting that defence is {{defence evidence}}.
```

→ **Fill / review:** Explain the factual defence, not merely a conclusion that it is good.

→ **Placeholders:** `{{defence facts}}`, `{{defence evidence}}`.

### 5. Annexures

```text
3. The relevant documents are attached and marked as follows: {{annexures}}.
```

→ **Fill / review:** Identify and label actual records and any draft defence consistently.

→ **Placeholders:** `{{annexures}}`.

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
