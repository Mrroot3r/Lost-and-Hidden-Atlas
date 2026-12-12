# December 12, 2026: a "leads" session (PROMPTS.md job 3), places from the lead queue. Sources read: Parks Canada's
# Directory of Federal Heritage Designations and Ontario's Historical Plaques for Fort Norfolk; South Carolina State Parks'
# own pages and Wikipedia for Musgrove Mill; Wikipedia and the house's own tour page for the Armour-Stiner house; the
# National Register forms for the Nevada Central turntable and St. Augustine's at Austin, Nevada, with Wikipedia and an
# Associated Press story (Crux, 2014) on the church's reopening. Pins looked at on the aerial.
from data_b import N
from data_ma import W
BATCH={'key':'leads_qfcx','label':'Leads: Fort Norfolk, Musgrove Mill, the Octagon House at Irvington, two at Austin, Nevada','added':'2026-12-12 02:15'}

def L(t,u): return [t,u]

PLACES=[
N('fort-norfolk-turkey-point-on','Fort Norfolk site (Turkey Point plaque)','Turkey Point','on','fort','marker',42.69895,-80.32492,'site','public','drive','forts','1814–1815',
  'A British post of the War of 1812 on the bluff above Turkey Point on Lake Erie. Simcoe had picked the point for a fort and naval station in the 1790s, but nothing was built until 1814, after Procter\'s retreat from Amherstburg, and then only a blockhouse and part of a palisade before the project was given up; by 1826 the post had decayed and the naval plans moved to the Grand River. It was named a National Historic Site of Canada in 1925.',
  look='Parks Canada says no remains of the fort are known. What there is to see is the national historic site plaque, at a pull-out by the road to the provincial park\'s golf course, and the bluff between two ravines east of Old Hill Road where the post stood.',
  accn='In Turkey Point Provincial Park (Ontario Parks), 76 Old Hill Road: the plaque is at a pull-out on the north side of the road to the golf course, about 1 km from the Turkey Point Road and Front Road corner by way of Front Road and Old Hill Road. The park\'s 2026 operating season was May 1 to October 25; day-use fees were not checked.',
  links=[L('Parks Canada: Fort Norfolk National Historic Site of Canada','https://www.pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=561'),L('Ontario\'s Historical Plaques: Turkey Point','https://www.ontarioplaques.com/Plaques/Plaque_Norfolk22.html'),L('Ontario Parks: Turkey Point','https://ontarioparks.ca/park/turkeypoint'),W('Fort Norfolk (Ontario)')],
  brick='no',bcol='none'),
N('musgrove-mill-state-historic-site','Musgrove Mill battlefield: house ruins and mill site','Cross Anchor','sc','landmark','ruins',34.59354,-81.85248,'area','open','walk','','1780',
  'On August 19, 1780, about 200 Patriot militia, Isaac Shelby\'s Overmountain Men among them, struck a Loyalist camp by a ford of the Enoree River here, on Edward Musgrove\'s land, where the counties of Spartanburg, Laurens and Union now meet. The ground is a state historic site with a visitor centre and exhibits on the battle.',
  look='The British Camp Trail (red blazes, about a mile) loops along the river past the ruins of the Musgrove house, the Mary Musgrove monument, the place of the 18th-century ford and the site of Musgrove\'s grist mill, each with a wayside sign. Horseshoe Falls is a separate area of the park.',
  accn='South Carolina State Parks, Battle of Musgrove Mill State Historic Site. Admission $3 adults, $1.50 South Carolina seniors, $1 ages 6 to 15, under 6 free. Park at the lot in front of the visitor centre; the trail starts beside the picnic shelter there. Leashed pets allowed in most outdoor areas.',
  links=[L('South Carolina State Parks: Battle of Musgrove Mill','https://southcarolinaparks.com/musgrove-mill'),L('South Carolina State Parks: Musgrove Mill trails','https://southcarolinaparks.com/musgrove-mill/trails'),W('Musgrove Mill State Historic Site')],
  th=[34.59261,-81.85234],thn='Visitor centre parking, State Park Road',
  brick='?',hours='Grounds daily 9 a.m. to 6 p.m.; visitor centre closed Thanksgiving, December 24 and 25'),
N('armour-stiner-octagon-house-irvington','Armour-Stiner Octagon House','Irvington','midh','landmark','standing',41.03083,-73.87056,'exact','open','drive','','1859–1876',
  'The only known fully domed octagonal house, at 45 West Clinton Avenue, modelled on Bramante\'s Tempietto in Rome. The financier Paul J. Armour built it in 1859 to 1860 on Orson Squire Fowler\'s octagon-house ideas; the tea importer Joseph Stiner enlarged it and added the dome in 1872 to 1876. The historian Carl Carmer owned it from 1946 to 1976, and the National Trust for Historic Preservation held it briefly in 1976 to save it from demolition. A National Historic Landmark since 1976; its architect is not known.',
  look='An eight-sided house under a great dome, ringed by a colonnaded veranda. One-hour guided tours by docents take in the outside and the inside; seasonal tours also show the restored 19th-century garden.',
  accn='A private house that opens for ticketed guided tours ($34 a person; ages 12 and up suggested). Free but limited parking on the driveway and in the circle in front of the house, for ticket holders: arrive no more than 15 minutes before the tour. Otherwise look from West Clinton Avenue.',
  links=[W('Armour–Stiner House'),L('The Armour-Stiner Octagon House: guided tour','https://armourstiner.com/guided-tours/the-armour-stiner-octagon-house-a-guided-tour/')],
  brick='?',hours='Guided one-hour tours by ticket on set dates (seasonal tours such as May 8 to June 15); dates on the house\'s own site'),
N('nevada-central-turntable-austin-nv','Nevada Central Railroad turntable','Austin','nv','rail','traces',39.497108,-117.08385,'area','view','drive','','1880–1938',
  'The turntable pit at the Austin end of the Nevada Central, a narrow-gauge line built from Battle Mountain from September 1879 and finished to Austin in February 1880, with the Northwestern Construction Company as contractor; D. McDonald saw the depot turntable and engine house finished. It stood at Clifton, the vanished settlement at the mouth of Pony Canyon, and served until the line closed in 1938.',
  look='The National Register form (2003) describes a sunken ring about 70 feet across with granite retaining walls and a poured-concrete pivot in an iron casing, four bolts still on top, all overgrown with sagebrush; concrete footings of the engine house lie to the east and of a long frame railroad building to the west, and the rail bed can be traced both ways. The partly ruined Austin Mining Company mill of about 1890 is in view.',
  accn='The Register form of 2003 gives the land as private; the federal public-land map now puts the pin on Bureau of Land Management land (Mount Lewis Field Office). Ownership was not settled here, so treat it as private: it lies off the Austin Roping Arena road, south of US 50, at the west end of Austin, and is to be looked at from the road.',
  links=[L('National Register record (03000759)','https://npgallery.nps.gov/AssetDetail/NRIS/03000759'),L('National Register nomination form','https://npgallery.nps.gov/GetAsset/b1ca2984-f742-4f5b-9b1f-6f27b829bb5b'),W('Nevada Central Railroad')],
  brick='no',bcol='none',builder='Northwestern Construction Company; D. McDonald',archw='National Register form: the Northwestern Construction Company of James H. Ledlie was contractor for the line, and D. McDonald saw the Clifton depot turntable and engine house to completion'),
N('st-augustines-church-austin-nv','St. Augustine\'s Church (St. Augustine\'s Cultural Center)','Austin','nv','worship','standing',39.49306,-117.06972,'exact','view','walk','','1866',
  'Built in 1866 at 113 Virginia Street, on a hill above the town, and the oldest Catholic church building in Nevada: a one-storey brick nave on a granite foundation with a Gothic Revival entry tower and Italianate touches, a sacristy added about 1900, and a renovation in 1939. Closed for years, it was bought from the Diocese of Reno and given to a nonprofit, restored over ten years, and reopened as a cultural centre in September 2014.',
  look='Inside are murals painted about 1940 on all four walls of the nave by Rafael (Raphael) Jolly and Duff Jolly, grained pews and a Kilgen pipe organ, which the restoration kept and refurbished. The building is now a community cultural centre with a meeting room below.',
  accn='Owned by a nonprofit cultural centre and used for events. No regular opening hours were found: look from Virginia Street. Street parking in Austin.',
  links=[W('St. Augustine\'s Catholic Church (Austin, Nevada)'),L('National Register record (03000758)','https://npgallery.nps.gov/AssetDetail/NRIS/03000758'),L('Crux (Associated Press): Historic Austin church reopens as cultural center','https://cruxnow.com/church/2014/09/historic-austin-church-reopens-as-cultural-center')],
  brick='?',hours='?'),
]

PIN_NOTES={
  'fort-norfolk-turkey-point-on':'The plaque position Ontario\'s Historical Plaques gives (N 42 41.937, W 80 19.495). Parks Canada places the site on the bluff east of Old Hill Road at the golf course entrance.',
  'musgrove-mill-state-historic-site':'Wikipedia\'s point for the historic site, by the visitor centre. The house ruins, ford and mill site are along the trail by the Enoree River and were not placed exactly.',
  'armour-stiner-octagon-house-irvington':'Wikipedia\'s point for 45 West Clinton Avenue; on the leaf-off aerial it falls on the round domed house.',
  'nevada-central-turntable-austin-nv':'The National Register list point, taken by the form from nearby features and old photographs, not from a survey of the pit. On the satellite picture the point is in sagebrush south of the roping arena and its gravel lots; the pit could not be made out, so the pin marks the area only.',
  'st-augustines-church-austin-nv':'Wikipedia\'s point for 113 Virginia Street.',
}
