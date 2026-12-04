"""Notice of motion and supporting affidavit for the appointment of an administrator ad litem."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{mediation cause}})
(ARISING FROM {{appeal number}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondent}} ........................... RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the Succession Act provision on limited grants, the Civil Procedure Act inherent power and the current Judicature (Court of Appeal Rules) Directions provision on substitution of deceased parties; confirm which court has power to entertain the application.'),
 ('Hearing and orders', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or so soon thereafter as counsel for the Applicant may be heard for orders that:\n\n(a) {{proposed administrator}} be appointed administrator ad litem for the limited purpose of representing the estate of the late {{deceased}} in {{appeal number}} pending before this Honourable Court.\n(b) The said administrator be granted limited letters of administration ad litem for purposes of continuing, settling and concluding the said appeal, including execution and/or implementation of any lawful settlement reached in the mediation proceedings.\n(c) The appointed administrator ad litem be substituted for the deceased, the {{deceased capacity}}, in {{appeal number}}.\n(d) This Honourable Court adopt any settlement reached between the Applicant and the estate of the late {{deceased}} in the ongoing mediation proceedings.\n(e) The appointed administrator ad litem be authorised to execute all documents and take all steps necessary for the purposes of giving effect to the settlement and bring {{appeal number}} to its final conclusion.\n(f) The costs of this application be provided for.', 'Tie every order to the appeal and the mediation; confirm the proposed administrator consents; confirm the estate grant has not actually issued; exclude powers beyond the appeal and the settlement.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds of this application are set out in the affidavit of {{deponent}} sworn in support hereof and briefly are that:\n\n(a) The late {{deceased}} was the {{deceased capacity}} in {{appeal number}}, pending before this Honourable Court.\n(b) The deceased subsequently died on {{death date}} during the pendency of the appeal.\n(c) The appeal is still pending determination and the interests of the deceased\'s estate require representation for purposes of continuation and conclusion of the appeal.\n(d) The death of the {{deceased capacity}} made it necessary for the estate of the late {{deceased}} to be properly represented in the pending appeal until its completion.\n(e) The {{widow or widower}} of the deceased (the Respondent in this application) has been pursuing the grant of letters of administration to the estate of the late {{deceased}} since {{grant application year}} but to date the same have not been granted.\n(f) The Rules of this Court empower this Honourable Court, upon application by an interested party or on its own motion, to cause the legal representative of a deceased party to be made a party in place of the deceased.\n(g) That it is necessary that a representative of the deceased\'s estate be made a party to the pending appeal.\n(h) That the proposed administrator ad litem, {{proposed administrator}}, is a suitable and willing person to represent the estate for the limited purpose of the pending appeal.\n(i) That this application is therefore necessary to enable the pending appeal proceed to its final determination without prejudice to the interests of the deceased\'s estate.\n(j) That it is in the interest of justice that this application be allowed.', 'Cross-check every ground against the record: death certificate or NIRA confirmation, the pending appeal, the grant application and the mediation file.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT', 'Match the motion caption and the appeal and mediation cause referenced in it.'),
 ('Background and death', 'I, {{deponent}}, of {{address}}, do solemnly make oath and state as follows:\n\n1. That I am {{deponent capacity}}, well versed with the facts of the case, the law regarding appointment of an administrator ad litem, and I depose this affidavit in that capacity.\n2. That the deceased, the late {{deceased}}, was the {{deceased capacity}} in {{appeal number}}, pending before this Honourable Court.\n3. That the said {{deceased}} subsequently died on {{death date}} during the pendency of the appeal. Copies of the certificate of death and confirmation of death by the National Identification and Registration Authority are hereto attached and marked as {{annexure A}} respectively.\n4. That prior to the death, the deceased was actively involved in the aforesaid appeal proceedings.', 'Attach the death certificate and the NIRA confirmation; verify the appeal is still pending and that the deceased was indeed a party and actively involved.'),
 ('Absence of a grant and the mediation', '5. That the {{widow or widower}} of the deceased (the Respondent in this application) has been pursuing the grant of letters of administration to the estate of the late {{deceased}} since {{grant application year}}, but despite her/his efforts the same have to date not been granted. A copy of the application for grant of letters of administration is hereto attached and marked as {{annexure B}}.\n6. That no person presently holds a grant of letters of administration sufficiently authorising representation of the deceased\'s estate in the said proceedings.\n7. That there have been mediation proceedings between the parties with a view to amicably resolving the dispute and bringing this longstanding litigation to an end. A copy of a letter from the deceased\'s former lawyers confirming willingness to settle is hereto attached and marked as {{annexure C}}.\n8. That I know as a {{deponent capacity}} that the subject matter of the proceedings survived the deceased and therefore requires proper representation of the deceased\'s estate for the matter to be concluded.', 'Attach the grant application (or Administrator General correspondence); attach the mediation referral and the willingness-to-settle letter; confirm no grant has since issued.'),
 ('Limited scope and necessity', '9. That I know that it is necessary and urgent to appoint an administrator ad litem for the limited purpose of representing the estate in the pending proceedings.\n10. That I know by virtue of {{legal authority}} that the appointment sought herein is limited to the pending appeal and resolution thereof and is not intended to confer upon the appointed administrator ad litem general powers of administration over the estate.\n11. That the continued absence of a duly authorised representative of the deceased\'s estate has created a procedural impediment to the finalisation and formalisation of the settlement.\n12. That I am aware that unless an administrator ad litem is appointed, the pending proceedings may be delayed further and the interests of the parties to the appeal may be prejudiced, especially those of {{application parties}} who for several years have been in court and the sum involved is colossal.\n13. That I know as {{deponent capacity}} that this Honourable Court has power to grant limited letters of administration in pending proceedings where the circumstances prescribed by law exist.\n14. That the appointment will enable the parties to conclude the mediation and bring {{appeal number}} to a final and lawful conclusion.\n15. That it is therefore just and equitable that {{proposed administrator}} be appointed administrator ad litem of the estate of the late {{deceased}} for the limited purpose of representing the estate in {{appeal number}}.\n16. That I swear this affidavit in support of an application to appoint {{proposed administrator}}, the {{respondent or party}} herein, an administrator ad litem.', 'Emphasise the limited scope (no general administration); attach the mediation record; state the prejudice of delay concretely and the sums at stake.'),
 ('Appropriateness of the proposed administrator', '17. That {{proposed administrator}} is the {{relationship}} of the deceased and the person primarily interested in the estate and in concluding the appeal on its behalf.\n18. That I know that {{proposed administrator}} is a suitable and willing person to represent the estate for the limited purpose of the pending appeal; a copy of the {{consent}} is/is not attached and marked as {{annexure D}}.\n19. That the appointment of {{proposed administrator}} is without prejudice to the rights of any person interested in the estate and will not prejudice the grant of general letters of administration when made.', 'Obtain and annex a written consent to act by the proposed administrator; confirm suitability (age, mental capacity, no conflict); confirm no objection is filed or, if any, address it.'),
 ('Written submissions', '20. That in support of this application, and by way of written submissions, the Applicant contends:\n\n(a) The Succession Act empowers the court to appoint a person to represent an estate for the purposes of pending proceedings, and a limited grant of letters of administration ad litem may issue where the court is satisfied that representation is necessary and a suitable person consents (verify the section and current amendment).\n(b) The Judicature (Court of Appeal Rules) Directions empower the court, on application by an interested party or on its own motion, to cause the legal representative of a deceased party to be made a party in place of the deceased (verify the rule number and title).\n(c) The Civil Procedure Act preserves the inherent power to make such orders as may be necessary for the ends of justice and to prevent abuse of the process (verify the section and current form).\n(d) The condition precedent is the absence of any grant sufficiently authorising representation of the estate; here the grant application has been pending since {{grant application year}} without being granted, and the appeal and the mediation cannot lawfully proceed to finalisation without representation.\n(e) The appointment is limited, protective and reversible; it confers no general administration and may be conditioned on such terms as the court considers just, including supervision by the mediator and a time limit aligned to the mediation and the appeal.\n\nWe pray that this Honourable Court appoints the proposed administrator ad litem, substitutes them for the deceased in the appeal, adopts any settlement reached in the mediation, and authorises them to do all things necessary to give effect to it.', 'Replace the schematic propositions with verified citations only; argue strictly from the annexed record; never overstate the scope of the grant.'),
 ('Summary of evidence', 'SUMMARY OF EVIDENCE\n\nThe Applicant shall, at the hearing of the application, adduce evidence to prove that {{proposed administrator}} is a fit and proper person to be appointed administrator ad litem for the estate of the late {{deceased}} for the limited purpose of continuing and completing the mediation proceedings and {{appeal number}}.\n\nLIST OF WITNESSES\n\n1. {{witness 1}}\n2. Any other witness with leave of court\n\nLIST OF DOCUMENTS\n\n1. All annexures attached to the affidavit in support ({{annexures list}})\n2. Any other document with leave of court\n\nLIST OF AUTHORITIES\n\n1. The Succession Act (limited grants / administrator ad litem provision - verify current section)\n2. The Civil Procedure Act (inherent powers - verify current section)\n3. The Judicature (Court of Appeal Rules) Directions (substitution of deceased parties - verify current rule)\n4. The authorities listed in the written submissions (verify each before filing)\n5. Any other authority with leave of court', 'Keep the summary accurate; list only annexures that exist; verify every authority before filing.'),
 ('Prayer and truth', '21. That whatever is stated herein is true and correct to the best of my knowledge and belief, save for such information whose source has been disclosed, which I also verily believe to be true.\n\nPRAYER\n\nThe Applicant prays that this Honourable Court grants the orders sought in the notice of motion, with costs.', 'Disclose sources of information; confirm the prayer matches the orders in the motion; confirm the proposed administrator consents in writing.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}} at {{jurat place}} this {{jurat date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only when actually sworn or affirmed before an authorised officer; confirm the jurat date precedes filing.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT [COURT STATION]
CIVIL APPLICATION NO. [NUMBER] OF 2026
(Arising from Mediation Cause No. [NUMBER] of 2023)
(Arising from Civil Appeal No. [NUMBER] of 2021)

AAAA LIMITED .............................. APPLICANT
VERSUS
BBBB .................................... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under Section 218 of the Succession Act, Cap. 268; Section 98 of the Civil Procedure Act, Cap. 282; Rules 2 and 37 of the Judicature (Court of Appeal Rules) Directions, 2000 - verify current citations)'),
 ('Hearing and orders', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2026 at [time] or so soon thereafter as counsel for the Applicant may be heard for orders that:

(a) BBBB be appointed administrator ad litem for the limited purpose of representing the estate of the late EEEE in Civil Appeal No. [NUMBER] of 2021 pending before this Honourable Court.
(b) The said [Respondent] be granted limited letters of administration ad litem for purposes of continuing, settling and concluding the said appeal, including execution and/or implementation of any lawful settlement reached in the mediation proceedings.
(c) BBBB, as administrator ad litem of the estate of the late EEEE, be substituted for the deceased, the appellant in Civil Appeal No. [NUMBER] of 2021.
(d) This Honourable Court adopts any settlement reached between the Applicant and the estate of the late EEEE in the ongoing mediation proceedings.
(e) The appointed administrator ad litem, BBBB, be authorised to execute all documents and take all steps necessary for the purposes of giving effect to the settlement and bring Civil Appeal No. [NUMBER] of 2021 to its final conclusion.
(f) The costs of this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds of this application are set out in the affidavit of CCCC sworn in support hereof and briefly are that:

(a) The late EEEE was the appellant in Civil Appeal No. [NUMBER] of 2021, pending before this Honourable Court.
(b) The deceased subsequently died on the [2nd] day of [December], 2022 during the pendency of the appeal.
(c) The appeal is still pending determination and the interests of the deceased's estate require representation for purposes of continuation and conclusion of the appeal.
(d) The death of the appellant made it necessary for the estate of the late EEEE to be properly represented in the pending appeal until its completion.
(e) The widow of the deceased (the Respondent in this application) has been pursuing the grant of letters of administration to the estate of the late EEEE since 2023, but to date the same have not been granted.
(f) The Rules of this Court empower this Honourable Court, upon application by an interested party or on its own motion, to cause the legal representative of a deceased party to be made a party in place of the deceased.
(g) That it is necessary that a representative of the deceased's estate be made a party to the pending appeal.
(h) That the proposed administrator ad litem, BBBB, is a suitable and willing person to represent the estate for the limited purpose of the pending appeal.
(i) That this application is therefore necessary to enable the pending appeal proceed to its final determination without prejudice to the interests of the deceased estate.
(j) That it is in the interest of justice that this application be allowed.'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT'),
 ('Background and death', '''I, CCCC, of c/o EEEE Advocates, do hereby solemnly make oath and state as follows:

1. That I am a male adult Ugandan of the above address, a lawyer practising with EEEE Advocates, well versed with the facts of the case, the law regarding appointment of administrator ad litem, and I depose this affidavit in that capacity.
2. That the deceased, the late EEEE, was the appellant in Civil Appeal No. [NUMBER] of 2021, pending before this Honourable Court.
3. That the said EEEE subsequently died on the [2nd] day of [December], 2022 during the pendency of the appeal. Copies of the certificate of death and confirmation of death by the National Identification and Registration Authority are hereto attached and marked as "A-1" and "A-2" respectively.
4. That prior to the death, the deceased was actively involved in the aforesaid appeal proceedings.'''),
 ('Absence of a grant and the mediation', '''5. That the widow of the deceased (the Respondent in this application) has been pursuing the grant of letters of administration to the estate of the late EEEE since 2023; however, despite her effort, the same have to date not been granted. A copy of the application for grant of letters of administration is hereto attached and marked as "B".
6. That no person presently holds a grant of letters of administration sufficiently authorising representation of the deceased's estate in the said proceedings.
7. That there have been mediation proceedings between the parties with a view to amicably resolving the dispute and bring this longstanding litigation to an end. A copy of a letter from the deceased's lawyers confirming willingness to settle is hereto attached and marked as "C".
8. That I know as a lawyer that the subject matter of the proceedings survived the deceased and therefore requires proper representation of the deceased's estate for the matter to be concluded.'''),
 ('Limited scope and necessity', '''9. That I know that it is necessary and urgent to appoint an administrator ad litem for the limited purpose of representing the estate in the pending proceedings.
10. That I know by virtue of practising as a lawyer that the appointment sought herein is limited to the pending appeal and resolution thereof and is not intended to confer upon the appointed administrator ad litem general powers of administration over the estate.
11. That the continued absence of a duly authorised representative of the deceased appellant's estate has created a procedural impediment to the finalisation and formalisation of the settlement.
12. That I am aware that unless an administrator ad litem is appointed, the pending proceedings may be delayed further and the interests of the parties to the appeal may be prejudiced, especially that of the Applicants who for several years have been in Court and the sum involved is colossal.
13. That I know as an Advocate of the High Court and all Courts subordinate thereto that this Honourable Court has power to grant limited letters of administration in pending proceedings where the circumstances prescribed by the law exist.
14. That the appointment will enable the parties to conclude the mediation and bring Civil Appeal No. [NUMBER] of 2021 to a final and lawful conclusion.
15. That it is therefore just and equitable that BBBB be appointed administrator ad litem of the estate of the late EEEE for the limited purpose of representing the estate in Civil Appeal No. [NUMBER] of 2021.
16. That I swear this affidavit in support of an application to appoint BBBB, the Respondent herein, an administrator ad litem.'''),
 ('Appropriateness of the proposed administrator', '''17. That BBBB is the widow of the deceased and is primarily interested in the estate and in concluding the appeal on its behalf.
18. That I know that BBBB is a suitable and willing person to represent the estate for the limited purpose of the pending appeal; a copy of her written consent to act is attached and marked as "D".
19. That the appointment of BBBB is without prejudice to the rights of any person interested in the estate and will not prejudice the grant of general letters of administration when made.'''),
 ('Written submissions', '''20. That in support of this application, and by way of written submissions, the Applicant contends:

(a) The Succession Act empowers the court to appoint a person to represent an estate for the purposes of pending proceedings, and a limited grant of letters of administration ad litem may issue where the court is satisfied that representation is necessary and a suitable person consents (verify the section and current amendment).
(b) The Judicature (Court of Appeal Rules) Directions empower the court, on application by an interested party or on its own motion, to cause the legal representative of a deceased party to be made a party in place of the deceased (verify the rule number and title).
(c) The Civil Procedure Act preserves the inherent power to make such orders as may be necessary for the ends of justice and to prevent abuse of the process (verify the section and current form).
(d) The condition precedent is the absence of any grant sufficiently authorising representation of the estate; here the grant application has been pending since 2023 without being granted, and the appeal and the mediation cannot lawfully proceed to finalisation without representation.
(e) The appointment is limited, protective and reversible; it confers no general administration and may be conditioned on such terms as the court considers just, including supervision by the mediator and a time limit aligned to the mediation and the appeal.

We pray that this Honourable Court appoints the proposed administrator ad litem, substitutes her for the deceased in the appeal, adopts any settlement reached in the mediation, and authorises her to do all things necessary to give effect to it.'''),
 ('Summary of evidence', '''SUMMARY OF EVIDENCE

The Applicant shall, at the hearing of the application, adduce evidence to prove that BBBB is a fit and proper person to be appointed administrator ad litem for the estate of the late EEEE for the limited purpose of continuing and completing the mediation proceedings and Civil Appeal No. [NUMBER] of 2021.

LIST OF WITNESSES

1. A representative of the Applicant.
2. Any other witness with leave of court.

LIST OF DOCUMENTS

1. All annexures attached to the affidavit in support.
2. Any other document with leave of court.

LIST OF AUTHORITIES

1. The Succession Act (limited grants / administrator ad litem provision - verify current section)
2. The Civil Procedure Act (inherent powers - verify current section)
3. The Judicature (Court of Appeal Rules) Directions (substitution of deceased parties - verify current rule)
4. The authorities listed in the written submissions (verify each before filing)
5. Any other authority with leave of court'''),
 ('Prayer and truth', '''21. That whatever is stated herein is true and correct to the best of my knowledge and belief, save for such information whose source has been disclosed, which I also verily believe to be true.

PRAYER

The Applicant prays that this Honourable Court grants the orders sought in the notice of motion, with costs.'''),
 ('Jurat', '''SWORN / AFFIRMED by CCCC at Kampala this [day] of [month], 2026.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
EEEE Advocates, [address withheld]''')]
