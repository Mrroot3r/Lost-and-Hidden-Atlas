#!/usr/bin/env python3
# Carteret County, North Carolina (Beaufort, Morehead City, Cape Lookout, Down East), and five waiting leads elsewhere in the state,
# batch nc_jrqt, December 27, 2026. Sources: the state's copies of the National Register forms and its 2012 survey of the county, the
# Beaufort Historical Association, Beaufort Artist, the National Park Service, NOAA, the Society of Architectural Historians,
# the North Carolina Conference of the United Methodist Church, Coastal Review, Our State and the Down East tour. Every pin was
# looked at on Esri satellite pictures; two were found on United States Geological Survey maps.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def SF(c,t='National Register form (PDF)'): return L(t,'https://shpo-images.dncr.nc.gov/%s.pdf'%c)
def NR(n): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n)
def BA(p,t): return L(t,'https://beaufortartist.blogspot.com/%s'%p)
BHS=L('Beaufort Historic Site, buildings','https://beauforthistoricsite.org/?p=21')
BHT=L('Beaufort Historic Site, tours','https://beauforthistoricsite.org/?p=17')
SURV=L('County architectural survey, 2012 (PDF)','https://www.dncr.nc.gov/historic-preservation-office/survey-and-national-register/surveyreports/carteretcountysurvey-2012/download')
FERRY=L('Cape Lookout National Seashore, ferries and directions','https://www.nps.gov/calo/planyourvisit/directions.htm')
VILL=L('National Park Service, Cape Lookout Village','https://www.nps.gov/calo/learn/historyculture/capelookoutvillage.htm')
HI=[34.68532,-76.52741]; HIN='Harkers Island Visitor Center, 1800 Island Road: parking for the passenger ferry'
CAPE=('National Park Service land, reached only by boat. The passenger ferry runs all year from the Harkers Island Visitor Center to the '
 'lighthouse, and from Beaufort in summer, weather allowing. From the lighthouse it is a hike along open beach or a ride on the '
 'beach shuttle truck; bring water.')

BATCH={'key':'nc_jrqt','label':'North Carolina: Carteret County','added':'2026-12-27 08:07'}

