from data_b import N
from data_ma import W
BATCH={'key':'octagon_al_ocal','label':'Octagon houses and many-sided old buildings, Alabama','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('petty-roberts-beatty-octagon-house-clayton','Octagon House (Petty-Roberts-Beatty House)','Clayton','al','house','standing',31.87882,-85.44938,'exact','view','drive','',
 '1861–',
 "Union soldiers who came here in April 1865 said the house looked like a fort with windows. General Grierson used it as his headquarters. Benjamin Petty had built it between 1859 and 1861, after his wooden house burned. The walls are gravel concrete poured into molds; one account makes them a foot thick and another 17 inches. The town of Clayton bought the house in 1981 and lets it out for events.",
 'A two-story octagon with a porch and a cupola where chimneys and windows take turns.',
 'A fort with windows.',
 '103 North Midway Street. Owned by the town. Look from the sidewalk; ask the town about getting in.',
 [['Encyclopedia of Alabama: Octagon House','https://encyclopediaofalabama.org/article/octagon-house/'],W('Petty–Roberts–Beatty House'),NR('74000400')],
 brick='no',builder='Benjamin F. Petty',archw='Encyclopedia of Alabama: he built it'),
]
PIN_NOTES={
 'petty-roberts-beatty-octagon-house-clayton':'Moved from the published coordinate to the eight-sided house about 24 m north.',
}
