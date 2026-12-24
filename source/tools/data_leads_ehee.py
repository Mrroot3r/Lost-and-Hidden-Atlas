# December 24, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Five places added: the Farmington Canal office building at Avon, Connecticut; the McBurney House (1797) near Canisteo,
# New York; the Mobile Carnival Museum in the Bernstein-Bush House, Mobile, Alabama; the unfinished Fort Babcock battery on
# Kruzof Island near Sitka, Alaska; and the Shelter Island Heights camp-meeting grounds of 1872, New York.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_ehee','label':'Leads settled: a canal office, a 1797 house, a carnival museum, a lost battery and a camp-meeting town','added':'2026-12-24 08:55'}

PLACES=[
N('avon-canal-office-ct','Farmington Canal office building, 12 West Main Street','Avon','cthv','canal','standing',41.81007,-72.83121,'site','view','drive','','c. 1830',
  'A two-storey commercial building of about 1830 beside the Avon Congregational Church. Wikipedia\'s article on the New Haven and Northampton Canal says it housed the canal company\'s Avon offices; Historic Buildings of Connecticut is more careful and says it is thought to have served as the canal\'s offices and perhaps a warehouse. The canal was dug through Avon in 1828 and 1829. Since then the building has been a feed store, a school, a home and, from 1947 to 1967, the town\'s post office.',
  'One of the few buildings left in Connecticut that is tied to the Farmington Canal. It stands at the street next to the white Congregational church, and today holds businesses and flats. Interior not checked.',
  'The canal is long dry, but its office is still on Main Street.',
  'Private property with businesses and homes inside; look from West Main Street. The canal\'s aqueduct abutments and bed in Avon are reached by town trails (not described here).',
  [L('Historic Buildings of Connecticut: 12 West Main Street, Avon (1830)','https://historicbuildingsct.com/12-west-main-street-avon-1830/'),W('New Haven and Northampton Canal')],
  conf='mixed',brick='?',apart='avon-congregational-church: the church next door is a separate building; this is the canal-era commercial building beside it'),
N('mcburney-house-canisteo-ny','McBurney House (oldest house in Steuben County)','Canisteo','wny','house','standing',42.28545,-77.62445,'site','view','drive','','1797',
  'A New York State marker of 1932 at the roadside says Colonel James McBurney put this house up in 1797 and calls it the oldest house in Steuben County and a probable station of the Underground Railroad. Wikipedia repeats the marker. It stands on McBurney Road, which was New York Route 36, the main road between Canisteo and Hornell, before the new highway was built about 1970. A 2025 article in the Hornell Sun says the house is a museum of the county historical society with a tunnel to the river; no page of the historical society that says so was read, so that is not confirmed.',
  'The house and the state marker stand at the corner of McBurney Road and Magee Road, at 5872 McBurney Road (Dineen Road on some maps). Interior not checked.',
  'The oldest house in Steuben County, says the marker.',
  'Treat it as a private house and look from McBurney Road; nothing read says it opens to visitors. The town is Hornellsville, the post office Hornell or Canisteo.',
  [L('Marker: Oldest House in Steuben County (HMdb)','https://www.hmdb.org/m.asp?m=114597'),W('McBurney House'),L('The Hornell Sun, August 13, 2025','https://hornellsun.com/?p=33911')],
  conf='mixed',brick='?'),
N('mobile-carnival-museum-bernstein-bush-house','Mobile Carnival Museum (Bernstein-Bush House)','Mobile','al','house','standing',30.68848,-88.04530,'exact','open','drive','','1872',
  'The museum of more than 300 years of Carnival and Mardi Gras in Mobile opened in 2005 in the Bernstein-Bush House on Government Street. The Encyclopedia of Alabama calls the house a Creole cottage built in 1872; Wikipedia calls it a mansion. The Mobile Carnival Association, which has run the city\'s Carnival since 1872, founded the museum and pays for it from admission fees, rentals and gifts.',
  'Inside are the gowns, trains and jewels of Carnival queens, and the old carriage house behind the house holds a float you can stand on and throw from. The house\'s own rooms and woodwork were not checked.',
  'Three hundred years of Mardi Gras in an 1872 house.',
  'A museum that charges admission. Its own site could not be read when this was written, so check its days and hours before going.',
  [L('Encyclopedia of Alabama: William and Emily Hearin Mobile Carnival Museum','https://encyclopediaofalabama.org/article/william-and-emily-hearin-mobile-carnival-museum/'),W('Mobile Carnival Museum')],
  conf='mixed',brick='?',hours='?'),
N('fort-babcock-kruzof-island-ak','Fort Babcock (Battery 290), Shoals Point','Sitka','ak','fort','ruins',57.0142,-135.6366,'area','public','boat','forts','1941–1944',
  'In 1941 the War Department took 4,070 acres of Kruzof Island, across Sitka Sound, for a coastal fort, one of three gun batteries meant to guard the naval base at Sitka; the others were on Biorka and Makhnati islands. Concrete Battery 290 was only partly finished and its six-inch guns were never mounted. A construction camp, quarters, a power plant, a pump house with its water line and the Lava Point base-end station and observation tower were built before the Army left in 1944. The Army Corps of Engineers found PCB and fuel contamination, and planned to dig it out in the summer of 2025.',
  'The Army Corps of Engineers\' fact sheet speaks of the partly built concrete battery and the old military road, in the forest of the island; how much of the other buildings is left was not checked. A 2022 radio story shows a former observation point on Shoals Point. Not checked on the ground; the pin marks the spot the federal names file gives, not a structure.',
  'A gun battery that never got its guns.',
  'The site is in the Tongass National Forest, under the Forest Service, about 11 miles west of Sitka across Sitka Sound: there is no road, only a boat. The Army Corps of Engineers worked on a contamination clean-up from 2024, with a field camp and the old road cleared; keep out of any work area. Abandoned concrete can be unsafe: do not climb on it or go into it.',
  [L('Army Corps of Engineers fact sheet, August 2024','https://kcaw.org/wp-content/uploads/2024/11/2024_Fact-Sheet-Fort-Babcock_AUG.pdf'),L('KCAW, January 21, 2022: Fort Babcock to be cleaned of PCB pollution','https://www.kcaw.org/2022/01/21/sitkas-abandoned-fort-babcock-to-be-scrubbed-of-pcb-pollution/')],
  brick='?'),
N('shelter-island-heights-ny','Shelter Island Heights: the camp-meeting grounds of 1872','Shelter Island Heights','nyc','town','standing',41.08444,-72.35722,'area','view','walk','','1872–1930',
  'The Shelter Island Grove and Camp Meeting Association of the Methodist Episcopal Church was formed in 1871 and had the Heights laid out in 1872 by Robert Morris Copeland, one of the first generation of American landscape architects. The camp meeting grew into a summer resort that has changed the island every summer since. The town\'s plan calls it a fine example of the picturesque, naturalistic landscapes of that time. The National Register listed it as a district in 1993, with 141 old buildings, in Queen Anne, Gothic Revival and Craftsman styles among others.',
  'The roads of the 1872 plan over the hill above Dering Harbor, with houses from 1872 to about 1930 (the years the Register gives). Union Chapel in the Grove (1875), the most important building left from the camp meeting, has an entry of its own. Nearly every building is a private house.',
  'A Methodist camp meeting that turned into a Victorian summer town.',
  'Public streets through a village of private houses: look from the road. Parking not checked.',
  [L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/93000335'),W('Shelter Island Heights Historic District'),L('Town of Shelter Island, comprehensive plan: history and culture','https://www.shelterislandtown.gov/DocumentCenter/View/380/History-and-Culture-PDF')],
  brick='?',arch='Robert Morris Copeland',archw='The National Register record names Copeland among the designers, and the Town of Shelter Island plan says he laid the Heights out in 1872',
  apart='union-chapel-shelter-island-heights: the chapel is one building inside the district'),
]

PIN_NOTES={
  'avon-canal-office-ct':'The pin is the address point for 12 West Main Street, Avon, beside the Congregational church; on the aerial it falls at the edge of a small building west of the church, so it marks the site.',
  'mcburney-house-canisteo-ny':'The pin is the address point for 5872 McBurney Road; the marker stands at the corner of Magee Road, about 1.6 miles from the Kanestio Castle marker in Canisteo.',
  'mobile-carnival-museum-bernstein-bush-house':'The pin is the address point for 355 Government Street, Mobile.',
  'fort-babcock-kruzof-island-ak':'The pin is the point the federal names file gives for Fort Babcock, near Shoals Point on Kruzof Island; the battery itself was not picked out on the aerial.',
  'shelter-island-heights-ny':'The pin is the district point from Wikipedia, on an open green among the houses of the Heights; it marks the area, not one building.',
}
