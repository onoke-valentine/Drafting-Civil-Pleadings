# Summons to file defence

The court-issued ordinary summons accompanying the plaint.

[All guides](../index.md) · [Judiciary source PDF](https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf)

## When to use and limits

Use this as a starting checklist for the corresponding example in the source, not as a filing-ready form. Confirm the correct procedure, jurisdiction, applicable law, court practice, deadlines and required accompanying documents with a Ugandan lawyer and the registry. Facts and relief depend on the case. Do not copy sample names, amounts, addresses or conclusions as facts.

## Drafting directions

- Match the caption and recipient to the plaint and ensure the required plaint and attachments accompany the summons.
- State the response obligation and consequences as directed by the court; the source example says 15 days, not a universally verified deadline.
- This is court process: obtain issuance, signature and seal from the authorised officer, and verify service and current rules.

## Working checklist

- [ ] Court.
- [ ] Case number.
- [ ] Plaintiff.
- [ ] Defendant.
- [ ] Recipient.
- [ ] Claim.
- [ ] Response deadline.
- [ ] Consequence.
- [ ] Court seal.

<!-- illustration:start -->
## Annotated document illustration

This is a **schematic, unexecuted example**, not a prescribed form or a completed pleading. Replace each `{{field}}` only with supported case information; leave unknowns unresolved. Numbering and wording must be adapted to the actual case and current court requirements.

[Download the structured template](../templates/summons-defence.json) for retrieval-assisted drafting.

### 1. Caption

```text
THE REPUBLIC OF UGANDA
IN {{court}}
CASE NO. {{case number}}

{{plaintiff}} ........................ PLAINTIFF

VERSUS
{{defendant}} ........................ DEFENDANT

SUMMONS TO FILE DEFENCE
```

→ **Fill / review:** Insert the court, case reference and party names and roles exactly as in the court record. Leave the case number unresolved if not assigned.

→ **Placeholders:** `{{court}}`, `{{case number}}`, `{{plaintiff}}`, `{{defendant}}`.

### 2. Addressee and claim

```text
TO: {{recipient}}

WHEREAS the plaintiff has instituted this suit upon the claim {{claim}}, particulars of which appear in the attached plaint.
```

→ **Fill / review:** Identify the recipient and attached claim; check the court’s prescribed form.

→ **Placeholders:** `{{recipient}}`, `{{claim}}`.

### 3. Response

```text
YOU ARE HEREBY REQUIRED to file a defence as directed by the court: {{response deadline}}.

SHOULD YOU FAIL to respond as required, {{consequence}}.
```

→ **Fill / review:** Insert the court-approved obligation and independently verified deadline and consequences; do not assume the source’s sample period.

→ **Placeholders:** `{{response deadline}}`, `{{consequence}}`.

### 4. Court issue

```text
GIVEN under the hand and seal of the court: {{court seal}}
```

→ **Fill / review:** Reserved for authorised court issuance, signature and seal; never generate a seal.

→ **Placeholders:** `{{court seal}}`.

<!-- illustration:end -->

## Review before filing or service

Check party names and case references against the record; verify chronology, amounts, annexures, signature and service requirements. Resolve missing facts with the client rather than inventing them. Court-issued forms must be issued by the court; an affidavit must be properly sworn or affirmed. The Python checker only checks whether supplied information is present, not whether it is accurate, legally sufficient or timely.
