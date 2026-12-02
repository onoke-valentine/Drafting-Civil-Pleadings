"""Two anonymised OCR-informed witness statement examples.

Source ordering was inconsistent. These examples are reorganised and contain
allegations, not established facts. Personal and geographical names are masked.
"""

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [COURT STATION]
HOLDEN AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ........................................................ PLAINTIFF
VERSUS
YYYY ....................................................... DEFENDANT

PLAINTIFF'S WITNESS STATEMENT'''
CLOSING = '''SWORN / SIGNED at [place] this [day] of [month], [year].
By the said ZZZZ

____________________________
DEPONENT / WITNESS

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
M/s MMMM & Co. Advocates
[address withheld]

CERTIFICATE OF TRANSLATION

I, NNNN of M/s MMMM & Co. Advocates, being knowledgeable and proficient in both [language] and English, certify that ZZZZ freely and voluntarily made this statement in [language] in my presence, that it was translated into English, and that it was read over and explained to the witness in [language]. The witness appeared to understand and acknowledge its contents and freely and voluntarily signed the statement.

____________________________
TRANSLATOR

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS'''

NEIGHBOUR = [
('Caption', CAPTION),
('Introduction', 'I, ZZZZ of M/s MMMM & Co. Advocates, [address withheld], do state as follows:'),
('Capacity and familiarity', '''1. That I am a male adult Ugandan of sound mind and a witness for the Plaintiff in this matter and do depone this in such capacity.

2. That I am 52 years old and a resident of [village], [ward], [town council] in [district].

3. That I am a neighbour of the suit land to the west and I am the son of the late AAAA.

4. That I know the Plaintiff XXXX, who is the son of the late BBBB, and we all belong to [clan].

5. That I am also well conversant with the suit land and it measures in or around six acres.'''),
('Land history', '''6. That the suit land measuring six acres forms part of land acquired by the late BBBB in 1963, measuring in total in or about 80 acres.

7. That the said 80 acres acquired by the late BBBB was separate and distinct from the customary land he had acquired together with his father CCCC, also in 1963, measuring in or around 100 acres.

8. That the lands were separated by the road from [town] to [destination].

9. That BBBB's land was neighboured to the north by the road, to the east by DDDD, to the south by EEEE and to the west by FFFF. The land acquired by CCCC together with BBBB was neighboured to the east by GGGG, to the north by HHHH, to the west by JJJJ and to the south by the road.'''),
('Personal knowledge', '''10. That my knowledge of the ownership of the said land by BBBB began in or around the 1980s because my father, the late AAAA, temporarily stayed on the land from 1981 to 1989 and one of my siblings is buried thereon.

11. That my father's temporary settlement on BBBB's land was partly because he had earlier been involved in a land dispute where he was staying, which forced him to seek refuge on his clan brother's land. I stayed and grew up on the land until we fled because of an insurgency.

12. That BBBB primarily used the land for cultivation, habitation and rearing cattle.

13. That the Defendant is the son of KKKK, who was a brother of BBBB.

14. That at the time I and my father stayed on BBBB's land, KKKK was living at [village] in [sub-county].

15. That CCCC, who was also KKKK's father and grandfather to the Defendant, was living on his portion of land across the road, which he had earlier acquired in 1963 together with the Plaintiff's father BBBB.'''),
('Reported dispute and mediation', '''16. That in 2023, after returning from prison where he had served a sentence of 12 years, the Defendant built grass-thatched huts on the portion of land belonging to BBBB, claiming it belonged to his grandfather CCCC, although CCCC's land was across the road.

17. That in 2024 the Plaintiff reported the matter to police at [station]. The clan chief intervened with mediation, during which it was agreed that 20 acres be given to KKKK's family after they refused to settle on their customary land across the road.

18. That the Plaintiff consented and carved out 20 acres of his father's land to the east, beginning from [road] and moving south west to [stream]. The Defendant and his siblings remain thereon and have since sold off a portion.

19. That despite this arrangement, the Defendant has again gone past the 20 acres formerly given to him and into the Plaintiff's land measuring six acres, building four grass-thatched huts and cultivating it.

20. That several attempts at mediation failed.'''),
('Position and truth', '''21. That customarily the Defendant had a right to a portion of the land across the road, but the Defendant and his siblings rejected it and instead disturbed the Plaintiff, who is living on his father's land.

22. That I aver and contend that the suit land belongs to the Plaintiff's family, having been acquired by inheritance from the late BBBB, and that the Defendant is a trespasser.

23. That whatever is stated herein is true and correct to the best of my knowledge, information and belief and, where information is from another source, the source is disclosed.'''),
('Execution and translation', CLOSING),
]

