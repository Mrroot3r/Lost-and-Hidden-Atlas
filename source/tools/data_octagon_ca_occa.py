from data_b import N
from data_ma import W
BATCH={'key':'octagon_ca_occa','label':'Octagon houses and many-sided old buildings, California','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('mcelroy-octagon-house-san-francisco','McElroy Octagon House','San Francisco','ca','house','standing',37.79781,-122.42744,'exact','open','drive','',
 '1861–; moved in the early 1950s',
 "William McElroy, a miller, built this house in 1861 with walls of lime, cement and gravel under wooden siding. The earthquake of 1906 damaged it, and by 1951 it stood empty. The Colonial Dames bought it, moved it across the street and had the architect Warren Perry restore it. It has been their museum since 1953.",
 'A pale two-story octagon with a cupola, in a garden at the corner of Gough and Union streets.',
 'It crossed the street.',
 '2645 Gough Street. A museum of the Colonial Dames. A neighborhood page gives noon to 3 pm on the second Sunday and the second and fourth Thursdays, closed in January and on holidays. Check before you go.',
 [W('McElroy Octagon House'),['Union Street: Octagon House','https://unionstreetsf.com/?p=671'],NR('72000250')],
 brick='no',hours='?',builder='William C. McElroy',archw='Wikipedia: built by him'),
N('feusier-octagon-house-san-francisco','Feusier Octagon House','San Francisco','ca','house','standing',37.79836,-122.41671,'exact','view','drive','',
 'about 1857–',
 "In 1906 the buildings behind this house were blown up to stop the fire, and the house was saved. George Kenny had built it about 1857 of cement or burnt lime mixed with gravel and clay, with no wooden skin over it. Louis Feusier bought it in 1870. Later his family put on a third floor with a scaly shingle roof and the cupola.",
 'A tall white octagon with a mansard roof of fish-scale shingles, a cupola and a columned porch.',
 'Saved by dynamite.',
 '1067 Green Street, Russian Hill. Private home. Look from the sidewalk.',
 [W('Feusier Octagon House'),NR('74000554')],
 brick='no',builder='George Kenny',archw='Wikipedia: built by him'),
N('longfellow-hastings-octagon-house-los-angeles','Longfellow-Hastings Octagon House','Los Angeles','ca','house','standing',34.08816,-118.20856,'exact','open','walk','',
 '1893–; moved 1917 and 1980s',
 "Gilbert Longfellow, a cousin of the poet, had already built one octagon in Maine when he built this one in Pasadena in 1893. The house has moved twice: across Pasadena in 1917, and to this museum of rescued houses in the 1980s. It is 38 feet across and each wall is 16 feet long.",
 'An eight-sided wooden house with tooth-like blocks under the eaves, among the other moved houses of the museum.',
 'The builder was a cousin of the poet.',
 'Heritage Square Museum, 3800 Homer Street, with free parking. Tours start at 12, 1, 2 and 3. It is closed December 1 to 26.',
 [['Heritage Square Museum: visit','https://heritagesquare.org/visit'],W('Longfellow–Hastings House'),NR('82002197')],
 brick='?',hours='Sat and Sun 11 am–5 pm',builder='Gilbert Longfellow',archw='the National Register form: built by him'),
N('brittan-party-house-san-carlos','Nathaniel Brittan Party House','San Carlos','ca','house','standing',37.50046,-122.27218,'exact','view','drive','',
 '1872–',
 "Nat Brittan had his parties in a house of his own, half a block from the manor. It is a redwood octagon of 1872 on a steep hillside. He and his friends from San Francisco's Bohemian Club played and dined in the big room at the top, with a fireplace you can walk into. Stairs go on up to a lookout in the cupola. In the 1930s a dairy stabled its cows underneath.",
 'A tall wooden octagon with steep gables all round and a pointed cupola, half hidden by trees.',
 'Cows lived in the basement.',
 '125 Dale Avenue. Private home. Look from the street; trees hide much of it.',
 [['National Register form (PDF)','https://npgallery.nps.gov/GetAsset/a67dce7a-5828-4644-abc7-51d60701b820'],W('Nathanial Brittan Party House')],
 brick='some'),
]
PIN_NOTES={
 'mcelroy-octagon-house-san-francisco':'The eight-sided roof shows in its garden at the corner, 10 m from the published coordinate.',
 'feusier-octagon-house-san-francisco':'Moved from the published coordinate, in the street, to the eight-sided roof with a cupola on the south side.',
 'longfellow-hastings-octagon-house-los-angeles':'The eight-sided roof shows plainly among the houses of the museum.',
 'brittan-party-house-san-carlos':'The ring of gables round a cupola shows among the trees at the published coordinate.',
}
