# December 10, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Six places added: the Sheridan Flouring Mills (Mill Inn) in Wyoming, the Carroll House Hotel at Fullerton, North Dakota,
# Holy Name of Jesus Church in New Orleans, the Kelley-Reppert Motor Company Building and the Progress Club in Kansas City,
# and the Quadrangle dormitories with the Provosts Tower at the University of Pennsylvania.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_zxtb','label':'Leads settled: a Sheridan flour mill, a Dakota hotel, a New Orleans church, two Kansas City buildings and the Penn Quad','added':'2026-12-10 02:00'}
PLACES=[
N('sheridan-flouring-mills-mill-inn','Sheridan Flouring Mills (Mill Inn)','Sheridan','wy','industry','standing',44.77415,-106.94167,'site','open','drive','','1920–1921; mill closed 1972; motel since 1978',
  "Sheridan's first flour mill stood near downtown from the early 1890s until a fire destroyed it in 1919. J. W. Denio then built a much larger mill on Coffeen Avenue in 1920 and 1921, designed by Ballinger and McAllister of Bloomington, Illinois: a long reinforced concrete mill building of two and six stories, and beside it a concrete grain elevator 144 feet high with seven pairs of tanks. The company owned 13 grain elevators from Hardin, Montana to Gillette, and the mill could make 1,000 barrels of flour a day. It closed in 1972, a local company bought it in 1974, and it was turned into a motel in 1977 and 1978 (Wikipedia gives those years; the state's Register page says 1978).",
  "The elevator still towers over the south side of town and still carries its painted sign: a cowboy on a bucking horse, with Best Out West Enriched Flour and Tomahawk Feeds for Livestock and Poultry. The mill building, with a two-story brick piece at its north end, is the Mill Inn motel. Interior not checked beyond the motel's own words that it has been fully renovated.",
  'A flour mill and its 144-foot elevator, turned into a motel.',
  "The Mill Inn, a working motel at 2161 Coffeen Avenue, privately owned; the elevator is seen from the street and the motel lot. The motel's page gives no hours; ask at the front desk before walking round.",
  [W('Sheridan Flouring Mills, Inc.'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/97001533'),L('Wyoming State Historic Preservation Office: Sheridan Flouring Mills, Inc. (Mill Inn)','https://wyoshpo.wyo.gov/index.php/programs/national-register/wyoming-listings/view-full-list/783-sheridan-flouring-mills-inc-mill-inn'),L('The Mill Inn: history','https://sheridanmillinn.com/history/')],
  conf='mixed',hours='?',brick='?',arch='Ballinger and McAllister',archw='Wikipedia: built "for J.W. Denio by Ballinger and McAllister of Bloomington, Illinois".'),

N('carroll-house-hotel-fullerton','Carroll House Hotel','Fullerton','nd','hotel','standing',46.16248,-98.42760,'exact','open','drive','','1889',
  "A wood-frame hotel of two and a half stories with a mansard roof, built for Edwin F. Sweet, who founded Fullerton; ground was broken in December 1888 and it opened on June 1, 1889, named for Sweet's son Carroll. It served railroad travellers, peddlers and settlers with five rooms, a kitchen and a restaurant, held the post office for a time and church services before the town had a church, and has a ballroom on the third floor. As the town shrank the hotel fell into ruin; in 1981 a community group bought it for one dollar and restored it through the 1980s, and it reopened for the state's centennial in 1989.",
  "The shingled walls and mansard roof with five dormers, and the wraparound porch with its shingle-clad arches. Original shakes are said to survive on the north side; the old fire ladder from a third-floor window to the porch roof was thought to date from 1907. Inside, the lobby keeps its first use; the plaster was replaced in the restoration. Interior seen only by guests or by arrangement.",
  'A prairie hotel of 1889 saved for a dollar.',
  "19 North Monroe Street, on the corner of Minneapolis Avenue, run as a small hotel. North Dakota's tourism listing gives seven rooms, by appointment, open all year, telephone (701) 375-7571; the hotel's own page could not be opened when this was written. Seen from the street at any time.",
  [W('Carroll House Hotel'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/94000221'),L('National Register nomination (1994)','https://npgallery.nps.gov/GetAsset/79d8e788-1ff5-4135-8d08-19e22445d7d1')],
  hours='?',brick='no',bcol='none',arch='Butchart; Herman Keller',archw='Register nomination: E. F. Sweet "hired Mr. Butchart of Grand Rapids, Michigan, and Herman Keller, a local carpenter, to construct the Carroll House Hotel".'),

N('holy-name-of-jesus-church-new-orleans','Holy Name of Jesus Church','New Orleans','la','worship','standing',29.93446,-90.12212,'site','view','walk','','1892 (first church); 1913–1918',
  "The Jesuits bought land on St. Charles Avenue in 1886 for a parish and a college, and a wooden Gothic church built by six Jesuit brothers was blessed on May 29, 1892. In 1910 it was moved about thirty feet along the avenue to make room for new buildings, and pile driving for the present church began in late July 1913 (the parish history also gives 1914). The new church was dedicated by Archbishop John Bonzano on December 9, 1918, beside what became Loyola University, whose first classes met in a house behind the church.",
  "A Tudor Gothic bell tower, nave, flying buttresses and clerestory on St. Charles Avenue, across from Audubon Park. The parish history names a main altar of Carrara marble, stained glass windows given in the 1920s, upper windows of 1941 and a 1931 baptismal font, and a renovation finished in 1977. Interior not checked; the parish's own Mass times could not be read when this was written.",
  'The Jesuit church on the streetcar line beside Loyola.',
  "An active Catholic parish at 6367 St. Charles Avenue, reached by the St. Charles streetcar. Church directories list daily and weekend Masses; the parish's own schedule page could not be opened when this was written.",
  [L('Holy Name of Jesus parish: history','https://21200.sites.ecatholic.com/history'),W('Loyola University New Orleans')],
  conf='mixed',brick='yes',bcol='red'),

N('kelley-reppert-motor-company-building-kc','Kelley-Reppert Motor Company Building','Kansas City','kcmo','civic','standing',39.10555,-94.57769,'exact','view','walk','','1920',
  "Built in 1920 for the Kelley-Reppert Motor Company, a Ford dealer and authorized Ford distributor founded by Wallace Kelley and Eugene Reppert. Keene and Simpson drew the plans in 1919 and the E. L. Winn Construction Company put it up for about $90,000: a reinforced concrete frame clad in dark red brick and terracotta, with a showroom and mezzanine in front and service and parts floors behind, and columns strong enough for another storey. The dealership left by the 1940s; aviation firms followed, and the Holland Engraving Company owned it from 1950. It was listed on the National Register in 2004, when its new owners planned to rehabilitate it for offices.",
  "The front on Admiral Boulevard looks two stories high, but the ground falls away and the back shows four. Look for the big showroom windows, brick pilasters with terracotta capitals, terracotta belt courses and parapet, and the two terracotta panels over the corner bays that once read Ford. Interior not checked.",
  'A 1920 Ford showroom with the Ford name once cut in its terracotta.',
  "422 Admiral Boulevard, between Locust and Oak streets; privately owned. Seen from the public sidewalk.",
  [L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/04001223'),L('National Register nomination (Missouri copy)','https://mostateparks.com/sites/g/files/zuston361/files/media/pdf/2025/02/kelley-reppert-motor-co-building.pdf')],
  brick='yes',bcol='red',arch='Keene & Simpson',builder='E. L. Winn Construction Company',archw='Register nomination: the company "hired the Kansas City architecture firm of Keene & Simpson"; "The E. L. Winn Construction Company erected the building".'),

N('progress-club-kc','Progress Club','Kansas City','kcmo','civic','standing',39.09803,-94.59071,'exact','view','walk','','1893',
  "The Progress Club, founded in 1881, was Kansas City's first Jewish social club. It met in rented rooms on Main Street until 1893, when it moved into its own clubhouse on Washington Street in Quality Hill, designed in the Chateauesque style by the Kansas City architects Louis Curtiss and Frederick Gunn. Around 1915 the building also housed the YMCA. It was put on the Kansas City Register of Historic Places in 1984.",
  "The 1893 clubhouse on Washington Street, described in 2024 as well kept. What is left inside was not checked.",
  'The 1893 clubhouse of Kansas City\'s first Jewish social club.',
  "1051 Washington Street in Quality Hill; privately owned, use today not checked. Seen from the public sidewalk.",
  [L('KC Yesterday: The Progress Club','https://kcyesterday.substack.com/p/the-progress-club'),L('Kansas City Public Library: Progress Club Building (photograph)','https://kcpl.i8.dgicloud.com/node/70963')],
  brick='?',arch='Louis Curtiss; Frederick Gunn',archw='KC Yesterday and the Kansas City Public Library: designed by Kansas City architects Louis Curtiss and Frederick Gunn.'),

N('quadrangle-dormitories-penn-provosts-tower','Quadrangle Dormitories and Provosts Tower, University of Pennsylvania','Philadelphia','pae','inst','standing',39.95051,-75.19556,'exact','view','walk','','1894–1912; later houses to the 1920s',
  "The Quad was the University of Pennsylvania's first big dormitory: 39 joined houses between 36th and 38th streets and Spruce Street and Hamilton Walk, designed by Cope and Stewardson in a lavish Jacobean form of Collegiate Gothic and mostly built from 1894 to 1912. Provost Charles Custis Harrison drove it, on the model of Oxford and Cambridge, often paying for it himself. The Memorial Tower of 1901 at 37th and Spruce honours alumni who died in the Spanish-American War; the seven-storey Provosts Tower of 1912, at 36th Street just south of Spruce, was given by Harrison's family and friends when he retired in 1910 and is the gateway to the Lower Quad. It housed men only until 1971.",
  "The two gate towers with carved limestone ornament by the sculptor Edward Maene: on the Provosts Tower, plaques for the university's first twelve provosts and the arms of Pennsylvania at the parapet. The houses carry 163 carved limestone gargoyles, grotesques and other pieces, 69 of them spaced along the belt course of the Upper Quad. Interior not checked.",
  'Penn\'s Collegiate Gothic quad and its gate towers.',
  "Student residences of the University of Pennsylvania; the towers and outer walls are seen from Spruce Street and 36th and 38th streets. Whether visitors may walk into the courtyards was not checked.",
  [W('Quadrangle Dormitories (University of Pennsylvania)')],
  brick='yes',bcol='red',arch='Cope and Stewardson',archw='Wikipedia: "The architectural firm of Cope and Stewardson designed the houses".'),
]
PIN_NOTES={
 'sheridan-flouring-mills-mill-inn':'Address point for 2161 Coffeen Avenue; Wikipedia puts the mill about 60 m north-east. The aerial shows the pin on the long mill building, with the elevator just north of it.',
 'carroll-house-hotel-fullerton':'Address point for 19 North Monroe Street; the aerial shows it on the hotel, a block north of the grain bins on the railroad.',
 'holy-name-of-jesus-church-new-orleans':'Address point for 6367 St. Charles Avenue; the aerial shows it on the church, beside the Loyola buildings.',
 'kelley-reppert-motor-company-building-kc':'Address point for 422 Admiral Boulevard; the aerial shows it on the building filling the block front between Locust and Oak.',
 'progress-club-kc':'Address point for 1051 Washington Street; the aerial shows it on a building on that block.',
 'quadrangle-dormitories-penn-provosts-tower':'OpenStreetMap point for the Provosts Tower, on 36th Street Walk; the Quad runs west from here to 38th Street.',
}
