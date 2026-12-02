# December 2, 2026: Jackson County, Mississippi (Gulf Coast), batch ms_jcxk, claimed with tools/choose.py --thinnest.
# Sources opened: National Park Service records and Register forms, Wikipedia as raw text, the Mississippi Gulf Coast
# National Heritage Area page for Round Island Lighthouse.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'ms_jcxk','label':'Mississippi: Ocean Springs, Pascagoula, Moss Point and Gautier','added':'2026-12-02 06:38'}

PLACES=[
N('round-island-lighthouse-pascagoula','Round Island Lighthouse (rebuilt in Pascagoula)','Pascagoula','ms','light','standing',30.37067,-88.5559,'exact','open','drive','','1859',
'A lighthouse stood on Round Island in the Mississippi Sound, 4 miles south of Pascagoula, from 1859 (Wikipedia, citing the National Register nomination; the Gulf Coast heritage page says 1869) until Hurricane Georges knocked it down in September 1998. '
'A rebuilding on the island was destroyed by Hurricane Katrina in 2005. In 2010 the base and what could be saved were moved to the mainland, just south of U.S. 90 in Pascagoula, and rebuilt with the original lantern gallery. Restoration was finished in 2015. '
'A small maritime museum beside it opened in June 2025. The lighthouse has been on the National Register since 1986.',
look='A restored tower built from salvaged parts of the island lighthouse, with a small museum next door holding photographs, fossils and maritime objects (Wikipedia). Whether the public may climb the tower was not checked.',
accn='Owned by the City of Pascagoula, at 815 Cypress Avenue. The Gulf Coast heritage page says it is open to the public but gives no days or times; a news report quoted in a web search gave Friday and Saturday 10 a.m. to 5 p.m. and a small admission fee, and visitors reported the posted hours did not always match, so hours are not confirmed. Parking is on the street and in lots nearby.',
links=[W('Round Island Light, Mississippi'),L('Mississippi Gulf Coast National Heritage Area','https://msgulfcoastheritage.ms.gov/historic/sites/round-island-lighthouse/')],
conf='mixed',brick='?',hours='?'),

N('ocean-springs-ln-depot','Louisville and Nashville Depot, Ocean Springs','Ocean Springs','ms','rail','standing',30.41532,-88.82698,'exact','open','drive','','1907',
'A one-story wooden depot built in 1907 on a cruciform plan, with a slate hipped roof, wave-like finials, three dormers and wide bracketed eaves. The 1979 National Register form calls it the only remaining building of a railroad complex that once had a roundhouse, pumphouse, park and bandstand. '
'The register form says the main ticket window with its original grille and shelf was still in place, and that a second window, for what was the Colored Waiting Room, had been altered. '
'Passenger trains stopped here until 1965; Amtrak made a one-off stop for the Peter Anderson Festival in November 2026.',
look='Clapboard and beaded-board walls, paired windows between fluted pilasters, brackets under the eaves and the slate roof. The form reported the interior largely intact with beaded-board walls and wainscot; its present condition was not checked. A web search describes it as holding the chamber of commerce and a visitor center.',
accn='City and chamber use as far as a web search shows (1000 Washington Avenue); no hours could be read from the operator\'s own page, so hours are not confirmed. Parking along Robinson Street and in nearby lots.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/79001316'),W('Ocean Springs station')],
conf='mixed',brick='no',bcol='none',hours='?'),

