from data_b import N
from data_ma import W
BATCH={'key':'barn_me_rbme','label':'Round barns, Maine','added':'2026-12-23 03:47'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('hexagon-barn-newport','Hexagon Barn','Newport','mec','landmark','standing',44.83444,-69.27607,'exact','view','drive','',
 'c1850–',
 "Six sides, not eight: this village barn is the only many-sided farm building known in Maine. It is joined by a low wing to a Greek Revival Cape house at the street corner and is thought to be as old as the house, about 1850. Nobody knows who built it. It has served as a garage.",
 'A two-story clapboard barn with six equal sides, a six-sided roof and a louvered cupola to match, on a fieldstone foundation.',
 "Maine's only one.",
 'At Spring and Railroad Streets, in the village. Private home: look from the street.',
 [W('Hexagon Barn'),NR('80000412')],
 brick='no'),
]
PIN_NOTES={'hexagon-barn-newport':"Published coordinate, moved about 3 m west to the middle of the six-sided roof on the aerial."}
