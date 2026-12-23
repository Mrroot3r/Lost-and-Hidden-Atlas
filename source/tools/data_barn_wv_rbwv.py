from data_b import N
from data_ma import W
BATCH={'key':'barn_wv_rbwv','label':'Round barns, West Virginia','added':'2026-12-23 03:47'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
TR=['Dale Travis round barn list','https://www.dalejtravis.com/rblist/rbwv.htm']
PLACES=[
N('hamilton-round-barn-mannington','Hamilton Round Barn (Mannington Round Barn)','Mannington','wv','landmark','standing',39.51645,-80.33775,'exact','open','drive','',
 '1911–1912',
 "Amos Hamilton had seen a round barn in Pennsylvania and wanted one, so his son A. A. Hamilton built it for him in 1911 and 1912. The first electric milking machine in Marion County worked here, among stalls for more than twenty cows. Upstairs were the hay and a small apartment. The West Augusta Historical Society has kept it as a museum since the 1980s.",
 'A true circle 66 feet across and 75 feet high, white clapboards with rows of house windows, a slate roof in two slopes and a six-sided cupola. An earth ramp takes wagons to the upper floor.',
 "Home of the county's first electric milking machine.",
 "338 Flaggy Meadow Road, at the edge of Mannington. The county visitors' bureau gives tours May through September, Sundays 1:30 to 4 pm, or by appointment with the West Augusta Historical Society; check first.",
 [W('Hamilton Round Barn'),['SAH Archipedia: Hamilton Round Barn','https://sah-archipedia.org/buildings/WV-01-MA21'],['Marion County visitors bureau: Hamilton Round Barn','https://marioncvb.com/tag/hamilton-round-barn'],NR('85001548')],
 brick='no',hours='?',builder='A. A. Hamilton',archw='SAH Archipedia: A. A. Hamilton built it for his father, Amos Hamilton'),
N('rankin-octagonal-barn-ravenswood','Rankin Octagonal Barn','Ravenswood','wv','landmark','standing',38.94601,-81.69551,'exact','view','drive','',
 'c. 1890s',
 "George L. Rankin was a preacher, a lecturer and a state legislator, and his family farmed out of this eight-sided barn. Neighbors remembered a Pennsylvania carpenter named Carmichael as the man who framed it. Sources put it anywhere from about 1890 to 1905. A round-barn list says it was rebuilt in 2003, and the roof is whole today.",
 'Eight sides of 24 feet each, in wide upright boards, resting on single stones. The roof comes in two parts with a step between, under a boarded-up eight-sided cupola.',
 '',
 'On Wilding Road, east of Ravenswood; it can also be seen from Interstate 77. Private farm: look from the road.',
 [W('Rankin Octagonal Barn'),NR('85001551'),TR],
 conf='mixed',brick='no'),
N('concrete-octagon-barn-charles-town','Concrete octagon barn, Charles Town','Charles Town','wv','landmark','standing',39.26273,-77.90991,'exact','ask','drive','',
 'date unknown',
 "Concrete is a rare thing to make an eight-sided barn of, and this one also trails a long straight wing with a house at the far end. A round-barn list records it, with no builder and no date.",
 'An eight-sided concrete barn with a windowed cupola, under the same reddish roof as its long wing.',
 'A barn, a long wing and a house, all in one.',
 'Off US 340 and County Route 13 near Charles Town. Private home, back from the road among trees: ask before you go in.',
 [TR],
 brick='no'),
]
PIN_NOTES={
'hamilton-round-barn-mannington':"The middle of the round roof on the aerial.",
'rankin-octagonal-barn-ravenswood':"The middle of the eight-sided roof on the aerial, south of Wilding Road.",
'concrete-octagon-barn-charles-town':"The middle of the eight-sided roof on the aerial, at the east end of the long wing.",
}