N('pascagoula-ln-depot','Louisville and Nashville Depot (Scranton Depot), Pascagoula','Pascagoula','ms','rail','standing',30.36764,-88.55954,'exact','open','drive','','1904',
'Built by the Louisville and Nashville Railroad in 1904 and enlarged at the waiting-room end in 1918, when the end gable and dormers were moved rather than replaced. It is a one-story frame building about 144 feet long on a brick foundation, with a slate roof, louvered dormers and bracketed eaves. '
'The National Register form of 1974 calls it important to the growth of Pascagoula as a coastal resort and port. Regular passenger service ended in 1971; Amtrak stopped here at times from 1984 and again from August 2025. It is also a Mississippi Landmark.',
look='Beaded vertical boards above and below a band of clapboard, a slate roof with wave-like finials, and a ridge crowned by two brick chimneys. Wikipedia says the building now holds an art gallery of the Singing River Art Association.',
accn='A railroad-side depot at 505 Railroad Avenue; the Great American Stations page lists the Pascagoula Redevelopment Authority as owner. Gallery days and times were not found on an operator\'s page, so hours are not confirmed. Parking lot on Railroad Avenue about 100 m north.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/74001063'),W('Pascagoula station')],
conf='mixed',brick='?',hours='?'),

N('farmers-merchants-bank-ocean-springs','Old Farmers and Merchants State Bank','Ocean Springs','ms','civic','standing',30.41494,-88.82769,'exact','view','drive','','1913',
'A Neoclassical bank built in 1913, the second bank in Ocean Springs. The Register form says it brought classical formality and monumental scale to a business district of small brick and frame buildings, and is the only large early 20th-century commercial building there to keep most of its original appearance. '
'The bank itself did not survive the Depression of the 1930s. It is listed as the Old Farmers and Merchants State Bank (1987).',
look='A columned corner building at 998 Washington Avenue, the most prominent building on the downtown street. Its present use and interior were not checked.',
accn='Look from the public sidewalk; owner and use not checked. Street parking downtown.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/87000590')],
conf='mixed',brick='no',hours='?'),

N('old-ocean-springs-high-school','Old Ocean Springs High School (Mary C. O\'Keefe Cultural Center)','Ocean Springs','ms','civic','standing',30.41320,-88.82061,'exact','view','drive','','1927',
'A two-story masonry school of 1927 designed by William T. Nolan, with an auditorium wing at the back. The Register form calls its style eclectic: English Renaissance details, including a Jacobean curved parapet over the centre of the front, with abstract patterned brickwork typical of the 1920s. '
'It describes it as an intact example of the larger urban-type schools built in Mississippi in the 1920s and Ocean Springs\' most prominent public building. It is listed as the Mary C. O\'Keefe Cultural Center.',
look='Brickwork patterns and stone trim, a symmetrical front with projecting end bays and the curved parapet. Present use and interior not checked.',
accn='Public building on Government Street; owner and opening times not checked. Look from the street.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/87000589')],
conf='mixed',brick='?',arch='William T. Nolan',archw='National Park Service record lists the architect as Nolan, William T.',hours='?'),