PLACES=[
N('beaufort-historic-district-nc','Beaufort historic district','Beaufort','nc','town','standing',34.71722,-76.66611,'area','public','walk','','1713–',
'The third oldest town in North Carolina, laid out on a grid about 1713, with its back to the marsh and its face to the water. It lived by '
'whaling, menhaden, small trade and boatbuilding, and never had the money to pull itself down and start again.',
look='Street after street of white frame houses with two-story porches; the National Register form says there is scarcely a house without one. '
'Front Street has the best row, facing the harbor. Look for the Davis House, once a hotel, with a porch thirteen bays long, the Duncan House of '
'about 1790, the Leecraft houses at 301 to 307 Ann Street, and the little stone Bank of Beaufort at 418 Front Street. The Methodist church of 1854 '
'on Ann Street, remodeled in 1897, had a tower that sailors steered by.',
hook='A whole seaport of double porches.',
accn='Walk it from the public sidewalks. The houses are private homes.',
links=[SF('CR0001'),L('Society of Architectural Historians, Beaufort','https://sah-archipedia.org/node/80948'),L('Ann Street Methodist Church history (PDF)','https://nccumc.org/history/wp-content/uploads/sites/14/Ann-Street-UMC-History.pdf'),NR('74001331')],
brick='no',stars='3'),

N('old-carteret-county-jail-beaufort-nc','Old Carteret County Jail','Beaufort','nc','jail','standing',34.71788,-76.66488,'area','open','drive','','c.1829–1954',
'Elijah Whitehurst built this jail for the county for $2,800, and local history says the masons who were then at work on Fort Macon made its '
'brick. The walls are 28 inches thick. The cells were wood strapped with iron, and a trap door upstairs served the gallows; one hanging is recorded, '
'in 1874. Prisoners slept here until the 1950s.',
look='A small, square-shouldered building of stuccoed brick, two stories and three bays wide. It stood on Courthouse Square until 1977, when it was '
'moved to the lawn of the Beaufort Historic Site, and it was fully restored in 2022. Its neighbors are worth the same visit: an apothecary and '
'doctor\'s office of about 1859 with most of its original bottles and instruments, the Leffers Cottage, two Bell family houses and the courthouse of 1796.',
hook='Walls 28 inches thick, and a trap door in the upstairs floor.',
accn='Beaufort Historic Site, 130 Turner Street. The grounds are free all year; the buildings are opened on guided tours, $15 for adults and $6 for '
'children, with a day\'s notice at (252) 728-5225.',
links=[BHS,BHT,BA('2014/01/1829-jail.html','Beaufort Artist, the 1829 jail'),BA('2020/01/the-beaufort-restoration-grounds.html','Beaufort Artist, the restoration grounds')],
brick='no',hours='Tours Monday to Saturday: April to November 10 a.m. and 2:30 p.m.; December to March 10:30 a.m. and 2 p.m.',
builder='Elijah Whitehurst',archw='Beaufort Artist, a local history site',stars='3'),

N('old-burying-ground-beaufort-nc','Old Burying Ground','Beaufort','nc','burial','standing',34.71861,-76.66364,'exact','public','walk','','1724–',
'The town set this lot aside in June 1724, and the oldest stone that can still be read is from 1756. The legislature declared it full in 1825; people '
'went on being buried here into the early 1900s. Here lie the privateer Otway Burns, with one of his ship\'s guns on his tomb, and men of the schooner '
'Crissie Wright, whose ship went aground on Shackleford Banks in a storm in January 1886.',
look='Live oaks have closed over the whole block, and under them are about 200 stones from before the Civil War, cypress slabs cut in some seventeen '
'shapes, and low brick vaults built over the graves to hold them against high water. One wooden plank, heaped with toys, coins and seashells, reads '
'"Little Girl Buried in Rum Keg". The story is that her father brought her body home from sea in a cask; no record of her has been found, and the head of the '
'local historical association thinks it may have been made up in the 1960s by a storytelling club called the Fishtown Liars.',
hook='A cannon on one grave, toys on another.',
accn='The 400 block of Ann Street, owned by the town. Free; maps for a self-guided walk are inside the gate. No page read gives the hours of the gate. '
'Guided tours are booked a day ahead at (252) 728-5225.',
links=[SF('CR0006'),L('Beaufort Historic Site, the Old Burying Ground','https://beauforthistoricsite.org/?p=261'),L('Coastal Review, the girl in the rum keg','https://coastalreview.org/2024/10/rum-keg-girl-in-beauforts-burying-ground-true-story/'),NR('74001332')],
brick='some',stars='4'),

N('jacob-henry-house-beaufort-nc','Jacob Henry House','Beaufort','nc','house','standing',34.71804,-76.66720,'site','view','walk','','c.1794–1802',
'Jacob Henry, who was Jewish, sat in the state legislature for this county. In 1809 another member moved to unseat him, because the constitution asked '
'officeholders to accept the New Testament. Henry answered with a speech for religious freedom, and he kept his seat.',
look='A tall frame house with beaded weatherboards on a foundation of ballast stones, the stones ships carried for weight and threw out here. The roof has five '
'planes, sweeping down over a two-story porch with plain Tuscan columns above Doric ones.',
hook='The man who kept his seat with a speech.',
accn='229 Front Street. A private house: look from the sidewalk.',
links=[SF('CR0005'),NR('73001303')],
brick='?',stars='2'),

N('gibbs-house-beaufort-nc','Gibbs House','Beaufort','nc','house','standing',34.71408,-76.65940,'exact','view','walk','','c.1851',
'From 1880 Johns Hopkins University rented this house for about ten summers as its Seaside Laboratory. The National Register form calls it probably the first '
'school of marine biology in the United States. The darkroom the scientists put in is still there, and their work led to the federal fisheries '
'laboratory that opened at Beaufort in 1899.',
look='A big, plain Greek Revival frame house with a low hipped roof and a two-story porch looking across its lawn to the water.',
hook='A seaside laboratory of 1880, in a family house.',
accn='903 Front Street. A private house: look from the street.',
links=[SF('CR0004'),NR('73001302')],
brick='?',stars='2'),

N('st-pauls-episcopal-church-beaufort-nc','St. Paul\'s Episcopal Church','Beaufort','nc','worship','standing',34.71975,-76.66665,'exact','view','drive','','1857',
'The lot was sold for ten dollars in 1856. The church was probably built by the town\'s shipbuilders, and the inside is often said to look like '
'an ark turned upside down. The pews were put in as temporary ones, and they are still the pews.',
look='Upright boards and battens, pointed windows and a steep roof. Inside, the scissor trusses that carry the roof are left bare.',
hook='An upside-down ark, probably by shipwrights.',
accn='209 Ann Street. An active parish; no page read gave visiting hours.',
links=[SF('CR0001','National Register form, Beaufort (PDF)'),BA('2007/05/','Beaufort Artist, May 2007')],
brick='no',stars='3'),

N('purvis-chapel-beaufort-nc','Purvis Chapel','Beaufort','nc','worship','standing',34.71883,-76.66300,'exact','view','walk','','1820–1821',
'The oldest church in the town still in use. The Methodists bought the corner in 1820 and dedicated the building in 1821 before it was finished. When they moved next door in 1854 '
'the Black members were given this one (a church history says about 1860). In 1863 James Walker Hood brought them into the '
'African Methodist Episcopal Zion Church, and they have it still.',
look='A gabled church on the edge of the Old Burying Ground. The front was enlarged about 1900, with a three-stage corner tower, patterned shingles in the gable and stained glass. The bell, cast in Glasgow, is now kept inside.',
hook='The same congregation since the Civil War.',
accn='217 Craven Street. An active church; no page read gave service times.',
links=[BA('2008/11/purvis-chapel-amezion-church-1820.html','Beaufort Artist, Purvis Chapel'),L('Visit North Carolina','https://www.visitnc.com/listing/purvis-chapel'),L('Ann Street Methodist Church history (PDF)','https://nccumc.org/history/wp-content/uploads/sites/14/Ann-Street-UMC-History.pdf')],
brick='?',stars='2'),

N('beaufort-depot-nc','Beaufort Depot','Beaufort','nc','rail','standing',34.71774,-76.66066,'exact','view','drive','','1906–1938',
'The first train came in to Beaufort on November 18, 1906. The town held a Gala Week the next June. '
'Passenger trains stopped in 1938, by the local history, and from 1940 the station was the town library.',
look='A long frame station under a big orange roof, with very deep eaves, in the style called Spanish Colonial Revival. It was restored in 1996.',
hook='A Spanish roof at the end of the line.',
accn='At Broad and Pollock Streets. See it from the street; its present hours were not found.',
links=[SF('CR0001','National Register form, Beaufort (PDF)'),BA('2010/06/','Beaufort Artist, June 2010')],
brick='?',stars='2'),

N('carteret-county-home-nc','Carteret County Home','Beaufort','nc','inst','standing',34.73112,-76.65010,'exact','view','drive','','1914–1943',
'The county poorhouse. The contractor Clarence Simpson\'s bid of $3,387.30 was accepted on April 6, 1914, and people moved in on June 1, eight weeks later. When it closed in June 1943, '
'the county filled it with 150 wartime farm workers, and later it became apartments.',
look='A two-story center with a long, low wing on each side, eight rooms to a wing, all in a row. The National Register form admires its "stark simplicity". It named five old '
'cedar trees on the grounds.',
hook='A poorhouse finished in eight weeks.',
accn='Just off Route 101 near Route 70. Look from the road: what it is used for now was not confirmed.',
links=[SF('CR0226'),W('Carteret County Home'),NR('84000528')],
brick='?',builder='Clarence Simpson',archw='National Register form',stars='2'),

N('cape-lookout-village-nc','Cape Lookout Village','Cape Lookout, near Harkers Island','nc','town','standing',34.60700,-76.53520,'area','public','boat','','1887–',
'Lifesavers, lighthouse keepers and fishing families lived on this strip of sand between the ocean and the bight, about 80 of them at the most, in the early 1900s. '
'They had a post office for barely a year, in 1910 and 1911. From the 1920s it was more and more a place for summer cottages and fishing camps.',
look='Small wooden houses strung along a sand road in the pines and live oaks; there were ten or so close together in 2000. One is the lifesaving station of 1887, with fancy wooden trusses in its gables, moved here in 1958. '
'Another is the Coca-Cola House, built in the 1920s for a bottling family from New Bern. Storms have been taking the place apart: in 2020 the '
'Park Service announced that three houses would come down, and in 2023 it finished repairing the Guthrie-Ogilvie House of about 1924. A study of 2025 warned that more will be '
'lost without money.',
hook='A fishing village left to the wind.',
accn=CAPE+' Keep out of the houses, which are shut and fragile.',
links=[VILL,SF('CR0266'),L('National Park Service, December 2020 news release','https://www.nps.gov/calo/learn/news/2020-12-03.htm'),L('National Park Service, November 2023 news release','https://www.nps.gov/calo/learn/news/2023-11-14.htm'),FERRY,NR('00000692')],
brick='no',th=HI,thn=HIN,stars='3'),

N('cape-lookout-coast-guard-station-nc','Cape Lookout Coast Guard Station','Cape Lookout, near Harkers Island','nc','inst','standing',34.60312,-76.53795,'exact','public','boat','','1916–1982',
'Three stations were built to this plan on the North Carolina coast, and this is the only one left. W. J. B. Shull of Newport began it in August 1916. It was meant for a crew of nine and '
'later housed twenty-two.',
look='A wide wooden house with a steep roof and a windowed lookout riding on top, one tall chimney half buried in its side. Behind it are the galley of 1917, an equipment building and a '
'cistern, all alone in a clearing.',
hook='The last of three, with its lookout still on.',
accn=CAPE+' The station is just south of the village houses, inside the national seashore. No page read says that it is open, so look at it from the road.',
links=[SF('CR0266','National Register form, Cape Lookout Village (PDF)'),VILL,FERRY,NR('88003436')],
brick='no',builder='W. J. B. Shull',archw='National Register form, which says the architect is unknown',th=HI,thn=HIN,stars='3'),

N('cape-lookout-gun-battery-nc','Cape Lookout gun battery','Cape Lookout, near Harkers Island','nc','fort','ruins',34.60245,-76.54170,'area','public','boat','','1942–1944',
'In the spring of 1942, with ships burning offshore, the Army came to guard the anchorage inside the cape. It brought two five-inch Navy guns, a radar, a command post and up '
'to 200 men, who called the post "The Rock". A net was strung across the bight to stop submarines. By October 1944 it was over.',
look='The sea is taking it. The concrete gun positions tilt in the surf, the footing of the command tower lies below the high-water line, and radar footings are just behind the beach. A ring of granite '
'rocks round a hollow on top of a tall dune is all that is left of the machine-gun nest.',
hook='Gun platforms going out with the tide.',
accn=CAPE+' The concrete is on the ocean side, west of the old Coast Guard Station. It is broken and undercut: do not climb on it, and mind the surf.',
links=[L('American forts network, Cape Lookout battery','https://www.northamericanforts.com/East/North_Carolina/Cape_Lookout/photos1.htm'),SF('CR0266','National Register form, Cape Lookout Village (PDF)'),VILL,FERRY],
brick='no',th=HI,thn=HIN,stars='3'),

N('diamond-city-nc','Diamond City','Shackleford Banks','nc','town','gone',34.64572,-76.53742,'area','public','boat','','–1902',
'About 500 people lived here and hunted whales in boats launched from the ocean beach. The hurricane of August 1899 went right over the island, buried the gardens in sand, salted the wells and washed open the '
'graves. By 1902 everyone had gone. They took their houses with them, in pieces on skiffs or whole on boats lashed side by side, and put them up again on Harkers Island, at Salter Path and in Morehead City.',
look='Dunes, marsh and wild horses. Nothing marks the town, and part of its ground is now under water. The low sand ridge still called Diamond City Hills is the best guide to where it was.',
hook='The town that sailed away, houses and all.',
accn='National Park Service land, reached only by boat. Ferries run to this east end of Shackleford Banks from the Harkers Island Visitor Center in summer, and at other times on request.',
links=[W('Diamond City, North Carolina'),L('Our State, the descendants of Diamond City','https://www.ourstate.com/diamond-city-descendants/'),FERRY],
brick='no',th=HI,thn=HIN,stars='2'),

N('wades-shore-cemetery-nc','Wade\'s Shore Cemetery','Shackleford Banks','nc','burial','standing',34.68339,-76.63033,'area','public','boat','','',
'The whaling villages of Shackleford Banks left almost nothing behind when the people moved off after the hurricane of 1899. This graveyard at the west end is, as one magazine put it, "the only '
'remaining sign of human life on the Banks".',
look='It is in the woods behind the sound beach, up a faint footpath, with an old live oak at its entrance. Joe Lane Lewis, Serena Lewis and their son Fernie are among the names. In 2010 buried headstones '
'were dug out and set up again, and two vaulted graves were uncovered.',
hook='The last trace of the whalers, in the woods.',
accn='National Park Service land, reached only by boat; ferries run from Beaufort to the west end of Shackleford Banks all year. The spot is from an old government map, so allow time to look '
'for it, and leave everything as it is.',
links=[L('Our State, the descendants of Diamond City','https://www.ourstate.com/diamond-city-descendants/'),FERRY],
brick='?',stars='3'),

N('queen-annes-revenge-nc','Queen Anne\'s Revenge, Blackbeard\'s flagship','Beaufort','nc','water','water',34.71783,-76.66624,'area','open','drive','','1717–1718',
'Blackbeard took the French slave ship La Concorde on November 28, 1717, armed it and gave it a new name. The next June he ran it aground outside Beaufort Inlet and left it. The wreck lay unknown until '
'November 21, 1996, when the search company Intersal found it. The state has brought up more than 300,000 objects.',
look='You see the ship at the North Carolina Maritime Museum in Beaufort, which keeps what was raised and put more of it on show when it reopened in February 2026. The wreck itself is about a mile and a half southwest of '
'Fort Macon, under the sea in a protected area, and there is nothing to see from the shore.',
hook='What Blackbeard left behind, in a museum on the waterfront.',
accn='The museum, 315 Front Street, Beaufort; free. The pin is at the museum, not the wreck.',
links=[L('North Carolina Maritime Museum in Beaufort','https://ncmaritimemuseumbeaufort.com/about/'),L('State marker, Queen Anne\'s Revenge','https://www.dncr.nc.gov/blog/2026/04/15/queen-annes-revenge-c-86'),L('Queen Anne\'s Revenge Project','https://www.qaronline.org'),L('Coastal Review, the museum reopens','https://coastalreview.org/2026/02/beaufort-maritime-museum-reopens-after-yearlong-closure/'),NR('04000148')],
brick='no',hours='Tuesday to Saturday 10 a.m. to 5 p.m.; closed state holidays',stars='3'),

N('u-352-wreck-nc','Wreck of the U-352','Off Cape Lookout','nc','water','water',34.13682,-76.33907,'site','boat','boat','','1942',
'On May 9, 1942 this German submarine fired a torpedo at a small ship and missed. The ship was the Coast Guard cutter Icarus, which already had it on sonar and answered with depth charges. It was the first U-boat '
'that the Coast Guard sank off the East Coast. Icarus took 33 men out of the water, and one of them died on board.',
look='A hull 220 feet long, half buried in sand 110 feet down, with its conning tower, torpedo tubes and pressure hull still easy to make out under the coral. NOAA says it is probably the U-boat that sport '
'divers visit most.',
hook='A whole submarine on the sand, 110 feet down.',
accn='About 22 nautical miles south of Cape Lookout. For trained divers with a charter boat only. Men are still thought to be inside: look, and take and touch nothing.',
links=[L('NOAA, U-352','https://monitor.noaa.gov/shipwrecks/u-352.html'),NR('15000804')],
brick='no',stars='3'),

N('hmt-bedfordshire-wreck-nc','Wreck of HMT Bedfordshire','Off Cape Lookout','nc','water','water',34.18849,-76.27152,'site','boat','boat','','1935–1942',
'An English fishing trawler of 1935, armed and lent by Britain to protect American ships from submarines. The U-558 torpedoed it on May 12, 1942, and all 37 men died. Four of the bodies were found and buried on Ocracoke '
'Island, in a plot that is still kept.',
look='Three broken pieces 105 feet down. The boiler stands highest, six feet off the sand, near winch gear from its fishing days. Depth charges that never went off lie at the stern.',
hook='A fishing boat that came from England to help.',
accn='About 17 nautical miles off Cape Lookout. For trained divers with a charter boat only. The wreck is a British war grave: look, do not touch or enter, and keep away from the depth charges.',
links=[L('NOAA, HMT Bedfordshire','https://monitor.noaa.gov/shipwrecks/bedfordshire.html'),NR('15000421')],
brick='no',builder='Smith\'s Dock Co.',archw='National Register record',stars='2'),

N('webb-memorial-library-morehead-city','Webb Memorial Library','Morehead City','nc','library','standing',34.72071,-76.71397,'exact','open','drive','','1930–1937',
'Earle W. Webb put this up as an office building. His son died in 1932. Webb had the building made over in 1936, and opened it the next year as a library '
'in the son\'s memory.',
look='A small, dignified Colonial Revival building in red brick, five rows of long sides to one of long and short, on a corner one street back from the waterfront.',
hook='Offices that a father turned into a library.',
accn='812 Evans Street.',
links=[SF('CR0783')],
brick='yes',bcol='red',hours='Monday to Thursday 10 a.m. to 7 p.m.; Friday and Saturday 10 a.m. to 2 p.m.',stars='2'),

N('morehead-city-municipal-building','Morehead City Municipal Building','Morehead City','nc','gov','standing',34.72026,-76.71300,'exact','view','drive','','1926',
'Town hall, police and fire station in one, built in 1926. The firemen stayed until 2001.',
look='A small Florentine palace a block from the fishing boats: pale yellow stucco with limestone trim over brick. The frieze says what it is, and the fire company\'s bell '
'is kept with a dedication to the men who served from 1910 to 1923.',
hook='A little Florence by the docks.',
accn='202 South 8th Street. See it from the street. The city has since built a new city hall; what this one is used for now was not confirmed.',
links=[SF('CR0845'),NR('04000828')],
brick='no',bcol='maybe',builder='Jones Brothers Builders',archw='National Register form, which names no architect',
stone='MUNICIPAL BUILDING',stonew='The frieze, quoted in the National Register form',stars='2'),

N('morehead-city-historic-district','Morehead City historic district','Morehead City','nc','town','standing',34.72197,-76.71340,'area','public','walk','','1857–1952',
'The Atlantic and North Carolina Railroad and a land company laid out this town in 1857 where the rails met deep water. It filled slowly with fishermen, some of whom came with their houses from Shackleford Banks.',
look='The trains still run down the middle of the main street. Behind it are narrow lots and alleys that form an H in every block, full of "Morehead Specials", low cottages with a roof like a pyramid. St. Stephen\'s '
'A.M.E. Zion Church of 1904 is at 107 North 12th Street, and a storefront carries a plaque that says "Webb 1898".',
hook='A main street with a railroad down the middle.',
accn='Walk it from the public sidewalks. The History Museum of Carteret County is at 1008 Arendell Street, Tuesday to Saturday 10 a.m. to 4 p.m.',
links=[SF('CR0858'),NR('03000266')],
brick='some',stars='2'),

N('octagon-house-cedar-point-nc','Octagon House','Cedar Point','nc','house','standing',34.68644,-77.08643,'exact','view','drive','','1855–1859',
'Edward Hill read Orson Squire Fowler\'s book on the healthy, thrifty eight-sided house, and built one on his family\'s plantation, with shipwrights and enslaved workers. Some accounts say it was done in 1855, others in 1859. '
'It was given to the Masons in 1999, and it was restored between 2001 and 2004.',
look='Eight sides, two stories high, a porch all the way round, and wide corner posts bent to fit the angles. A cupola drops light down a stair that splits like a wishbone in the middle of the house, with six rooms to a floor.',
hook='A shipwright\'s eight-sided house by the White Oak River.',
accn='Private land beside land the town has bought for a park. It is not open; look from public ground, and do not go up to the house.',
links=[SURV,BA('2008/01/','Beaufort Artist, January 2008'),L('Coastal Review, Cedar Point park land','https://coastalreview.org/?p=33304')],
brick='?',stars='3'),

N('hadnots-creek-church-nc','Hadnot\'s Creek Primitive Baptist Church','Peletier','nc','worship','standing',34.76963,-77.08101,'exact','view','drive','','c.1815',
'The congregation was meeting by 1790 and put up this church about 1815. It has come down to us unpainted and unchanged.',
look='A tall box of bare weathered boards among pines at the edge of the Croatan National Forest, with its door in the south gable and a gallery inside. The county\'s survey says it has "an extraordinary presence that derives from its utter simplicity".',
hook='Two hundred years old, and bare wood still.',
accn='On Old Church Road near Peletier, a few steps from the pavement. Look from the road; no page read says when it is opened.',
links=[SURV],
brick='?',stars='3'),

N('straits-methodist-church-nc','Straits United Methodist Church','Straits','nc','worship','standing',34.73686,-76.55290,'exact','view','drive','','1891',
'When the Methodists of Straits built this church in 1891 they took down the old one, the Tabernacle of 1809, and used it again. Much of the frame is its heart pine, still showing the marks of the adze.',
look='A plain country church beside a wide old graveyard. The boards were covered with asbestos shingles in 1959.',
hook='A church of 1809 inside a church of 1891.',
accn='311 Straits Road, an active church. The graveyard can be seen from the road; no page read gave service times.',
links=[L('Straits Methodist Church history (PDF)','https://nccumc.org/history/wp-content/uploads/sites/14/Straits-UMC-History.pdf')],
brick='no',stars='2'),

N('clubfoot-harlow-canal-nc','Clubfoot and Harlow\'s Creek Canal','Harlowe','nc','canal','water',34.83647,-76.74906,'site','view','drive','','1766–1910',
'The state approved a canal here in 1766 and boats first went through on July 4, 1827. It joined two creeks so that New Bern could reach the sea at Beaufort. Hamilton Fulton, the state\'s engineer, planned it, and enslaved men dug most of its three miles by hand. '
'A wider canal took its trade in 1910.',
look='A straight, still, tree-shaded channel. It was dug about 26 feet wide and is now 70 to 80. The locks are gone, but a low boat can still go through from end to end.',
hook='Three miles, dug by hand.',
accn='Seen from the road where Ball Farm Road crosses it; Route 101 and Adams Creek Road cross it too. No public landing on it was found.',
links=[L('National Register form (PDF)','https://hpo.nc.gov/nr-nominations//cv1338-cr0565/open')],
brick='no',arch='Hamilton Fulton',archw='National Register form, as the engineer',stars='2'),

N('harbor-island-hunt-club-nc','Harbor Island Gun Club ruin','Off Cedar Island','nc','landmark','ruins',34.98785,-76.22211,'exact','boat','boat','','1887–1940s',
'Sportsmen, most of them from New York, formed the Harbor Island Gun Club in 1887 to shoot geese and brant. Lawrence Pike, who owned the island, built them a clubhouse out of what was there: tabby, a concrete of seashells, sand and mortar. A storm broke it in '
'1937, it was repaired, and the club lasted until the mid 1940s. The island did not. It once curved like a horseshoe round an anchorage, and less than half an acre is left.',
look='Broken shell walls on a speck of white sand, alone in open water where Core Sound meets Pamlico Sound. From above you can see fallen pieces of the building spread out under the water around it.',
hook='A clubhouse made of seashells, on an island that has nearly gone.',
accn='Reached only by your own boat, over shoal water off Cedar Island. The federal map of protected land shows the island as the Harbor Island Audubon Sanctuary, kept for birds. Look from the water: do not land, for the sake of the birds and because the walls are falling.',
links=[SF('CR0965','National Register form for a neighboring lodge, with its history (PDF)'),L('Down East tour, Cedar Island','https://www.downeasttour.com/cedar-island'),L('North Carolina Gazetteer','https://ncgazetteer.org/g6xtxn63swkcfmdsqvhc8.html')],
brick='?',builder='Lawrence Pike',archw='The history in the National Register form for the Salter-Battle Lodge',stars='4'),

# leads elsewhere in the state
N('old-gaston-county-courthouse-dallas-nc','Old Gaston County Courthouse','Dallas','nc','gov','standing',35.31600,-81.17655,'exact','view','drive','','1847–1875',
'Court first met here in 1847. On December 12, 1874 the building burned down to its walls. The county raised the walls about three feet and built the courthouse again inside them, ready about May 1875. In 1911 the county seat moved to Gastonia, and '
'Dallas kept its square and its courthouse.',
look='A small white temple in the middle of a tree-filled square. A double stair with a cast-iron rail climbs the front to round-arched doors, and a square tower with a low pyramid roof sits on top. The base is three rows of cut stone, and the walls are brick under '
'white stucco.',
hook='The county left, and the courthouse stayed.',
accn='131 North Gaston Street, in the public square. The town rents it out for events; look round the outside at any time.',
links=[L('National Register form, Dallas Historic District (PDF)','https://files.nc.gov/ncdcr/nr/GS0002.pdf'),L('Historical Marker Database','https://www.hmdb.org/m.asp?m=18577'),L('Town of Dallas, historical images','https://www.dallasnc.net/page/historical_images'),NR('73001344')],
brick='no',bcol='maybe',arch='A. B. Titman',archw='National Register form: Titman drew up the specifications for the rebuilding',stars='3'),

N('avery-county-jail-newland-nc','Avery County Jail','Newland','nc','jail','standing',36.08658,-81.92600,'exact','open','drive','','1913–1972',
'The county paid for this jail in 1912 and accepted it on May 23, 1913. It cost $7,350. Wheeler and Runge of Charlotte drew it, and no other jail to their design is known to be left. The sheriff\'s family lived in the front.',
look='Two stories in the shape of a T, with double walls of handmade brick under rough white stucco, and steel window bars set in a diamond pattern. At the back is the four-cell cage with its original locks, and one cell for solitary. It has been the county\'s museum since 1976.',
hook='The sheriff\'s family in front, the cage behind.',
accn='Avery County Historical Museum, 1829 Schultz Circle, beside the courthouse.',
links=[SF('AV0075'),L('Visit North Carolina, the museum','https://www.visitnc.com/listing/avery-county-historical-museum'),NR('99001494')],
brick='no',bcol='maybe',hours='April to December: Monday to Friday 10 a.m. to 3 p.m., Saturday 11 a.m. to 3 p.m.',arch='Wheeler & Runge',builder='R. C. Campbell',archw='National Register form',stars='3'),

N('old-brunswick-county-jail-southport-nc','Old Brunswick County Jail','Southport','nc','jail','standing',33.92120,-78.01587,'site','open','drive','','1904',
'The county took a low bid of $6,738 for this jail in 1904. The jailer lived in part of it. The jail scenes of the film Crimes of the Heart, with Sissy Spacek, were shot in it in 1986.',
look='A two-story brick block under a hipped roof, across from the Old Smithville Burying Ground. Upstairs are two cells, each with four bunks, and a runabout where the prisoners could walk. The Southport Historical Society has looked after it since 1984.',
hook='Bunks and bars upstairs, and a film credit.',
accn='At Nash and Rhett Streets. A gift of $5 is suggested.',
links=[L('Southport Historical Society, the jail','https://southporthistoricalsociety.org/programs/old-brunswick-county-jail-museum/')],
brick='?',hours='April to October: Wednesday and Saturday 12:30 to 3:30 p.m., and Friday from June to August; closed in winter',stars='2'),

N('camden-county-jail-nc','Camden County Jail','Camden','nc','jail','standing',36.32909,-76.17456,'exact','open','drive','','1910',
'A fire on March 8, 1910 pushed the county into building this. The contract was signed early in May, and the jail was ready early in June. The cells were made by the Stewart Jail Works of Cincinnati, whose nameplate is on every door, and a Baltimore firm put up the building for $6,250.',
look='A small, nearly square brick house of two stories, 29 feet by 24, with a high slate roof that comes to a point. The whole upstairs is one room with an iron cage in it: four cells of four bunks each, and levers outside that work the doors one at a time or all at once. It was a jail until the '
'1940s.',
hook='A whole iron cellblock in a house-sized room.',
accn='Camden County Heritage Museum, 117 Route 343 North, just south of the old courthouse.',
links=[SF('CM0006'),W('Camden County Jail'),L('Visit Elizabeth City, the museum','https://www.visitelizabethcity.com/camden-county-heritage-museum'),NR('84001950')],
brick='?',hours='Friday and Saturday 10 a.m. to 4 p.m.; other times by appointment',arch='Stewart Jail Works Co.',builder='Southern Jail Building Co.',archw='National Register form: Stewart designed it and made the ironwork',stars='3'),

N('halifax-clerks-office-nc','Halifax County Clerk\'s Office','Halifax','nc','gov','standing',36.33039,-77.58807,'exact','open','walk','','1832–1833',
'After the State Capitol burned, Halifax County put its papers somewhere that would not. This was one of the first fireproof record offices built in North Carolina. The National Register form dates the Capitol fire to 1832.',
look='A little brick building under the trees, now part of the Historic Halifax state site. One room is fitted up as a court official\'s office, and the other as a printer\'s shop with a press that works. The county\'s brick jail of about 1838 is on the same walk.',
hook='A brick strongbox for deeds.',
accn='Historic Halifax State Historic Site, 25 Saint David Street; free.',
links=[L('Historic Halifax, visit','https://historicsites.nc.gov/all-sites/historic-halifax'),L('Historic Halifax, history','https://historicsites.nc.gov/all-sites/historic-halifax/history'),L('National Register form, Halifax (PDF)','https://files.nc.gov/ncdcr/nr/HX0006.pdf')],
brick='?',hours='Tuesday to Saturday 9 a.m. to 5 p.m.',stars='2'),
]

