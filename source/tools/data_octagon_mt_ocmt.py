from data_b import N
from data_ma import W
BATCH={'key':'octagon_mt_ocmt','label':'Octagon houses and many-sided old buildings, Montana','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('wamsley-octagon-house-hamilton','Other C. Wamsley House','Hamilton','mt','house','standing',46.24805,-114.16150,'site','view','drive','',
 '1909–',
 "Other Wamsley, a contractor who came for the Bitterroot apple boom, designed and built this house in 1909, long after octagons had gone out of fashion. It is one of three two-story octagons in Montana. A window bay sticks out over the front door in a point. He also started the town's first public Halloween party.",
 'A two-story octagon with a wide porch on Doric columns and stone-like concrete blocks.',
 'He gave Hamilton its first town Halloween.',
 '200 North 5th Street. Private home. Look from the sidewalk.',
 [W('Other C. Wamsley House'),['National Register form (PDF)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/88001285_text']],
 brick='no',arch='Other C. Wamsley',builder='Other C. Wamsley',archw='the National Register form: designed and built by him'),
N('malmborg-school-bozeman','Malmborg School','Bozeman','mt','school','standing',45.67120,-110.83734,'exact','view','drive','',
 '1905–',
 "The stable was put where pupils could keep an eye on their horses through the windows. This is the only eight-sided school in Montana, built in 1905, and it was still a one-room school in 2019, with 12 pupils and one teacher. The open porch has since been closed in, the bell tower taken off and the boards covered in stucco.",
 'A small eight-sided school painted red, behind a red fence at a road corner.',
 'You could watch your horse from your desk.',
 'East of Bozeman. It is a working school: look from the road only, and do not stop there while children are about.',
 [W('Malmborg School'),NR('81000349')],
 brick='no'),
]
PIN_NOTES={
 'wamsley-octagon-house-hamilton':'Placed on the many-angled roof at the corner of North 5th Street that fits the position in the National Register form; trees and shade cover part of it.',
 'malmborg-school-bozeman':'Moved from the published coordinate, in a hayfield, to the red-brown many-sided roof beside a play yard at the road corner, about 215 m southwest.',
}
