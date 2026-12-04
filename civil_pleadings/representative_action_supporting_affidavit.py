"""Supporting affidavit for a representative-action chamber summons."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
MISCELLANEOUS CAUSE NO. {{cause number}} OF {{year}}
(IN THE MATTER OF {{subject matter}})
(IN THE MATTER OF A REPRESENTATIVE ACTION)

{{intending plaintiffs}} .................................. APPLICANTS/INTENDING PLAINTIFFS
VERSUS
{{respondents}} .................................. RESPONDENTS/INTENDING DEFENDANTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS', 'Verify the caption and parties exactly as in the chamber summons and the intended suit.'),
 ('Deponent and authority', 'I, {{deponent}} of {{deponent address}}, do hereby solemnly swear and state as follows:\n\n1. I am {{deponent capacity}} and swear this affidavit in that capacity.\n\n2. I am the {{deponent role in intended suit}} and have been duly authorised by {{authority basis}} to swear this affidavit for and on behalf of {{applicants}}. A copy of the authority is attached and marked Annexure “A”.', 'Attach the actual authority or mandate; state who signed it and when; without authority the deponent cannot swear for the class.'),
 ('Facts supporting the representative order', '3. That {{applicants}} wish to file a suit for {{intended cause of action}} against {{respondents}} concerning {{subject matter}}.\n\n4. That {{applicants and others}} have the same cause of action against {{respondents}}.\n\n5. That {{respondents conduct}} without any colour of right, as more particularly shown in {{annexures describing conduct}}.\n\n6. That the persons affected by {{respondents conduct}} are {{number affected}} and they all seek the same relief, namely {{same relief}}.\n\n7. That {{applicants}} are in lawful possession, occupation or are entitled to {{subject matter}} and were not aware of {{impugned process}}.', 'Use consistent identifiers for the land, company or asset; quote the authority and possession facts; do not state the number affected beyond the evidence.'),
 ('Convenience and knowledge', '8. That a representative suit would be more expeditious and convenient than separate suits by all affected persons seeking the same remedy against the same respondents.\n\n9. That I was advised by {{advocate}}, which advice I verily believe to be true, that {{advice received}}.\n\n10. That {{specific meeting, publication or warning}} occurred on {{date}} and a copy is attached and marked {{annexure mark}}.', 'State the advice actually received and from whom; attach the meeting minutes, radio notice, search or instruction; exclude unverified hearsay.'),
 ('Truth and prayer', '11. That these proceedings are intended to protect the common interest and avoid conflicting decisions on the same questions.\n\n12. That whatever is stated herein is true to the best of my knowledge and belief, save for matters identified as information whose source is disclosed.\n\nSWORN / AFFIRMED by the deponent at {{jurat place}} this {{jurat day}} day of {{jurat month}}, {{jurat year}} before:\n\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'The jurat is completed only before an authorised commissioner; the affidavit must be read and, where necessary, corrected by the deponent before signing.')]
CAPTION = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT [STATION]
MISCELLANEOUS CAUSE NO. [NUMBER] OF 20[YEAR]
(IN THE MATTER OF LAND AT [LOCATION])
(IN THE MATTER OF A REPRESENTATIVE ACTION)

1. AAAA
2. BBBB .................................. APPLICANTS/INTENDING PLAINTIFFS
VERSUS
1. CCCC
2. DDDD .................................. RESPONDENT/INTENDING DEFENDANTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS'),
 ('Deponent and authority', 'I, [DEPONENT] of [address withheld], do hereby solemnly swear and state as follows:\n\n1. I am [capacity] and swear this affidavit in that capacity.\n\n2. I am the [1st] intended plaintiff/applicant and have been duly authorised by [authority basis] to swear this affidavit for and on behalf of [applicants]. A copy of the authority is attached and marked Annexure “A”.'),
 ('Facts supporting the representative order', '3. That the applicants wish to file a suit for trespass to land situated at [location] against the respondents.\n\n4. That the applicants and other intended plaintiffs have the same cause of action against the respondents.\n\n5. That the respondents surveyed or started registration of the disputed land without notice to or authority from the applicants, as more particularly shown in [annexures].\n\n6. That the persons affected by the respondents’ conduct are [number] and they all seek the same relief, namely a declaration of lawful ownership, permanent injunction, mesne profits, damages, interest and costs.\n\n7. That the applicants are in lawful possession, occupation and utilisation of the disputed land and were not aware of the impugned process.'),
 ('Convenience and knowledge', '8. That a representative suit would be more expeditious and convenient than separate suits by all affected persons seeking the same remedy against the same respondents.\n\n9. That I was advised by [FIRM] Advocates, which advice I verily believe to be true, that a representative action would be more expeditious and convenient.\n\n10. That [meeting or radio announcement] occurred on [date] and a copy is attached and marked Annexure “B”.'),
 ('Truth and prayer', '11. That these proceedings are intended to protect the common interest and avoid conflicting decisions on the same questions.\n\n12. That whatever is stated herein is true to the best of my knowledge and belief, save for matters identified as information whose source is disclosed.\n\nSWORN / AFFIRMED by the deponent at [PLACE] this [day] day of [month], 20[year] before:\n\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