N('shearwater-pottery-ocean-springs','Shearwater Pottery and the Anderson compound','Ocean Springs','ms','landmark','standing',30.40423,-88.82056,'site','open','drive','','1927–1930',
'The Shearwater Historic District (1987) is the family compound where Peter Anderson began Shearwater Pottery in 1927 and where his brother, the artist Walter Anderson (1903–1965), made figurines and decorated pottery. '
'The district has ten buildings on wooded ground between Shearwater Drive, the Inner Harbor and Biloxi Bay: board-and-batten pottery buildings on brick piers, a gallery, houses, and an adobe house of 1937 built of tamped mud in 18-inch walls. Three buildings date from an earlier estate. '
'Hurricane Katrina damaged the pottery in 2005; it was rebuilt and the family still makes pottery.',
look='Informal one-story wooden workshop buildings among pines, and the showroom. The Register form describes the adobe house as structurally sound when written (1987); its present condition and what is open were not checked.',
accn='A working pottery with a showroom at 102 Shearwater Drive, a private business and family property: visit the showroom, not the houses. A web search of listings gave Monday to Saturday 9 a.m. to 5:30 p.m. and Sunday 1 to 5:30 p.m., but they were not read on the pottery\'s own page, so hours are not confirmed. Parking at the pottery was not checked.',
links=[W('Shearwater Pottery'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/87000585')],
conf='mixed',brick='no',hours='?',builder='Peter Anderson',archw='The Register form says Shearwater Pottery was built by Peter Anderson in 1927.'),

N('fort-maurepas-ocean-springs','Fort Maurepas (Old Biloxi) site','Ocean Springs','ms','fort','gone',30.40556,-88.82917,'area','view','drive','','1699–1702',
'A French wooden fort finished May 1, 1699 under Pierre Le Moyne d\'Iberville on the shore at what is now Ocean Springs; it served as the first capital of French Louisiana until the capital moved to Mobile in 1710. '
'Wikipedia says the original site is on private property, and that a replica built on the front beach about a mile away was badly damaged by Hurricane Katrina in 2005; a park with a viewing platform has since been built at the site of the fort, and the article does not make clear which place it means.',
look='Nothing of the 1699 fort is known to show. The city park on the beach has a viewing platform overlooking the water and the Biloxi Bay Bridge.',
accn='The pin is the federal names file\'s point for the fort, which falls at the city beach park; the 1699 site itself is said to be on private land, so look from public ground. Wikipedia lists parking and restrooms at the park; the city\'s page was not read.',
links=[W('Fort Maurepas')],
conf='mixed',brick='no',hours='?'),

N('griffin-house-moss-point','Griffin House','Moss Point','ms','landmark','standing',30.42155,-88.55839,'site','view','drive','','c. 1860s',
'A one-story late Greek Revival frame house with Italianate touches, built about the time of the Civil War for Dr. Erasmus T. Griffin, son of William Griffin, who built Moss Point\'s first successful lumber mill. '
'Overlooking the meeting of the Pascagoula and Escatawpa rivers, it served as the Dantzler Lumber Company office from the early 1900s to the 1940s, was then rented as a home, and stayed in the Griffin family. It has been on the National Register since 1983.',
look='A hipped-roof house on brick piers with brick chimneys, a pediment with three-part openings, and a recessed side wing and rear kitchen wing. Present condition not checked.',
accn='Private property off Griffin Street when the 1983 form was written; the owner now is not known. Look from the public street only.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/83000955')],
conf='mixed',brick='no',hours='?'),

N('oldfields-lewis-house-gautier','Col. Alfred E. Lewis House (Oldfields)','Gautier','ms','landmark','standing',30.36108,-88.64088,'exact','view','drive','','c. 1845',
'A one-and-a-half-story Greek Revival cottage built about 1845 on the Gulf shore, with a gallery along the front and back and shuttered six-over-six windows. It was the house of Colonel Alfred E. Lewis, planter, merchant and politician, who signed Mississippi\'s secession ordinance in 1861 and raised the Live Oak Rifles; the plantation once covered up to 20,000 acres, with docks, a racetrack and a cemetery. '
'The artist Walter Anderson and his wife lived here in the 1930s and 40s. It has been on the National Register since 1980.',
look='A nine-bay frame house on brick piers with a central hall and original Greek Revival doors. Present condition not checked.',
accn='Private home at 1901 Waters Edge Drive; look from the public road if at all.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/80002251')],
conf='mixed',brick='no',hours='?'),
]
PIN_NOTES={
'round-island-lighthouse-pascagoula':'OpenStreetMap point for the lighthouse on Cypress Avenue.',
'ocean-springs-ln-depot':'ArcGIS address point for 1000 Washington Avenue.',
'pascagoula-ln-depot':'Wikipedia coordinate for the station, a few metres from the Register point.',
'farmers-merchants-bank-ocean-springs':'ArcGIS address lookup for 998 Washington Avenue.',
'old-ocean-springs-high-school':'ArcGIS point for the Mary C. O\'Keefe Cultural Arts Center, which matches the Register point.',
'shearwater-pottery-ocean-springs':'ArcGIS address point for 102 Shearwater Drive; the pin marks the compound.',
'fort-maurepas-ocean-springs':'Position of Fort Maurepas in the federal names file; it falls at the beach park, and the pin marks the area only.',
'griffin-house-moss-point':'Register point; checked on the aerial.',
'oldfields-lewis-house-gautier':'ArcGIS address point for 1901 Waters Edge Drive.',
}
