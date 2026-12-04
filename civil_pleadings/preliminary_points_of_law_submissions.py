"""Respondent's written submissions on preliminary points of law."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
{{cause number}}
{{matter title}}

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'RESPONDENT\'S SUBMISSIONS ON PRELIMINARY POINTS OF LAW', 'Verify the cause number, the matter title (IN THE MATTER OF ...), the parties and the capacity in which the submissions are filed; confirm leave of the court to raise the points is not required before the hearing.'),
 ('Introduction and brief facts', 'Your {{title}},\n\n{{brief facts}}.\n\nThe points that arise are:\n(i) {{point one}};\n(ii) {{point two}};\n(iii) {{point three}}.', 'Keep the brief facts short and tied to the pleadings; do not convert the preliminary objections into a trial of the merits; identify the exact pleadings and orders on which each point arises.'),
 ('The law on preliminary points', 'Order 6 rule 28 of the Civil Procedure Rules provides that a party is entitled to raise by his or her pleadings any point of law, which when so raised is capable of disposing of the suit, to be set down for hearing and disposed of at any time before the hearing.\n\nIn {{preliminary objection authority}}, the court observed that a preliminary objection consists of a point of law which has been pleaded, or which arises by clear implication out of the pleadings, and which if argued as a preliminary point may dispose of the suit; in any preliminary objection there is no room for ascertainment of facts through affidavit or oral evidence.', 'Quote the current rule number and wording correctly; verify the authority is good law; confine the objection to points of law that dispose of the matter without fact-finding.'),
 ('Jurisdiction', 'THE COURT DOES NOT HAVE JURISDICTION TO ENTERTAIN THIS MATTER\n\nThe law is that a court shall not try a matter without jurisdiction. Jurisdiction is a creature of statute and it is what gives court the power or capacity to act in relation to a subject matter.\n\nIn {{jurisdiction authority}}, the court held that jurisdiction is everything, without it a court has no power to take one more step.\n\n{{jurisdiction application}}.', 'Identify the specific statute conferring (or divesting) jurisdiction; if the objection is based on exhaustion of statutory remedies or a mandatory tribunal forum, identify the exact provision; ground the point in the pleadings, not in new evidence. Typical authorities: Desai v Warsama (1967) EA 351; Pulkeria Nakaggwa v Kiggundu [1978] HCB 310; Owners of Motor Vessel Lillian v Caltex Oil (Kenya) Ltd [1989] KLR 1.'),
 ('No cause of action', 'THE APPLICANT HAS NO CAUSE OF ACTION\n\n{{cause of action authority}}.\n\n{{cause of action application}}.', 'Only include this point if it genuinely arises from the pleadings; if not, delete the section and adjust the issues list.'),
 ('Abuse of process and exhaustion of statutory remedies', 'THE SUIT IS AN ABUSE OF THE COURT PROCESS\n\n{{abuse of process authority}}.\n\n{{abuse of process application}}.', 'The statutory remedies point must name the unexhausted remedy and its mandatory nature; do not merge distinct points into one.'),
 ('Prayer', 'Your {{title}}, it is our humble prayer that the preliminary points of law be upheld and that this application/cause be dismissed with costs to the Respondent.\n\nDATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nCOUNSEL FOR THE RESPONDENT\n\nDRAWN & FILED BY:\n{{filing details}}', 'State the prayer precisely (dismissal/dismissal with costs/costs in any event); sign and date; serve on the other side.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN {{court}}
{{cause number}}
{{matter title}}

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + "RESPONDENT'S SUBMISSIONS ON PRELIMINARY POINTS OF LAW"),
 ('Introduction and brief facts', '''Your Worship,

The Applicant filed this application alleging violation of his rights. The Respondents opposed the application by an affidavit in reply. The Respondents raise the following preliminary points of law to wit:

(i) The court does not have jurisdiction to entertain this matter, as it pertains to a tax issue.

(ii) The Applicant has no cause of action against the Respondents.

(iii) The suit is an abuse of the court process, as statutory remedies were never exhausted.'''),
 ('The law on preliminary points', '''Order 6 rule 28 of the Civil Procedure Rules provides that a party is entitled to raise by his or her pleadings any point of law which when so raised is capable of disposing of the suit, to be set down for hearing and disposed of at any time before the hearing.

In Yaya Farajallah v Obur Ronald & Ors, the court observed that a preliminary objection consists of a point of law which has been pleaded, or which arises by clear implication out of the pleadings, and which if argued as a preliminary point may dispose of the suit; in any preliminary objection, there is no room for ascertainment of facts through affidavit or oral evidence.'''),
 ('Jurisdiction', '''THE COURT DOES NOT HAVE JURISDICTION TO ENTERTAIN THIS MATTER

The law is that a court shall not try a matter without jurisdiction. Jurisdiction is a creature of statute and it is what gives court the power or capacity to act in relation to a subject matter.

In Desai v Warsama (1967) EA 351 it was observed that lack of jurisdiction goes far beyond any error, omission, or irregularity; in Pulkeria Nakaggwa v Kiggundu [1978] HCB 310, it was observed that jurisdiction of courts is a creature of statute; and in Owners of Motor Vessel Lillian v Caltex Oil (Kenya) Ltd [1989] KLR 1, the court held that jurisdiction is everything, without it a court has no power to take one more step.

Section 14 of the Tax Appeals Tribunal Act provides for a party aggrieved by a decision of the Commissioner of URA emanating from a taxing Act to appeal to the Tax Appeals Tribunal. The forums provided by statute are mandatory and must be followed by all parties.'''),
 ('No cause of action', '''THE APPLICANT HAS NO CAUSE OF ACTION

The Applicant seeks to challenge objection decisions under a taxing Act. Under the scheme of the taxing Acts, the statutory remedies are mandatory; the Applicant's grievance, if any, is remediable before the Tax Appeals Tribunal and not by this court. The application as pleaded discloses no cognisable cause of action against these Respondents.'''),
 ('Abuse of process and exhaustion of statutory remedies', '''THE APPLICATION IS AN ABUSE OF THE COURT PROCESS

The Applicant did not exhaust the statutory remedies prescribed by the taxing Acts before resorting to this court. Filing the application before seeking the statutory remedies renders the suit an abuse of the process of this court, and it is liable to be struck out with costs.'''),
 ('Prayer', '''Your Worship, it is our humble prayer that the preliminary points of law be upheld and that this application be dismissed with costs to the Respondents.

DATED at [place] this [day] day of [month], 20[year].

____________________________
COUNSEL FOR THE RESPONDENT

DRAWN & FILED BY:
[FIRM] ADVOCATES, [address withheld]''')]