PIN_NOTES={
'beaufort-historic-district-nc':'Pin is on Front Street near Turner Street, the middle of the old waterfront; the district runs along the shore both ways.',
'old-carteret-county-jail-beaufort-nc':'Pin is on the lawn of the Beaufort Historic Site, where half a dozen old buildings stand together; the aerial does not show which one is the jail, so ask at the welcome center.',
'old-burying-ground-beaufort-nc':'Pin is in the middle of the wooded block between Ann and Broad Streets, seen on the aerial picture.',
'jacob-henry-house-beaufort-nc':'Pin is at the street address; the roofs here stand close together, so go by the number.',
'gibbs-house-beaufort-nc':'Pin is on the white-roofed house behind the lawn at Front and Live Oak Streets, seen on the aerial picture.',
'st-pauls-episcopal-church-beaufort-nc':'Pin is on the church, as mapped, and its long dark roof shows on the aerial picture.',
'purvis-chapel-beaufort-nc':'Pin is on the gabled roof at 217 Craven Street, on the edge of the Old Burying Ground. Some maps put the name a street corner to the south, on the other Methodist church.',
'beaufort-depot-nc':'Pin is on the orange roof at Broad and Pollock Streets, seen on the aerial picture.',
'carteret-county-home-nc':'Pin is on the long green-roofed building beside the road, seen on the aerial picture.',
'cape-lookout-village-nc':'Pin is on the sand road among the houses, which show on the aerial picture.',
'cape-lookout-coast-guard-station-nc':'Pin is on the main building in its clearing, seen on the aerial picture.',
'cape-lookout-gun-battery-nc':'Pin is at the radar footings, from a position published by fort historians. The command tower stood about 170 yards west, now in the wash of the waves, and the beach moves, so take it as a place to start.',
'diamond-city-nc':'Pin is on the ridge named Diamond City Hills in the federal names file. The town spread around it, and part of the ground is gone.',
'wades-shore-cemetery-nc':'Pin is where a government map marks a cemetery at the west end of the island. Trees hide it on the aerial picture.',
'queen-annes-revenge-nc':'Pin is on the museum that keeps the ship\'s remains. The wreck itself is out at sea off Beaufort Inlet.',
'u-352-wreck-nc':'Pin is the position in the National Register listing; the wreck is under 110 feet of water.',
'hmt-bedfordshire-wreck-nc':'Pin is the position in the National Register listing; the wreck is under 105 feet of water.',
'webb-memorial-library-morehead-city':'Pin is on the library roof, seen on the aerial picture.',
'morehead-city-municipal-building':'Pin is on the building at South 8th and Evans Streets, seen on the aerial picture.',
'morehead-city-historic-district':'Pin is in the middle of the district, a block north of Arendell Street, the main street.',
'octagon-house-cedar-point-nc':'Pin is on the house, whose eight-sided roof is plain on the aerial picture.',
'hadnots-creek-church-nc':'Pin is on the small roof under the pines where the government map of 1984 marks the church.',
'straits-methodist-church-nc':'Pin is on the church roof beside the graveyard, seen on the aerial picture.',
'clubfoot-harlow-canal-nc':'Pin is on the canal at the Ball Farm Road bridge, seen on the aerial picture.',
'harbor-island-hunt-club-nc':'Pin is on the ruin, which shows on the aerial picture as a patch of broken walls and sand in open water.',
'old-gaston-county-courthouse-dallas-nc':'Pin is on the courthouse in the middle of the square, seen on the aerial picture.',
'avery-county-jail-newland-nc':'Pin is on the T-shaped roof at the museum\'s street address, just east of the courthouse.',
'old-brunswick-county-jail-southport-nc':'Pin is on the hipped roof at the corner of Nash and Rhett Streets; it was told by the corner the historical society gives, not by a map label.',
'camden-county-jail-nc':'Pin is on the small square building with a pointed roof across the parking lot from the old courthouse, which matches the size the National Register form gives.',
'halifax-clerks-office-nc':'Pin is on the building, as mapped, half under trees on the aerial picture.',
}
