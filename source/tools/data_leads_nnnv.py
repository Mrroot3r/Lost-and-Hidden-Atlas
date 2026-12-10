# December 10, 2026: places taken from the leads queue, each checked in sources opened for this batch: the National
# Register record and form (Our Lady of Limerick, Old Trails Bridge, Fort Harmony, the Spears house and distillery),
# the Park Service's own pages (Old Trails Bridge, Jefferson Memorial), Wikipedia, the Virginia Department of
# Historic Resources and Richmond BizSense (Columbia), Historic Buildings of Connecticut and Buildings of New England
# (Bingham Hall), HMdb and the Kentucky Historical Society's ExploreKYHistory (Spears), Le Soleil (Moulin du Petit-Pré),
# the Diocese of Boise's list of churches. Names heard in videos were only tips: nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n,label='National Register record'): return [label,'https://npgallery.nps.gov/AssetDetail/NRIS/%s' % n]

BATCH={'key':'leads_nnnv','label':'Leads: a white brick church, a Route 66 arch, Richmond College\'s first building, a Yale tower, the Jefferson Memorial, a distiller\'s stone farm, a mill of the 1690s and an adobe fort site','added':'2026-12-10 00:53'}

PLACES=[
N('our-lady-of-limerick-glenns-ferry','Our Lady of Limerick Catholic Church','Glenns Ferry','id','worship','standing',42.95009,-115.29933,'site','view','walk','','1915',
  'A small Catholic church of 1915 at 113 West Arthur, designed by the Boise firm of Tourtellotte & Hummel. The Register form calls it one of the few small medieval-looking churches in their group of Idaho work to be built in brick rather than wood, and one of the few to mix round and pointed arches. As built it is a simplified version of the surviving plans, which drew a wider porch under bungalow gables. It was listed on the National Register in 1982 and is still a church of the Diocese of Boise.',
  look='A rectangular white brick church, 28 by 60 feet, with a gable roof and a tower in the middle of the front holding the entrance, the belfry and a tent-roofed steeple with a cross. The entrance is round-arched under three rows of projecting header bricks with a small Latin cross at the top; the five nave windows each side are pointed and hold stained glass, now behind clear protective panels, and two small stained glass windows sit in the tower. The form of 1982 found it essentially unaltered apart from the doors and the iron rails. Interior not checked.',
  hook='Tourtellotte & Hummel in white brick, in a railroad town.',
  accn='Owned by the Roman Catholic Diocese of Boise, which lists it among its churches with Our Lady of Good Counsel in Mountain Home. Seen from West Arthur Avenue; service times were not found on a page of the parish or the diocese. Street parking.',
  links=[W('Our Lady of Limerick Catholic Church (Glenns Ferry, Idaho)'),NR('82000343'),
         L('National Register form (Tourtellotte and Hummel group, site 89)','https://npgallery.nps.gov/GetAsset/1fd2db7f-eeda-4f71-9ea8-5187f85034ef')],
  brick='no',hours='?',arch='Tourtellotte & Hummel',archw='National Register record: architects Tourtellotte & Hummel; the form cites tracings signed Tourtellotte and Hummel',
  conf=None,th=None,thn=None),

N('old-trails-bridge-topock','Old Trails Bridge','Topock','az','landmark','standing',34.71563,-114.48447,'exact','view','drive','','1915–1916',
  'A steel arch bridge over the Colorado River between Topock, Arizona and the Needles side in California, built for the National Old Trails Road and later carrying Route 66. One 600-foot arch carries the 800-foot bridge; the Park Service says the halves were assembled on their sides on the ground and swung up into place on a hinge, and that it was then the longest arch bridge in America. It carried cars until 1948, when its deck was taken off and it was given a natural gas pipeline, which it still carries; Wikipedia gives 1947 for the end of road traffic, when the Red Rock railroad bridge was turned over to the highway. It was listed on the National Register in 1988, and it appears in the films The Grapes of Wrath and Easy Rider.',
  look='The thin steel arch itself, a few hundred feet south of the Interstate 40 bridge, with pipes in place of the road deck. The Register record gives 1915–1916 for the building; the Park Service page says builders put it up in 1914.',
  hook='The arch the Joads crossed into California.',
  accn='A pipeline bridge, not open to walk on. The Park Service gives two places to view it from the California side: take the Park Moabi exit of Interstate 40, follow Park Moabi Road north to the National Trails Highway and turn right; the first view is from an old brick bridge nearly a mile on, where you can park at the roadside, and the best is nearly two miles on, past the Interstate, at a pullout beside an old concrete billboard.',
  links=[W('Old Trails Bridge'),NR('88001676'),L('National Park Service: Old Trails Bridge','https://www.nps.gov/places/old-trails-bridge.htm')],
  brick='no',bcol='none',hours='',arch='S. A. Sourwine',archw='National Register record: "Sourwine, S.A. Et al." (Wikipedia gives him as builder)',
  conf='mixed',th=None,thn=None),

N('columbia-richmond-college','Columbia, the first building of Richmond College','Richmond','va','inst','standing',37.55327,-77.45643,'exact','view','walk','','1817–1818',
  'A Federal villa built in 1817–18 for Philip Haxall, who ran the Columbia Flour Mills, at what is now Grace and Lombardy Streets. The Baptist education society bought it in 1834, and it became the main academic building of Richmond College, later the University of Richmond, whose campus grew round it for about eighty years until the college moved away in 1914. It was a Confederate hospital and then Union barracks in the Civil War, housed the university\'s law school from 1917 to 1954, and was headquarters of the American Historical Foundation from 1984. Since 2016 it has been an apartment house, the Columbia Apartments.',
  look='A two-storey, three-bay brick house on a high basement, with a fanlit entrance under a one-storey Doric porch, added in 1924 when the entrance was moved to the Grace Street side and the building enlarged for the law school. The state register says the inside, though altered, keeps marble mantels, plasterwork and carved woodwork of the Federal period; it is private apartments. At Lombardy and Grace Streets stand the memorial gateways the trustees put up to mark the college\'s site, 1834 to 1914.',
  hook='The house that became a college and then flats.',
  accn='Private: an apartment building at 1142 West Grace Street. Seen from Grace and Lombardy Streets; the gateways are on the street. Street parking, rules not checked.',
  links=[W('Columbia (Richmond, Virginia)'),L('Virginia Department of Historic Resources: Columbia','https://www.dhr.virginia.gov/?p=15191'),
         L('HMdb: Site of Richmond College','https://www.hmdb.org/m.asp?m=39947'),
         L('Richmond BizSense: Fan adds 25 renovated apartments (2016)','https://richmondbizsense.com/2016/06/22/fan-adds-25-renovated-apartments/')],
  brick='?',hours='',conf=None,th=None,thn=None),

N('bingham-hall-yale','Bingham Hall, Yale','New Haven','ctsw','inst','standing',41.30772,-72.92868,'exact','view','walk','','1928',
  'A freshman dormitory of 1928 that closes the southeast corner of Yale\'s Old Campus, at College and Chapel Streets, on the ground where Yale\'s first building in New Haven, the wooden College House, stood from 1718. It replaced Osborn Hall of 1888. Walter B. Chambers designed it, and the children of Charles W. Bingham, a Cleveland businessman of the class of 1868, paid for most of it.',
  look='A five-storey Collegiate Gothic block of Longmeadow brownstone and cast stone, turned inward to the Old Campus, with a nine-storey tower at the corner. A student residence; interior not checked.',
  hook='A Gothic tower on the spot of Yale\'s first house.',
  accn='Owned by Yale University and lived in by students. Seen from College and Chapel Streets and the New Haven Green; whether and when the public may walk into the Old Campus was not checked. Street parking and city garages nearby, rules not checked.',
  links=[L('Historic Buildings of Connecticut: Bingham Hall','https://historicbuildingsct.com/?p=17316'),
         L('Buildings of New England: Bingham Hall','https://buildingsofnewengland.com/2024/01/03/yale-university-bingham-hall-1928/'),W('Old Campus')],
  brick='no',hours='',arch='Walter B. Chambers',archw='Historic Buildings of Connecticut and Buildings of New England: designed by Walter B. Chambers',
  conf=None,th=None,thn=None),

N('jefferson-memorial-dc','Thomas Jefferson Memorial','Washington','dc','landmark','standing',38.88142,-77.03655,'exact','public','walk','','1938–1943',
  'The domed memorial to Thomas Jefferson on the Tidal Basin, designed by John Russell Pope after the Roman Pantheon and Jefferson\'s own rotunda at the University of Virginia, and finished by his partners after he died in 1937. Work began on December 15, 1938, amid protests over the site and the cherry trees; Franklin Roosevelt laid the cornerstone on November 15, 1939, and dedicated the memorial on April 13, 1943, Jefferson\'s 200th birthday. The bronze statue by Rudulph Evans replaced a plaster cast in 1947. John McShain of Philadelphia was the contractor.',
  look='A round, open-sided colonnade under a shallow dome, in white Imperial Danby marble from Vermont on granite and marble terraces, with a pedimented portico facing the Tidal Basin. Inside, of Georgia white marble, the standing bronze Jefferson with passages from his writings on the walls.',
  hook='Pope\'s Pantheon on the Tidal Basin.',
  accn='National Park Service, part of National Mall and Memorial Parks; open to the public at all hours, no fee. Parking on West Basin Drive and Ohio Drive SW and at the Tidal Basin lot on Maine Avenue SW; accessible parking on Home Front Drive SW (the Park Service\'s directions page).',
  links=[W('Jefferson Memorial'),L('National Park Service: hours','https://www.nps.gov/thje/planyourvisit/hours.htm'),
         L('National Park Service: directions','https://www.nps.gov/thje/planyourvisit/directions.htm')],
  brick='no',bcol='none',hours='Open 24 hours; rangers on duty 9:30 a.m. to 10 p.m. daily',
  arch='John Russell Pope',builder='John McShain',archw='Wikipedia: designed by John Russell Pope; erected by Philadelphia contractor John McShain',
  conf=None,th=[38.88151,-77.03279],thn='Parking on Ohio Drive SW'),

N('jacob-spears-house-distillery','Jacob Spears House and Distillery','Paris','ky','industry','standing',38.26778,-84.30833,'site','view','drive','','1790s–1810',
  'The stone farm of Jacob Spears (1754 to about 1825), a Pennsylvanian who farmed, bred horses, sold bluegrass seed and was one of the first distillers of bourbon whiskey in Bourbon County; his sons took the whiskey by flatboat to New Orleans. The state marker calls the house the Stone Castle and says Thomas Metcalfe built it for him in 1790; the National Register record gives 1810, with Thomas Metcalf as architect. The house and the distillery buildings were listed on the National Register in 1983.',
  look='The stone house on one side of Clay-Kiser Road (Kentucky 1876) and the stone storehouse for his whiskey on the other; the marker of 2009 says a springhouse and the storehouse still stand on the farm and calls it the most complete distiller\'s complex left. The state survey forms of the Register mark both visible from the road and privately owned. Interiors not checked.',
  hook='The whiskey storehouse of one of bourbon\'s first distillers.',
  accn='Private farm: look from Clay-Kiser Road only. The state marker, Bourbon Whiskey / Jacob Spears, stands at U.S. 27 and Kentucky 1876, about a mile north. No parking lot; road shoulder.',
  links=[NR('83002572','National Register record: house'),NR('83002573','National Register record: distillery'),
         L('HMdb: Bourbon Whiskey / Jacob Spears','https://www.hmdb.org/m.asp?m=35597'),
         L('ExploreKYHistory: Bourbon Whiskey / Jacob Spears','https://explorekyhistory.ky.gov/items/show/427')],
  brick='no',hours='',arch='Thomas Metcalfe',archw='Kentucky historical marker 2295: built 1790 by Thomas Metcalfe for Jacob Spears; the National Register record spells him Metcalf',
  conf='mixed',th=None,thn=None),

N('moulin-du-petit-pre-chateau-richer','Moulin du Petit-Pré','Château-Richer','qc','industry','standing',46.93478,-71.06268,'exact','view','drive','','1691–1695',
  'A water-powered flour mill built from 1691 to 1695 for the Seminary of Quebec under Bishop François de Laval, by Charles Pouliot, on the Petit-Pré river near the St. Lawrence; Wikipedia calls it the oldest commercial flour mill in North America. It was damaged by fire in 1702, burned by Wolfe\'s troops along the Côte de Beaupré in 1759 and rebuilt over the next five years, and was later restored to its look of 1763. It was a small museum from 2003 until the society running it closed it for lack of money in 2013. Sold in 2016, it stood empty; in October 2026 Le Soleil reported that the owners of the Smith cafés were buying it and meant to open it again, perhaps grinding flour once more.',
  look='The old mill building at 7007 avenue Royale, by the river and the bridge. Interior not checked; closed to the public when this was written.',
  hook='A mill of the 1690s waiting for its next life.',
  accn='Private, at 7007 avenue Royale; closed and empty in October 2026, with a reopening announced but not dated. Seen from avenue Royale. No parking lot checked.',
  links=[W('Moulin du Petit-Pré'),L('Le Soleil: Smith Café se porte acquéreur du moulin du Petit-Pré (October 13, 2026)','https://www.lesoleil.com/affaires/affaires-locales/2026/10/13/smith-cafe-se-porte-acquereur-du-moulin-du-petit-pre-U23ZI3NA5FHPROS52FYXEDEKAU/')],
  brick='?',hours='',conf=None,th=None,thn=None),

N('fort-harmony-site','Fort Harmony site','New Harmony','ut','fort','traces',37.48026,-113.24273,'site','view','drive','forts','1854–1862',
  'An adobe fort of the Mormon settlers led by John D. Lee, begun when Brigham Young dug the first sod on May 20, 1854 (the Register form; the marker of 1936 says it was established on May 9), and headquarters of the Southern Indian Mission. It was 300 feet square, with houses built against the walls, two storeys on the west side. In heavy storms early in 1862 the adobe walls dissolved, and the settlers left in February 1862 to found New Harmony and Kanarraville. The site was then homesteaded by Andrew G. Schmutz and was still in his family when it was listed on the National Register in 1979.',
  look='A marker of 1936 by the Utah Pioneer Trails and Landmarks Association, and monuments of rock and cement put up the same year at the gates and corners of the fort. The Register form of 1979 found only traces of the foundation: rises and hollows, and in places interior foundations of local red sandstone.',
  hook='An adobe fort the rain took away.',
  accn='Privately owned when listed in 1979; who owns it now was not checked. OpenStreetMap maps the monument as a small park, with a parking lot beside it on South 2900 East, about 0.2 miles south of Utah Route 144 (the HMdb marker page gives the same road).',
  links=[W('Fort Harmony Site'),NR('79003493'),L('National Register nomination form','https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003493.pdf'),
         L('HMdb: Fort Harmony','https://www.hmdb.org/m.asp?m=59470')],
  brick='no',hours='',conf=None,th=[37.48108,-113.2428],thn='Parking on South 2900 East'),
]

PIN_NOTES={
 'our-lady-of-limerick-glenns-ferry':'Address point for 113 W. Arthur Avenue from the ArcGIS geocoder; on the aerial it falls on a small building at the street corner, and the church could not be told apart from the houses round it, so the pin marks the lot.',
 'old-trails-bridge-topock':'OpenStreetMap bridge point on the arch over the Colorado River.',
 'columbia-richmond-college':'Address point for 1142 W. Grace Street from the ArcGIS geocoder.',
 'bingham-hall-yale':'OpenStreetMap building point for Bingham Hall at College and Chapel Streets.',
 'jefferson-memorial-dc':'OpenStreetMap point for the memorial.',
 'jacob-spears-house-distillery':'National Register list coordinate for the house; on the aerial it falls on a house beside a farm road, on land the federal map marks as the Stone Castle easement. The distillery point is 100 m east.',
 'moulin-du-petit-pre-chateau-richer':'Address point for 7007 avenue Royale from the ArcGIS geocoder.',
 'fort-harmony-site':'OpenStreetMap point for the Fort Harmony Monument; HMdb puts the marker at the same spot. On the aerial it falls inside a fenced square about the size of the fort, beside a parking lot on South 2900 East.',
}
