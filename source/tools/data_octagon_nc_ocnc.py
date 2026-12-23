from data_b import N
from data_ma import W
BATCH={'key':'octagon_nc_ocnc','label':'Octagon houses and many-sided old buildings, North Carolina','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('inkwell-octagon-house-engelhard','The Inkwell (Octagon House)','Engelhard','nc','house','standing',35.48459,-76.05172,'exact','open','drive','',
 'about 1857–',
 "Boards laid one on another make the walls of this house, with no posts except round the doors and windows. Dr. William Sparrow built it about 1857 near Lake Mattamuskeet and died in it in 1862. Six rooms share one chimney in the middle, which has four fireplaces. Local people formed a group in 1976 to buy and restore it. An orchard of old apple kinds grows on the grounds.",
 'A two-story, eight-sided stuccoed house on brick piers, with a shingle roof and one chimney at the center.',
 'Six rooms round one chimney.',
 '30868 US 264, in the Lake Landing district. Owned by the nonprofit that restored it. It keeps no regular hours, but holds open houses and shows groups by arrangement.',
 [['Coastal Review, May 2019: the octagon house','https://coastalreview.org/2019/05/hyde-county-octagon-house-to-open-doors/'],W('Inkwell (Lake Landing, North Carolina)'),NR('78001960')],
 brick='no',hours='?',builder='Dr. William T. Sparrow',archw='Wikipedia: built by him'),
N('falcon-tabernacle-falcon','Falcon Tabernacle','Falcon','nc','worship','standing',35.19386,-78.64725,'exact','view','drive','',
 '1898–; moved 1974',
 "A tornado supplied the lumber. Julius Culbreth, the founder of Falcon, had this prayer hall built in 1898 from the trees it had pulled up, and picked eight sides because they reminded him of revival tents. On January 30, 1911, two Pentecostal churches met here and signed the agreement that joined them. The hall was moved to West Street in 1974.",
 'A small white wooden octagon with a pointed roof and brick porch piers.',
 'Built from trees a tornado knocked down.',
 'On West Street in Falcon. Look from the street; no opening times were found.',
 [W('Falcon Tabernacle'),NR('83003814')],
 brick='some',bcol='red',arch='Julius A. Culbreth',archw='Wikipedia: designed by him'),
N('freeman-round-house-wilson','Oliver Nestus Freeman Round House','Wilson','nc','house','standing',35.71696,-77.89934,'exact','open','drive','',
 '1946–; moved in the 1990s',
 "Soldiers coming home to Wilson after the Second World War could not find houses, so the Black stonemason Oliver Nestus Freeman built this round one in 1946 to help. He used stone, and with it bottles, saplings and string. It was moved to Nash Street in the 1990s and is now a museum of the city's African American history.",
 'A small round stone house at a street corner.',
 'Bottles, saplings and string went into it.',
 '1202 East Nash Street, at Hines Street. A museum: check the opening times before you go. A travel page gives Tuesday to Saturday, 10 am to 3 pm.',
 [['Barton College: Oliver Nestus Freeman Round House','https://barton.libguides.com/crossingthetracks/olivernestusfreemanroundhouse'],['NC Architects and Builders: Round House','https://ncarchitects.lib.ncsu.edu/buildings/B001314'],['Visit North Carolina: Round House Museum','https://www.visitnc.com/listing/oliver-nestus-freeman-round-house-museum']],
 brick='?',hours='?',builder='Oliver Nestus Freeman',archw='Barton College names him as the builder'),
]
PIN_NOTES={
 'inkwell-octagon-house-engelhard':'Moved from the published coordinate to the eight-sided roof about 122 m east, south of the highway.',
 'falcon-tabernacle-falcon':'Moved from the published coordinate to the only eight-sided roof in the village, about 55 m northeast.',
 'freeman-round-house-wilson':'The round red roof shows on the aerial in the triangle between the two streets.',
}
