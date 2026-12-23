from data_b import N
from data_ma import W
BATCH={'key':'octagon_wa_ocwa','label':'Octagon houses and many-sided old buildings, Washington','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('gallaher-octagon-house-bridgeport','Gallaher House','Bridgeport','wa','house','standing',48.00757,-119.67692,'exact','view','drive','',
 'about 1914–; moved 1993–94',
 "Eight bedrooms, each about 8 by 10 feet, open off a round landing at the top of a spiral stair. James Kinney built the house about 1914 as a gift for his daughter Ruth and her husband, on a lonely ranch on Dyer Hill. It was falling apart by 1993, when it was sold and moved to Bridgeport. An eight-foot slice came off the top so that it could pass under a power line. The roof has sixteen dormers, eight of them with oval windows.",
 'A white wooden octagon under a steep pointed roof, with two rings of dormers and a porch of fluted columns.',
 'The top was cut off to get it under a power line.',
 '600 12th Street Southwest. Private home. Look from the street.',
 [['Douglas County Museum: Gallaher House','https://douglascountymuseum.com/gallaher-house/'],W('Gallaher House'),NR('75001848')],
 brick='no',builder='James Kinney',archw='Douglas County Museum: built by him'),
]
PIN_NOTES={
 'gallaher-octagon-house-bridgeport':'The ring of dormers round the pointed roof shows plainly on the aerial.',
}
