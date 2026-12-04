"""Written submissions for the petitioner in reply on a preliminary point of law (gazetting not required for lower local council elections)."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
ELECTION PETITION NO. {{petition number}} OF {{year}}
IN THE MATTER OF {{enabling act and section}}
AND
IN THE MATTER OF {{election description and date}}

{{petitioner}} .................................. PETITIONER
VERSUS
1. {{first respondent}}
2. {{second respondent}} ......................... RESPONDENTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + "PETITIONER'S SUBMISSIONS ON THE PRELIMINARY POINT OF LAW", 'Verify the petition number, the enabling Act and the election described; confirm which party files the reply submissions and the order in which the preliminary point is argued.'),
 ('Issues', 'Your Worship, the issues for determination before this honourable court are that:\n\n1. Whether the election petition is premature in law?\n2. Whether the petition should be dismissed?', 'Frame only the preliminary issues for determination; do not re-argue the merits.'),
 ('Issue 1 - gazetting not required', 'It is NOT a requirement to gazette results of lower local council (village/parish) elections. Section {{lower councils section}} of the Local Governments Act as amended provides that an election petition relating to elections at village or parish shall be filed in the Magistrate Grade I Court having jurisdiction in that constituency. The point of not gazetting results of village/parish chairpersons was settled by the High Court in FDC v Electoral Commission, HCMC Nos. 234 and 238 of 2018, where the High Court rejected the application and held that it is not a requirement to gazette the village/parish chairpersons and hence any election petition so filed was proper. The respondents were sworn in (see the clearance letter issued by the second respondent filed before this court); gazetting, where it happens, happens before swearing in; if swearing in already transpired, the gazetting was overtaken by events. Wembabazi v NRM Elections Disputes Tribunal, HCMC No. 15 of 2020 (High Court rejected the application as it was overtaken by events).', 'Anchor the submission in the specific provision governing elections at village/parish level; annex the clearance/swearing-in letter; verify the decisions cited and their current standing before filing.'),
 ('Issue 1 - statutory interpretation', 'The main contention is a question of interpretation between two provisions in the same legislation, namely Section {{councils section}} and Section {{lower councils section}} of the Local Governments Act, the former conditioning petitions on notification by the Electoral Commission in the Gazette within fourteen days, the latter not. It is trite law, the literal rule of statutory interpretation, that statutes should be interpreted using the ordinary meaning of the language used unless a statute explicitly defines some terms otherwise; if the words are clear, they must be applied even though the intention of the legislature may have been different or the result harsh. The maxim expressum facit cessare tacitum applies: in the face of an express provision there is no room for reading an implication into legislation. The Local Governments Act is a special, self-contained statute and the court must consider the intention of the Legislature strictly construed; the court cannot legislate on the subject under the guise of interpretation against the will expressed by the enactment, nor impute an intention which cannot be inferred from the language used. The mischief sought to be remedied and the object and purpose of the provision should be examined; the court is only concerned with interpreting the law as it finds it.', 'Set out the conflicting provisions side by side; argue the ordinary meaning and the structure of the Act; avoid attributing intentions not grounded in the text.'),
 ('Issue 1 - overtaken by events', 'The gazetting was, in any event, overtaken by events: gazetting per the law happens before the swearing-in process, and in the instant matter the swearing-in of the elected chairpersons already transpired, as evidenced by the clearance letter. We accordingly pray that this court considers the respondents\' objection as overtaken by events and disallows it.', 'Tie the "overtaken by events" submission to annexed proof of swearing in or clearance; do not rely on it without evidence.'),
 ('Issue 2 - petition to proceed', 'The petition is not premature; it was filed within the statutory window measured from the notification of the results for the office in issue (or, in the alternative, the gazetting requirement does not apply or was overtaken by events). The preliminary point of law should be overruled and the petition should proceed to scheduling and hearing on its merits.', 'State precisely which timel ine computation the petitioner relies on; concede nothing that is not required by the statute.'),
 ('Prayer', 'Your Worship, it is our humble prayer that:\n\n1. the preliminary point of law be overruled;\n\n2. the petition be set down for scheduling and hearing on its merits;\n\n3. the costs of the preliminary point be in the cause.\n\nWe so pray.\n\n_____________________________\nCounsel for the Petitioner', 'Close with the prayer and the counsel signature block; do not seek costs of the whole petition at the preliminary stage without a basis.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [STATION] AT [PLACE]
ELECTION PETITION NO. [NUMBER] OF [YEAR]
IN THE MATTER OF THE LOCAL GOVERNMENTS ACT
AND
IN THE MATTER OF THE [OFFICE] ELECTION HELD ON THE [DATE] IN [CONSTITUENCY]

AAAA .................................. PETITIONER
VERSUS
1. BBBB
2. ELECTORAL COMMISSION .............. RESPONDENTS

'''
EXAMPLE = [
 ('Caption', CAPTION + "PETITIONER'S SUBMISSIONS ON THE PRELIMINARY POINT OF LAW"),
 ('Issues', '''Your Worship, the issues for determination before this honourable court are that:

1. Whether the election petition is premature in law?
2. Whether the petition should be dismissed?'''),
 ('Issue 1 - gazetting not required', 'It is NOT a requirement to gazette results of Local Council I Chairperson elections. Section [LOWER COUNCILS SECTION] of the Local Governments Act as amended provides that an election petition relating to elections at village or parish shall be filed in the Magistrate Grade I Court having jurisdiction in that constituency. The point of not gazetting results of village/parish chairpersons was settled by the High Court in FDC v Electoral Commission, HCMC Nos. 234 and 238 of 2018, where the High Court rejected the application and held that it is not a requirement to gazette the chairpersons and hence any election petition so filed was proper. The respondent was already sworn in, as is evident from the clearance letter issued by the second respondent filed before this court; gazetting happens before the swearing-in process; the swearing-in already transpired, which renders gazetting overtaken by events. Wembabazi v NRM Elections Disputes Tribunal, HCMC No. 15 of 2020.'),
 ('Issue 1 - statutory interpretation', 'The main contention is a question of interpretation between two provisions in the same legislation, namely Section [COUNCILS SECTION] and Section [LOWER COUNCILS SECTION] of the Local Governments Act; the former conditions an aggrieved candidate to file within fourteen days after notification of results by the Electoral Commission in the Gazette, the latter does not. It is trite law, the literal rule of statutory interpretation, that statutes should be interpreted using the ordinary meaning of the language of the statute unless a statute explicitly defines some of its terms otherwise; if the words are clear, they must be applied even though the intention of the legislature may have been different or the result harsh or undesirable. The maxim expressum facit cessare tacitum applies: in the face of an express provision there is no room for reading an implication into legislation. The Local Governments Act is a special, self-contained statute and the court must consider the intention of the Legislature strictly construed; the court cannot legislate on the subject under the guise of interpretation against the will expressed by the enactment, nor impute an intention which cannot be inferred from the language used. The mischief sought to be remedied and the object and purpose sought to be achieved should be examined; the court is only concerned with interpreting the law as it finds it, and not to enter upon a discussion as to what the law should be.'),
 ('Issue 1 - overtaken by events', 'The gazetting was, in any event, overtaken by events: gazetting per the law happens before the swearing-in process, and in the instant matter the swearing-in of the elected chairpersons already transpired, as evidenced by the clearance letter attached to the petition. We accordingly pray that this court considers the respondents\' objection as overtaken by events and disallows it.'),
 ('Issue 2 - petition to proceed', 'The petition is not premature; it was properly filed for elections at village/parish level, for which no gazetting is required, and in any event the gazetting was overtaken by events. The preliminary point of law should be overruled and the petition should proceed to scheduling and hearing on its merits.'),
 ('Prayer', '''Your Worship, it is our humble prayer that:

1. the preliminary point of law be overruled;

2. the petition be set down for scheduling and hearing on its merits;

3. the costs of the preliminary point be in the cause.

We so pray.

_____________________________
Counsel for the Petitioner''')]