COMMUNITY = [
('Caption', CAPTION),
('Introduction', 'I, ZZZZ of M/s MMMM & Co. Advocates, [address withheld], do state as follows:'),
('Capacity and community role', '''1. That I am a male adult Ugandan of sound mind and a witness for the Plaintiff in this matter and do depone this in such capacity.

2. That I am 45 years old and a resident of [village], [ward], [town council] in [district].

3. That I am from [clan] and consider both parties to be my uncles and I am also well conversant with the suit land.

4. That I am also the Hoe Chief of the area where the suit land is situated and have served for the past 10 years in this role.

5. That the primary role of a Hoe Chief is to ensure that community members respect each other's land boundaries and to help with mediation and community mobilisation.

6. That I have known this dispute for about three years, as it erupted in 2023.'''),
('Initial report', '''7. That in 2023 I received a report from the Plaintiff that the Defendant had trespassed on his land and was erecting a grass-thatched hut, and I considered it prudent to stop him as the Hoe Chief.

8. That I thereafter went to the Defendant and told him to stop further construction on the Plaintiff's land since his known customary land was across the road to the north of the Plaintiff's land.

9. That the Defendant replied that he would not listen to me but would continue construction, which statement I reported to the Plaintiff.

10. That the Plaintiff thereafter reported a case of trespass by the Defendant and his siblings to [police station].

11. That before police could process the file, traditional leaders sought to have the matter settled by mediation since the parties were clan brothers.'''),
('Mediation', '''12. That on [date] in 2023 the clan leader called a mediation meeting between the parties, at which the following was discussed:

(a) Since the Plaintiff had earlier given a family and/or its widow 17 acres on the portion of CCCC, a portion should also be given to the family of DDDD, from which the Defendant comes; the Plaintiff did not oppose this.

(b) The clan leader and the Plaintiff identified about 20 acres on the portion acquired by CCCC and BBBB, north of the suit land across [road].

(c) The Defendant and his siblings refused this, saying they had already constructed on the suit land and that the land carved out for them should be left to the family of BBBB, headed by the Plaintiff.

13. That the Plaintiff consented after consultation and the community returned to BBBB's land to the south, where 20.5 acres was carved out and given to DDDD's family, of which the Defendant was the head.

14. That members of DDDD's family continued to construct and cultivate the 20.5 acres without interruption from the Plaintiff. A surveyor and another community representative physically measured the land and I was present as Hoe Chief.

15. That the physical boundaries were an anthill at [road] to the north, a tree in the middle and another tree at [stream] to the south west; [stream] was to the east.'''),
('Later events and knowledge', '''16. That after this resolution, the Defendant again crossed the identified boundaries to the south west into the Plaintiff's land and built four grass-thatched huts, leading to this suit.

17. That the Plaintiff reported back to the clan leader, who ordered the Defendant to remove the houses, but he refused.

18. That I also know the suit land through my own experience: my mother EEEE brought me to BBBB's land when I was about five years old, and I grew up and still live there.

19. That during this time the Plaintiff has been the elder of his late father's family and, according to the witness's account of local custom, is responsible for protecting the land left by his father.

20. That the Plaintiff showed me where to cultivate, and it is that portion which I say the Defendant entered despite the earlier resolution.

21. That in or around 2000, BBBB and his wife FFFF called me and my mother and told us to stay on the land and cultivate it, saying it was their land.

22. That they said the customary land was across the road but that we were free to cultivate BBBB's land; since then I have lived and cultivated there without a problem.'''),
('Boundaries and position', '''23. That the Defendant's customary land is to the north across [road], neighboured by GGGG to the east, HHHH to the west and JJJJ to the north.

24. That the Plaintiff's land was surrounded by [stream] before the clan resolution, with KKKK to the east across the stream, LLLL to the south, PPPP to the west and [road] to the north.

25. That several attempts at mediation failed.

26. That I aver and contend that the suit land belongs to the Plaintiff's family by inheritance from the late BBBB and that the Defendant is a trespasser.

27. That whatever is stated herein is true and correct to the best of my knowledge, information and belief and, where information is from another source, the source is disclosed.'''),
('Execution and translation', CLOSING),
]
