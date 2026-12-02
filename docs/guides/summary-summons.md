# Summons in summary suit

Special court-issued summons requiring a response to a summary claim.

[All guides](../index.md) · [Judiciary source PDF](https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf)

## When to use and limits

Use this as a starting checklist for the corresponding example in the source, not as a filing-ready form. Confirm the correct procedure, jurisdiction, applicable law, court practice, deadlines and required accompanying documents with a Ugandan lawyer and the registry. Facts and relief depend on the case. Do not copy sample names, amounts, addresses or conclusions as facts.

## Drafting directions

- Use the correct summary-suit form and attach the required plaint and annexures.
- Explain the leave-to-defend procedure and consequence of default as required by the court. The source example says 10 days; independently verify the current period and computation.
- Obtain court issuance and seal; verify valid service before calculating any response date.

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

[Download the structured template](../templates/summary-summons.json) for retrieval-assisted drafting.

### 1. Caption

```text
THE REPUBLIC OF UGANDA
IN {{court}}
CASE NO. {{case number}}

{{plaintiff}} ........................ PLAINTIFF

VERSUS
{{defendant}} ........................ DEFENDANT

SUMMONS IN SUMMARY SUIT
```

→ **Fill / review:** Insert the court, case reference and party names and roles exactly as in the court record. Leave the case number unresolved if not assigned.

→ **Placeholders:** `{{court}}`, `{{case number}}`, `{{plaintiff}}`, `{{defendant}}`.

### 2. Addressee and claim

```text
TO: {{recipient}}

WHEREAS the plaintiff has instituted a summary suit upon the claim {{claim}}, particulars of which are set out in the attached plaint and annexures.
```

→ **Fill / review:** Identify the defendant and the attached summary plaint and annexures.

→ **Placeholders:** `{{recipient}}`, `{{claim}}`.

### 3. Leave to defend

```text
YOU ARE HEREBY REQUIRED to apply for leave to appear and defend in the manner and by the date required: {{response deadline}}.

SHOULD YOU FAIL to do so, {{consequence}}.
```

→ **Fill / review:** Verify the applicable time, method and consequence with current law and the court.

→ **Placeholders:** `{{response deadline}}`, `{{consequence}}`.

### 4. Court issue

```text
GIVEN under the hand and seal of the court: {{court seal}}
```

→ **Fill / review:** Reserved for an authorised court officer; no generated signature or seal.

→ **Placeholders:** `{{court seal}}`.

<!-- illustration:end -->

## Review before filing or service

Check party names and case references against the record; verify chronology, amounts, annexures, signature and service requirements. Resolve missing facts with the client rather than inventing them. Court-issued forms must be issued by the court; an affidavit must be properly sworn or affirmed. The Python checker only checks whether supplied information is present, not whether it is accurate, legally sufficient or timely.
