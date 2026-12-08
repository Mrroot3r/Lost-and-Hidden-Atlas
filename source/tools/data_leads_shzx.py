# December 8, 2026: seven places taken from the leads queue (a Utah stage station, a Warrensburg inn, a Lancaster
# church and the Leasure Hall veterinary building at Kansas State, all named in videos or Register-list leads; the
# Studna Garage in Kansas City's River Market; the oldest heiau of the Wailua complex on Kauai; and Main Street in
# Victoria, Prince Edward Island). Each was checked in sources opened for this batch: the Park Service's records and
# Register forms (Kimball Stage Stop as text from NPGallery, Studna Garage from Missouri's copy), Summit County's own
# history page, Wikipedia, the Glens Falls Business Journal and Saratoga Living on the Warrensburg inn, Lancaster
# Streetscape, Kansas State University's building page, the National Park Service's page on the Wailua heiau and the
# Hawaii State Parks page, and the Canadian Register of Historic Places. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]
NR='https://npgallery.nps.gov/AssetDetail/NRIS/'

BATCH={'key':'leads_shzx','label':'Leads: a Utah stage stop, Victoria PEI, a Kauai heiau and four more','added':'2026-12-08 13:56'}

PLACES=[
N('kimball-stage-stop','Kimball Stage Stop (Kimball Hotel)','Park City','ut','hotel','standing',40.72326,-111.51710,'site','view','drive','',
  '1862',
  'A two-storey sandstone hotel built in 1862 by William H. Kimball as a station on the Overland stage route at the head of Parley\'s Canyon, with two log barns. Passengers slept in its eleven rooms; the Holladay line and Wells Fargo used it, and the Kimballs ran a store, a post office for a time and a saloon inside its walls. The family kept it until about 1900. When Interstate 80 was planned in 1960, engineers were persuaded to take the highway round the back of the building to save it. It was listed on the National Register in 1971.',
  look='A T-shaped two-storey hotel of red and buff sandstone; one log barn stands across the road to the north and a second to the northwest, one with a newer gambrel roof (Register form, 1971). Summit County calls the building well preserved. The inside was altered for living in; it is private and was not checked.',
  hook='The stage stop the interstate was bent round.',
  accn='Private (the Register form gives private ownership). Look from the road: the address is 318 Bitner Road, between Kimball Junction and Silver Creek Junction on the north side of Interstate 80, and the county\'s page says it is by the interstate rest stop, 1.5 miles east of Kimball Junction. Do not go onto the ranch land round it.',
  links=[W('Kimball Stage Stop'),['Summit County: Kimball Hotel','https://summitcountyutah.gov/179/Kimball-Hotel'],
         ['National Register record and form: Kimball Stage Stop',NR+'71000855']],
  brick='no',bcol='none',arch='William H. Kimball',archw='National Register record (architect: Kimball, William H.); Summit County: built in 1862 by William H. Kimball',hours=''),

N('merrill-magee-house-warrensburg','Merrill-Magee House (The Bond 1786)','Warrensburg','adk','hotel','standing',43.49639,-73.77667,'site','view','walk','',
  'about 1835–1911',
  'A Greek Revival house built in three stages: a farmhouse of about 1835, a two-storey main block with a giant portico added about 1855, and in 1911 a farmhouse first built in 1815 attached to its west end. The grounds keep a woodshed, an ice house, a smokehouse, a carriage barn, a chicken coop and a swimming pool of 1927 to 1928. Grace Magee, the longest owner, kept it until her death; it became a country inn and restaurant in 1981, and in 2021 its new owners reopened it as The Bond 1786. It was listed on the National Register in 1985.',
  look='The two-storey block with its giant portico faces Hudson Street, with the outbuildings and gardens behind. Interior not checked.',
  hook='',
  accn='Privately owned, run as an inn and restaurant (The Bond 1786) since 2021 by the accounts of that year; whether it is open now and its hours were not checked, so look from Hudson Street unless you have a table or a room. Parking not checked.',
  links=[W('Merrill MaGee House'),['National Register record: MaGee, Merrill, House',NR+'85000728'],
         ['Warren County EDC: Investing in the Merrill Magee House','https://edcwc.org/?p=2848'],
         ['Glens Falls Business Journal: The Bond, 1786 is open (2021)','https://www.glensfalls.com/glensfallsbusinessjournal/2021/07/the-bond-1786-restaurant-is-open-5-days-a-week-in-historic-warrensburg-building/']],
  brick='?',hours=''),

N('st-johns-lutheran-church-lancaster-pa','St. John\'s Lutheran Church','Lancaster','pae','worship','standing',40.03931,-76.30966,'exact','view','walk','',
  '1895',
  'A Gothic Revival church of 1895 at 223 West Orange Street, designed by James H. Warner, which took the place of the congregation\'s church of 1853 on the same spot. The front is of rock-faced Avondale limestone from Chester County, the sides and back of pressed brick, with Indiana limestone trim throughout.',
  look='A stone gable front with two battlemented towers, a polygonal one on the east and a square bell tower on the west, with lancet openings and finials; paired lancet doors with art glass in a recessed arch and a large art-glass window in the gable; an 1853 datestone from the earlier church (Our Present Past, 1985, quoted by Lancaster Streetscape). Interior not checked.',
  hook='',
  accn='A church on a city street; look from the sidewalk. No page of the congregation giving service times was found, so whether and when it opens was not checked. Street parking not checked.',
  links=[['Lancaster Streetscape: St. John\'s Lutheran Church','https://lancasterstreetscape.com/st-johns-lutheran-church']],
  brick='?',arch='James H. Warner',archw='Lancaster Streetscape: "Architect: James H. Warner. Built in 1895."',hours=''),

N('studna-garage-building-kc','Studna Garage Building','Kansas City','kcmo','civic','standing',39.10950,-94.57905,'exact','view','walk','',
  '1922–1926',
  'A public garage for cars and trucks in the River Market, built in 1922 for Joseph Studna, a Jewish immigrant from Poland, and doubled in 1926 by a matching addition to the south. Cars were driven up a wooden ramp to park on the upper floor, so the front looks like a two-storey shop block but was all parking; in 1931 it held a hundred cars. The Studna family ran it into the 1970s. It was listed on the National Register in 2006.',
  look='A seven-bay front of tapestry brick on Oak Street with brick pilasters, soldier courses and cast-stone corner blocks, and a cast-stone panel carved "STUDNA" over one bay; the north part has a barrel roof on steel trusses. Some second-storey brick was replaced after a car crashed on the upper floor. The Register form of 2006 says the original wood windows remained on the front. Interior not checked.',
  hook='A 1920s parking garage built to look like a shop block.',
  accn='Private; look from Oak Street. Parking not checked: the River Market has street parking and lots.',
  links=[['National Register record: Studna Garage Building',NR+'06000539'],
         ['Missouri State Parks: National Register form, Studna Garage Building','https://mostateparks.com/sites/g/files/zuston361/files/media/pdf/2025/02/studna-garage-building.pdf']],
  brick='yes',bcol='red',stone='1922 STUDNA 415 OAK 417',stonew='Wikimedia Commons photograph "Studna Garage Building. Name over the door" (Mwkruse, 2015) shows the cast-stone panel; the Register form (2006) describes it as a panel with the carved name "STUDNA"',hours=''),

N('leasure-hall-ksu','Leasure Hall, Kansas State University','Manhattan','ks','civic','standing',39.19130,-96.58190,'exact','view','walk','',
  '1908',
  'Finished in 1908 for just over $71,000 as the college\'s building for veterinary medicine and bacteriology. It is named for E. E. Leasure, dean of the College of Veterinary Medicine for 38 years, and now holds two of the university\'s humanities departments.',
  look='A hall of rough-faced pale stone, by a photograph of 2009. Interior not checked.',
  hook='',
  accn='Kansas State University campus: the walks and lawns round the building are open ground; you look at it from outside. Parking on campus was not checked (look up the university\'s visitor parking before you go).',
  links=[['Kansas State University: Leasure Hall','https://www.k-state.edu/maps/buildings/LS/'],W('List of oldest buildings on Kansas colleges and universities')],
  brick='no',bcol='none',hours=''),

N('holoholoku-heiau-wailua','Holoholokū Heiau and the royal birthstones','Wailua','hi','worship','ruins',22.04911,-159.33755,'area','public','drive','',
  '',
  'Part of the Wailua Complex of Heiau, a National Historic Landmark and once the seat of the chiefs of Kauaʻi. Holoholokū, also called Ka Lae o Ka Manu, is thought to be the island\'s oldest heiau; its walls were of stone with pieces of branch coral. Close by are Pōhaku Hoʻohānau, the stone where women of high rank gave birth, and Pōhaku Piko, a niche for a newborn\'s cord. Of the complex\'s sites, Wikipedia says only Holoholokū has been largely restored.',
  look='A stone-walled enclosure with the birthstone and the umbilical-cord stone nearby. Poliʻahu Heiau and the bellstone are further up the same ridge on Kuamoʻo Road (Route 580), across from ʻŌpaekaʻa Falls; Malae Heiau is not open to visitors. These are sacred places: keep to the paths and leave the stones as they are.',
  hook='',
  accn='Wailua River State Park (Hawaii Division of State Parks). The National Park Service puts the heiau and the stones about 300 yards northwest of the junction of Kuhio Highway (Route 56) and Kuamoʻo Road (Route 580). The park page gives the hours; since February 2026 it charges non-residents an entry fee and a parking fee per car (residents with Hawaii ID free), paid by card. Where to park for this part of the park was not checked.',
  links=[['National Park Service: Wailua Complex of Heiaus','https://www.nps.gov/places/wailua-complex-of-heiaus.htm'],
         ['Hawaii State Parks: Wailua River State Park','https://dlnr.hawaii.gov/dsp/parks/kauai/wailua-river-state-park/'],
         W('Wailua River State Park')],
  brick='no',bcol='none',hours='Park daily 7 a.m. to 7:45 p.m.'),

N('victoria-main-street-pe','Victoria village: Main Street','Victoria','pe','town','standing',46.21473,-63.49066,'site','public','walk','',
  '1819–',
  'A small seaport on the south shore laid out on a grid in the 1800s on the estate of James Bardin Palmer, who founded it in 1819. By the late 1800s it had three wharves and shipped potatoes and eggs by schooner, and steamers brought summer visitors, so hotels and stores grew up along Main Street. Several of them are on the provincial heritage register: the Orient Hotel of about 1900, the Landmark Cafe in a store of about 1886, and Eureka House of the 1860s, a hotel by the government wharf.',
  look='Wood-shingled and clapboard buildings on Main and Water Streets: the three-storey Orient Hotel at 34 Main Street, which keeps ornate Victorian hardware on its double front doors; the Landmark Cafe at 12 Main Street, with a transom light, hood mouldings and pilasters; and Eureka House at 20 Water Street, on the corner by the wharf. The community hall of 1915, now the Victoria Playhouse, and the range lights are nearby.',
  hook='',
  accn='Public streets in the village. The Orient Hotel and the Landmark Cafe are working businesses; their hours were not checked. Victoria has a public lot on Causeway Road, a short walk away (OpenStreetMap).',
  links=[W('Victoria, Prince Edward Island'),HP('Orient Hotel',5677),HP('Landmark Cafe',5678),HP('Eureka House',5672)],
  th=[46.21364,-63.48919],thn='Public parking, Causeway Road (OpenStreetMap)',
  apart='victoria-playhouse-hall: the community hall is one building on Howard Street; this entry is the Main Street of the village',
  brick='no',hours=''),
]

PIN_NOTES={
 'kimball-stage-stop':'Address lookup of 318 Bitner Road, Park City, about 15 m from Wikipedia\'s point; checked on the aerial.',
 'merrill-magee-house-warrensburg':'Wikipedia\'s point, about 50 m from the address lookup of 2 Hudson Street; checked on the aerial.',
 'st-johns-lutheran-church-lancaster-pa':'Address lookup of 223 West Orange Street, Lancaster; checked on the aerial.',
 'studna-garage-building-kc':'Address lookup of 415 Oak Street, Kansas City; checked on the aerial.',
 'leasure-hall-ksu':'The map service\'s point for Leasure Hall, matching OpenStreetMap\'s building; checked on the aerial.',
 'holoholoku-heiau-wailua':'Worked out from the National Park Service\'s directions (about 300 yards northwest of the junction of Routes 56 and 580); the heiau could not be picked out under the trees, so the pin marks the area beside Kuamoʻo Road.',
 'victoria-main-street-pe':'Address lookup of 12 Main Street, the Landmark Cafe, a business on Main Street; the Orient Hotel is about 130 m up the street. A first point between them fell in a yard and was moved.',
}
