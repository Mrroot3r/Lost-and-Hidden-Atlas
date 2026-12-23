from data_b import N
from data_ma import W
BATCH={'key':'octagon_ky_ocky','label':'Octagon houses and many-sided old buildings, Kentucky','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('octagon-hall-franklin-ky','Octagon Hall','Franklin','ky','house','standing',36.80731,-86.55692,'exact','open','drive','',
 'about 1860–',
 "Hiding places for Confederate soldiers have been found under the front steps, above the closets and behind the kitchen cupboards. Andrew Caldwell sheltered wounded men here, and Union troops are said to have poisoned the well for it. The people he enslaved made the bricks, five-sided ones for the corners among them. Dates for the building run from 1847 to 1862. A fire took the cupola. A foundation bought the house in 2001 and runs it as a museum.",
 'A tall eight-sided red brick house, with a brick summer kitchen and a rebuilt log cabin behind.',
 'It has bricks with five sides.',
 '6040 Bowling Green Road (US 31W), north of Franklin. A museum run by volunteers. A local report in 2026 said it opens Thursday to Sunday; check the hours and ticket price before you go.',
 [['SAH Archipedia: Octagon Hall','https://sah-archipedia.org/buildings/KY-01-213-0061'],W('Octagon Hall'),['WKDZ Radio: Octagon Hall events','https://www.wkdzradio.com/?p=488120'],NR('80001667')],
 conf='mixed',brick='yes',bcol='red',hours='?',builder='Andrew Jackson Caldwell',archw='SAH Archipedia: built by him'),
N('octagon-cottage-beckton','Octagon Cottage','Beckton','ky','house','standing',36.96928,-86.04545,'exact','view','drive','',
 'about 1850–',
 "Four little octagons once stood round this one: an office, a carriage house, a wash house and a kitchen. Only the office was left when the place was listed. William Edmunds, a lawyer, built the cottage in the early or middle 1850s. It is one story, but the ceilings are 16 feet high. The four main rooms have six sides each and share one chimney ten feet square.",
 'A low eight-sided wooden house on a slight rise, with a tiny eight-sided office between it and the road.',
 'Its outbuildings were octagons too.',
 'Private, on Beckton-Rocky Hill Road about eight miles west of Glasgow. It can be seen from the road: look from there.',
 [NR('83002540')],
 brick='some',builder='William H. Edmunds',archw='the National Register form: built by him'),
]
PIN_NOTES={
 'octagon-hall-franklin-ky':'Moved from the published coordinate to the white eight-sided roof about 41 m north, among trees.',
 'octagon-cottage-beckton':'Moved from the published coordinate to the eight-sided roof about 20 m southeast.',
}
