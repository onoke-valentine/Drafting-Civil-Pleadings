"""Written submissions for the respondent on a preliminary point of law: the election petition is premature (gazetting)."""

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
 ('Caption', CAPTION_TEMPLATE + "1ST AND 2ND RESPONDENTS' SUBMISSIONS ON THE PRELIMINARY POINT OF LAW", 'Verify the petition number, the enabling Act and the election described, and the exact description of the petitioner and respondents; confirm which respondent files these submissions.'),
 ('Issues', 'Your Worship,\n\nThis Petition was filed by the petitioner in this honourable court seeking various remedies under the {{enabling act}}. Upon filing a response, a preliminary point of law was raised to be addressed by this court before proceeding with scheduling or the main suit.\n\nThe issues that arise are:\ni) whether the election petition is premature in law;\nii) whether the petition should be dismissed.', 'Frame only the preliminary issues actually taken; do not argue the merits of the petition in the preliminary submissions.'),
 ('Issue 1 - premature', 'The position of timelines in local council elections was settled by the Court of Appeal in Byakatonda Godfrey v Kamahingo Emmanuel and Another (Election Petition Appeal 45 of 2021) [2022] UGCA 314, where the Court held that the provisions of Section {{limitations section}} of the Local Governments Act regarding timelines are set by the Legislature through statute and are mandatory in nature; time begins to run as soon as the Electoral Commission publishes the winner in the official Gazette. That Court relied on Makula International v Cardinal Nsubuga SCCA No. 4 of 1981 [1982] UGSC 2 for the preposition that a court has no inherent or residual jurisdiction to vary a time prescribed by statute in mandatory words unless the statute gives the courts the power to enlarge the time. Similarly, in Kijjambu Sowedi v Ssebidde Stephen Ssesanga and Another (Election Petition No. 5 of 2026) [2026] UGHC 1180 (22 September 2026), the High Court, citing Byakatonda Godfrey v Kamahingo Emmanuel and Another, considered the computation of time and found Section {{limitations section}} of the Local Governments Act to be mandatory: the fourteen days start running as soon as the Electoral Commission publishes the winning candidate in the Gazette. The Evidence Act (Section 80, Cap 8) enjoins court to presume the genuineness of a Gazette, which means disregarding other sources of information about election results. A cause of action for an election petition is legally derived from the publication of the results in the Gazette; lodging a petition before gazetting occurs makes it premature, a nullity and incurably defective. Zawedde Aidah v Attorney General & Electoral Commission (Constitutional Petition No. 001 of 2014), decided by a five-justice panel of the Constitutional Court on 4 May 2021; Byarugaba Mustafa & 2 Others v Ampaire & 2 Others (Local Government Election Petition No. 11 of 2011) [2021] UGHCEP 9. The results of this election have not been published in the Gazette; the figures pleaded are not verified results; filing must wait for the Gazette.', 'Quote the statutory limitation provision verbatim and verify the current section numbering; the gazette requirement is the core submission; attach or refer to the gazette where it exists; verify each citation against the current law reports before filing.'),
 ('Issue 2 - dismissal', 'Considering the nature of election petitions and the stringent rules governing them, and the mandatory character of the gazetting and fourteen-day window, the petition is premature, lacks a cause of action in law and is void ab initio. Court should be pleased to strike out the petition with costs.', 'Confine the prayer to striking out with costs; do not seek punitive costs without a basis.'),
 ('Prayer', 'Your Worship, from the above legal provisions, it is the respondents\' submission that this petition is premature, lacks a cause of action in law and is void ab initio. Court should be pleased to strike out the petition with costs.\n\nWe so pray,\n\n_____________________________\nCounsel for the Respondents', 'Close with the prayer and the counsel signature block; do not append fabricated authorities.')]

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
 ('Caption', CAPTION + "1ST AND 2ND RESPONDENTS' SUBMISSIONS ON THE PRELIMINARY POINT OF LAW"),
 ('Issues', '''Your Worship,

This Petition was filed by the petitioner in this honourable court seeking various remedies under the Local Governments Act. Upon filing a response, a preliminary point of law was raised to be addressed by this court before proceeding with scheduling or the main suit.

The issues that arise are:
i) whether the election petition is premature in law;
ii) whether the petition should be dismissed.'''),
 ('Issue 1 - premature', 'It is trite law under the Local Governments Act that a person qualified to petition who is aggrieved by a declaration of the results of an election may petition the court having jurisdiction in the constituency, and that an election petition shall be filed within fourteen (14) days after the day on which the results of the election have been notified by the Electoral Commission in the Gazette. The position of timelines in local council elections was settled by the Court of Appeal in Byakatonda Godfrey v Kamahingo Emmanuel and Another (Election Petition Appeal 45 of 2021) [2022] UGCA 314, where the Court held that the statutory provisions regarding timelines are mandatory in nature; time begins to run as soon as the Electoral Commission publishes the winner in the official Gazette. The Court relied on Makula International v Cardinal Nsubuga SCCA No. 4 of 1981 [1982] UGSC 2 for the preposition that a court has no inherent or residual jurisdiction to vary a time prescribed by statute in mandatory words unless the statute gives the courts the power to enlarge the time. Similarly, in Kijjambu Sowedi v Ssebidde Stephen Ssesanga and Another (Election Petition No. 5 of 2026) [2026] UGHC 1180 (22 September 2026), the High Court found the fourteen-day provision mandatory: the fourteen days start running as soon as the Electoral Commission publishes the winning candidate in the Gazette. The Evidence Act (Section 80, Cap 8) enjoins court to presume the genuineness of a Gazette. A cause of action for an election petition is legally derived from the publication of the results in the Gazette; lodging a petition before gazetting occurs makes it premature, a nullity and incurably defective. Zawedde Aidah v Attorney General & Electoral Commission (Constitutional Petition No. 001 of 2014), decided by a five-justice panel of the Constitutional Court on 4 May 2021; Byarugaba Mustafa & 2 Others v Ampaire & 2 Others (Local Government Election Petition No. 11 of 2011) [2021] UGHCEP 9. From the facts before this honourable court, the results have not been published in the Gazette; the petition keeps referring to figures not recognised anywhere. Filing must wait for the Gazette.'),
 ('Issue 2 - dismissal', "Considering the nature of election petitions and the stringent rules governing them, the petition is premature, lacks a cause of action in law and is void ab initio. Court should be pleased to strike out the petition with costs."),
 ('Prayer', '''Your Worship, from the above legal provisions, it is the respondents' submission that this petition is premature, lacks a cause of action in law and is void ab initio. Court should be pleased to strike out the petition with costs.

We so pray,

_____________________________
Counsel for the Respondents''')]
