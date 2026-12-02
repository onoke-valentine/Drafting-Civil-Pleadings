# Affidavit verifying summary plaint

The source provides an affidavit verifying the summary-suit loan claim.

[All guides](../index.md) · [Judiciary source PDF](https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf)

## When to use and limits

Use this as a starting checklist for the corresponding example in the source, not as a filing-ready form. Confirm the correct procedure, jurisdiction, applicable law, court practice, deadlines and required accompanying documents with a Ugandan lawyer and the registry. Facts and relief depend on the case. Do not copy sample names, amounts, addresses or conclusions as facts.

## Drafting directions

- Identify the deponent and their capacity and personal knowledge of the transaction.
- Verify the relevant plaint facts and amount, distinguishing personal knowledge from information and its source; identify any annexures.
- Use the applicable oath or affirmation, jurat, date and place; sign before an authorised commissioner. Never pre-sign or invent facts.

## Working checklist

- [ ] Court.
- [ ] Case number.
- [ ] Deponent.
- [ ] Capacity.
- [ ] Claim.
- [ ] Verification.
- [ ] Jurat.
- [ ] Commissioner.
- [ ] Claim annexures.
- [ ] Information sources.
- [ ] Filing address.

<!-- illustration:start -->
## Annotated document illustration

This is a **schematic, unexecuted example**, not a prescribed form or a completed pleading. Replace each `{{field}}` only with supported case information; leave unknowns unresolved. Numbering and wording must be adapted to the actual case and current court requirements.

[Download the structured template](../templates/verifying-affidavit.json) for retrieval-assisted drafting.

### 1. Caption

```text
THE REPUBLIC OF UGANDA
IN {{court}}
CASE NO. {{case number}}

AFFIDAVIT VERIFYING SUMMARY PLAINT
```

→ **Fill / review:** Insert the court, case reference and party names and roles exactly as in the court record. Leave the case number unresolved if not assigned.

→ **Placeholders:** `{{court}}`, `{{case number}}`.

### 2. Identity

```text
I, {{deponent}}, state on oath or affirmation that my capacity is {{capacity}}.
```

→ **Fill / review:** Identify the deponent, address and relationship to the claim.

→ **Placeholders:** `{{deponent}}`, `{{capacity}}`.

### 3. Claim

```text
1. I am familiar with the facts of the claim in my stated capacity.

2. The facts and amount of the claim within my knowledge are {{claim}}.

3. The documents supporting those facts are attached and marked as follows: {{claim annexures}}.
```

→ **Fill / review:** State the amount and how the deponent knows it, with relevant records.

→ **Placeholders:** `{{claim}}`, `{{claim annexures}}`.

### 4. Verification

```text
4. I verify the relevant contents of the plaint as follows: {{verification}}.

5. Facts stated on information and belief and their sources, if any, are: {{information sources}}.
```

→ **Fill / review:** Distinguish personal knowledge from information and identify its source.

→ **Placeholders:** `{{verification}}`, `{{information sources}}`.

### 5. Jurat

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

### 6. Drawn and filed by

```text
DRAWN AND FILED BY:
{{filing address}}
```

→ **Fill / review:** Identify the actual filing party or representative and their address.

→ **Placeholders:** `{{filing address}}`.

<!-- illustration:end -->

## Review before filing or service

Check party names and case references against the record; verify chronology, amounts, annexures, signature and service requirements. Resolve missing facts with the client rather than inventing them. Court-issued forms must be issued by the court; an affidavit must be properly sworn or affirmed. The Python checker only checks whether supplied information is present, not whether it is accurate, legally sufficient or timely.
