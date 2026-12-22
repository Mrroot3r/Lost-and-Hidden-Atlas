# County courthouses of Rhode Island the Atlas did not yet have.
# Read from Wikipedia, the National Register records and forms and the Courthouse Center for the Arts.
from data_b import N
from data_ma import W

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def F(g): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + g]
def CC(n): return ['courthouses.co: the county\'s courthouses', 'https://courthouses.co/?p=' + n]

BATCH={'key':'court_ri','label':'County courthouses, Rhode Island','added':'2026-12-22 15:33'}

PLACES=[
N('washington-county-courthouse-west-kingston','Washington County Court House (Courthouse Center for the Arts)','West Kingston','risouth','gov','standing',41.48424,-71.55587,'exact','open','drive','','1892–1894',
  'The county court sat in the 1775 Colony House in Kingston until it ran out of room. The new courthouse was put at West Kingston because the railroad and a new main road crossed there, handy for lawyers and judges coming by train. Leslie P. Langworthy of Providence designed it in the heavy Romanesque of H. H. Richardson; it took two years and $40,000 and was finished in 1894, with electricity, steam heat and plumbing. An arts center bought it in 1989.',
  look='Rough light granite with bands and arches of darker granite, a four-story square tower with a pyramid roof at one corner and a round turret with a cone roof at another. Inside, the Register form found the original stained cypress paneling, carved stair posts and two upstairs courtrooms largely intact.',
  hook='Put beside the tracks so the judges could come by train.',
  accn='The Courthouse Center for the Arts, 3481 Kingstown Road, West Kingston. It opens for shows, classes and events rather than at daily hours; its page mentions tours of the building for groups. Check its calendar.',
  links=[W('Washington County Courthouse (Rhode Island)'), F('5212a489-2321-44c6-aaa5-b7d54acec765'), NR('92001542'),
         ['Courthouse Center for the Arts: about us','https://courthousearts.org/about-us']],
  conf=None, brick='no', bcol='none', hours='?', arch='Leslie P. Langworthy', archw='National Register form'),
]

PIN_NOTES={
 'washington-county-courthouse-west-kingston':'The National Register position was on the road; moved about 39 m on the aerial onto the cross-gabled building with its corner tower and round turret.',
}
