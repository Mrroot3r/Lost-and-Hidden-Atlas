#!/usr/bin/env python3
# Reagan County, Texas (Big Lake, Best, Texon, Stiles), and old Texas jails and courthouse remains elsewhere that waited as leads,
# batch tx_sjmg, December 27, 2026. Sources: the Texas Historical Commission's atlas records, the Historical Marker Database, Texas
# Escapes, Tiny Texas Jails, Texas Standard, SAH Archipedia, Courthouses.co, Waymarking, Permian Basin Oil and Gas Magazine, the City
# of Big Lake, the Wilson County Historical Society, Shelby County Today and Wikipedia. Every pin was read off Esri aerial pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def THC(n,t='Texas Historical Commission record'): return L(t,'https://atlas.thc.texas.gov/Details/%d'%n)
def HM(n,t='Historical Marker Database'): return L(t,'https://www.hmdb.org/m.asp?m=%d'%n)
def SAH(n): return L('SAH Archipedia','https://sah-archipedia.org/node/%d'%n)
def TE(s,t='Texas Escapes'): return L(t,'https://texasescapes.com/'+s)
def TTJ(n): return L('Tiny Texas Jails','https://tinytexasjails.com/?p=%d'%n)
def WM(s): return L('Waymarking page','https://www.waymarking.com/waymarks/'+s)
def CO(n): return L('Courthouses.co','https://courthouses.co/?p=%d'%n)
def TTT(s): return L('Texas Time Travel','https://texastimetravel.com/'+s)
BL=TE('TOWNS/Big_Lake_Texas/Big_Lake_Texas.htm','Texas Escapes: Big Lake')
TX=TE('TOWNS/Texas_ghost_towns/Texon_Texas/Texon_Texas.htm','Texas Escapes: Texon')
def PB(n): return L('Permian Basin Oil and Gas Magazine','https://pboilandgasmagazine.com/?p=%d'%n)

BATCH={'key':'tx_sjmg','label':'Texas: Reagan County and old jails','added':'2026-12-27 04:03'}

PLACES=[
# ---------------------------------------------------------------- Reagan County
N('santa-rita-no-1-texon','Santa Rita No. 1 oil well','Texon','tx','industry','standing',31.22512,-101.69255,'exact','view','drive','','1923–1990',
'The first gusher of the Permian Basin. The crew under driller Carl Cromwell worked from August 1921 on empty University of Texas land, '
'174 feet north of the railroad, and the well was named for Santa Rita, patroness of the impossible. It blew in on May 28, 1923, at a '
'little over 3,050 feet, and its royalties helped make the university rich. The well was plugged in 1990 after 67 years.',
look='A steel derrick standing right beside the road, with a long low building joined to it and two plaques, one for the events and one for the '
'people. It is not the first rig: that went to the University of Texas campus in Austin, and Marathon Oil put up a steel derrick here in 1940. One travel page calls what stands now a replica.',
accn='On RM 1675 just off US 67, about 14 miles west of Big Lake. The rig stands inside a fence: look from the roadside. The state marker is on US 67, where the top of the derrick shows across the highway.',
links=[HM(118024),THC(5383004587),TX,TE('ClayCoppedge/Santa-Rita-No-1-and-the-Inevitable.htm','Texas Escapes on the well'),PB(5197)],
brick='no',bcol='none',stars='3'),

N('best-texas-jail','The jail at Best','Best','tx','jail','standing',31.22171,-101.62088,'exact','view','drive','','c.1924',
'The last building of an oil town that called itself the town with the best name and the worst reputation. Best sprang up in 1924 beside the '
'new oil field and had about 3,500 people a year later. In November 1926 a dance at its Santa Rita Hotel ended in a shooting that killed a deputy sheriff. '
'By 1945 fewer than 300 people were left, and the 2010 count found one.',
look='A square concrete box about 12 feet by 15, alone in thorn scrub. The walls are six inches of poured concrete full of small gravel. '
'The barred door is gone, a big hole is broken through the north wall, and there are graffiti inside. The jail has no recorded date; one writer thinks it was there by 1924. '
'Foundations of other buildings were photographed near it in 2018.',
accn='Southwest of US 67 about 10 miles west of Big Lake, south of the railroad tracks and some 45 yards east of the side road that crosses them. No source names the owner. Look from the road.',
links=[TTJ(789),L('Texas Standard, 2017','https://texasstandard.org/stories/best-texas-the-ghost-town-with-the-worst-reputation/'),TE('Jails/Best-Texas-Reagan-County-Jail.htm','Texas Escapes: the jail'),TE('TexasGhostTowns/Best-Texas.htm','Texas Escapes: the town'),W('Best, Texas')],
conf='mixed',
brick='no',bcol='none',stars='3'),

N('texon-company-town','Texon, oil company town','Texon','tx','town','traces',31.22263,-101.69135,'area','view','drive','','1924–1962',
'The first company town of the Permian Basin. Levi Smith of the Big Lake Oil Company laid it out in 1924 so that oil workers would bring their '
'families and stay. It had a hospital, a school, a theater, a church, a swimming pool, a golf course with oiled sand for greens, and a ballpark with a 500-seat '
'grandstand for its own team, the Texon Oilers. About 1,200 people lived here in the early 1930s. Marathon Oil bought the town in 1962 and stopped keeping it up.',
look='An empty grid of streets in the brush south of the railroad, with foundations and scraps. How much more there is depends on the source: Texas Escapes tells of '
'sidewalks, street signs and two or three wooden structures, while a Permian Basin magazine says that no '
'structures are left. The derrick of Santa Rita No. 1 is a few hundred yards away.',
accn='Along RM 1675, south of US 67. The state marker is on US 67 at RM 1675, and the state record calls the site private property. Stay on the public road.',
links=[THC(5383005440),TX,PB(7217),L('Permian Basin Oil and Gas Magazine: Company Town','https://pboilandgasmagazine.com/company-town/'),L('Ghosttowns.com','https://www.ghosttowns.com/states/tx/texon.html')],
conf='mixed',
brick='?',stars='2'),

N('stiles-calaboose-big-lake','Stiles calaboose and the Santa Rita replica','Big Lake','tx','jail','standing',31.20153,-101.45739,'exact','public','walk','','1903',
'Reagan County\'s first jail, a wooden box from the vanished county seat of Stiles. It was probably given up when the stone courthouse there was finished in 1911 '
'with a jail inside. It was moved to the county park at Big Lake to save it. Tiny Texas Jails dates it to 1903 and Texas Escapes to 1904.',
look='A hut about ten feet by nine, its walls made of boards laid flat and stacked with locked corners. It has a heavy door on steel hinges, two small barred windows and a '
'newer tin roof. A replica of the Santa Rita No. 1 oil rig stands in its own fence a few steps to the west.',
accn='In Reagan County Park, on the north side of East 12th Street near Montana Avenue. A chain-link fence was round the jail with its gate locked when it was described, so look from outside.',
links=[TTJ(789),BL,L('Texas Trails: Big Lake','https://www.lnstar.com/mall/txtrails/biglake.htm')],
conf='mixed',
brick='no',bcol='none',stars='3'),

N('big-lake-orient-depot','Big Lake railroad depot','Big Lake','tx','rail','standing',31.20513,-101.45609,'exact','public','walk','','1911',
'The depot that made the town. The Kansas City, Mexico and Orient Railroad passed Stiles by, and Big Lake was laid out along its tracks in 1911. '
'This wooden station for passengers and freight was built the same year and later served the Santa Fe.',
look='A wooden depot under a green hipped roof at the far north end of the county park. It was moved here from the tracks and is used as a meeting hall. '
'The state marker for the city of Big Lake is beside it.',
accn='In Reagan County Park, about 0.3 mile north of East 12th Street on the park road. Free to look at from outside. Interior not checked.',
links=[L('Waymarking page','https://www.waymarking.com/waymarks/WMRJXP_Kansas_City_Mexico_and_Orient_Depot_Big_Lake_TX'),HM(136338)],
brick='no',bcol='none',stars='2'),

N('hickman-museum-big-lake','Hickman Museum','Big Lake','tx','house','standing',31.19634,-101.46199,'site','open','walk','','1937',
'A rock house of 1937 that is now the town\'s library and museum. It keeps things from Texon, Big Lake and the county\'s ranches and oil fields.',
look='A stone house on a corner lot. Inside are oil boom exhibits, among them a working scale model of the Santa Rita No. 1 rig.',
accn='609 North Main Avenue. The city\'s page says that entry is free. Texas Escapes says tours are by appointment only, so phone first.',
hours='Wednesday to Friday 10 a.m. to 6 p.m.',
links=[L('City of Big Lake: community links','https://sites.google.com/cityofbiglaketx.org/cityofbiglaketx/community-links'),TTT('cities/big-lake/'),BL],
conf='mixed',
brick='no',bcol='none',stars='2'),

N('stiles-cemetery-reagan-county','Stiles Cemetery','Stiles','tx','burial','standing',31.39604,-101.57053,'exact','public','walk','cemeteries','c.1903',
'The burying ground of a county seat that is now a ghost town. It was begun about 1903 on the land of the first settlers, G. W. and Lizzie Stiles, and deeded to the county in 1920. '
'The state marker tells of cowboys killed on the range, a veteran of the Spanish-American War, and people who died of shootings, rattlesnake bites and an epidemic of dysentery.',
look='A fenced square of bare ground with a sign and gate, a few trees, a small shelter and rows of graves, several of them children\'s. The burned stone shell of the Stiles courthouse is less than a mile to the north.',
accn='Turn off State Highway 137 at the state marker and go one mile west on Stiles Cemetery Road. The ground was deeded to the county in 1920.',
links=[TE('Cemeteries/Stiles-Cemetery-Reagan-County-TX.htm','Texas Escapes'),HM(136340),W('Stiles, Texas')],
brick='no',bcol='none',stars='2'),

# ---------------------------------------------------------------- Old jails and courthouse remains elsewhere in Texas
N('old-stonewall-county-courthouse-rayner','Old Stonewall County Courthouse at Rayner','Rayner','tx','gov','standing',33.11818,-100.09207,'exact','view','drive','','1888–1891',
'A stone courthouse standing by itself in ranch country, all that is left of the town of Rayner. The county seat moved to Aspermont in 1898, the town died, and '
'the courthouse became a ranch house. The state marker says 1888; Courthouses.co and a caption on Texas Escapes say 1891.',
look='Two tall stories of pale rough stone under a stepped red hipped roof, with a porch on stone piers. Courthouses.co calls it Romanesque. It can be made out from US 380.',
accn='About 0.3 mile south of US 380, some 7.5 miles east of Aspermont. A private home at the end of its own drive: look from the highway only. The state record says that the marker beside it is on private land too.',
links=[THC(5433004926),TE('TexasGhostTowns/RaynerTexas/RaynerTx.htm'),CO(35923),L('Ghosttowns.com','https://ghosttowns.com/states/tx/rayner.html'),L('Roadtrippers, with notes on the view','https://maps.roadtrippers.com/us/rayner-tx/points-of-interest/rayner-ghost-town')],
conf='mixed',
arch='Martin, Byrne and Johnston',archw='Courthouses.co names Martin, Byrne and Johnston as architect. Texas Escapes says a book on Texas courthouses credits them, and that the state credits the town\'s founder, W. E. Rayner.',
brick='no',bcol='none',stars='3'),

N('wilson-county-jail-floresville','Wilson County Jailhouse Museum','Floresville','tx','jail','standing',29.13375,-98.15731,'exact','open','walk','','1887',
'The county jail and sheriff\'s home from 1887 to 1974, designed by James Riely Gordon. The cellblocks came from the '
'Pauly company of St. Louis and held 32 prisoners when full. The trap door for hangings did not work properly and was used only once.',
look='A plain two-story cube of white brick and stucco on the courthouse square. It once had gables, battlements and a front gallery, which federal relief workers took off in 1936 along with the chimneys. '
'Inside are the old cells upstairs and the sheriff\'s rooms below. It reopened in 2023 after repairs.',
accn='1140 C Street, northeast corner of the square. The Wilson County Historical Society runs it. Tours are free, with donations welcome.',
hours='Second and fourth Saturday of each month, 10 a.m. to 3 p.m.',
links=[L('Wilson County Historical Society','https://www.wilsoncountyhistory.org/jailhouse-museum'),W('Wilson County Courthouse and Jail')],
arch='James Riely Gordon',builder='B. R. Reid',archw='The Wilson County Historical Society names Gordon as architect and B. R. Reid as contractor, for $14,000. Wikipedia spells the contractor B. B. Reid.',
brick='no',bcol='buff',stars='3'),

N('old-shelby-county-jail-center','Old Shelby County Jail','Center','tx','jail','standing',31.79534,-94.18143,'exact','view','walk','','1885',
'A small brick jail made to match the castle-like courthouse beside it, which was rare in Texas. The Irish-born builder and brickmaker John Joseph Emmett Gibson designed both.',
look='Two stories of red brick with raised gable ends and chimneys, on the northwest corner of the courthouse lawn. The Shelby County Chamber of Commerce has its office in it.',
accn='100 Courthouse Square. Look from the lawn and sidewalks. The chamber\'s office hours were not checked, nor what of the jail is left inside.',
links=[SAH(84015),TTT('directory/historic-shelby-county-jail'),TE('TOWNS/Center/Center.htm')],
arch='John Joseph Emmett Gibson',archw='SAH Archipedia names J. J. E. Gibson for the jail of 1885.',
brick='yes',bcol='red',stars='3'),

N('san-augustine-1919-jail','1919 San Augustine County Jail','San Augustine','tx','jail','standing',31.53002,-94.11101,'exact','open','walk','','1919',
'The county jail for 80 years, built between April and October 1919. The cells were taken from the jail of 1882: the state marker says teams of horses pulled the bars out of its brick walls. '
'The state refused to certify it for prisoners in 2000. Townspeople raised $225,000, had a coat of cement stripped off the brick, and opened it as a museum in 2017.',
look='Two stories of red brick with buff brick trim and barred windows, tight against the courthouse. Inside are the old cells, a law enforcement museum with the shotgun that killed a sheriff in 1900, and a library of rare Texas books.',
accn='100 West Columbia Street, on the east side of the courthouse facing Harrison Street. Docents give guided tours. No page that was read gives the days, so ask before a trip.',
hours='?',
links=[THC(5507018848),L('Shelby County Today: the jail museum','https://scttx.com/node/33054'),TTT('directory/1919-san-augustine-county-jail-museum/'),L('The restoration appeal, with the building\'s history','https://www.gofundme.com/f/restorethe1919jail')],
brick='yes',bcol='red',stars='3'),

N('old-sterling-county-jail','Old Sterling County Jail','Sterling City','tx','jail','standing',31.83581,-100.98815,'exact','view','walk','','1912',
'A stone jail built in 1912 by the Southern Structural Steel Company, 21 years after the county was organized. The sheriff lived downstairs, under seven cells.',
look='A two-story block of local limestone beside the courthouse, with an addition of the 1960s at the back.',
accn='At the southwest corner of the courthouse grounds. A page of 2013 says the county uses it as its emergency operations center. Look from the grounds.',
links=[THC(5431005114),L('Waymarking page','https://waymarking.com/waymarks/wmJM3B_Old_Sterling_County_Jail_Sterling_City_TX'),TE('Jails/Sterling-County-Jail-Sterling-City-Texas.htm')],
builder='Southern Structural Steel Company',archw='The state marker names Southern Structural Steel Co. as builder. No architect is named.',
brick='no',bcol='none',stars='2'),

N('old-presidio-county-jail-marfa','Old Presidio County Jail','Marfa','tx','jail','standing',30.31386,-104.02129,'site','view','walk','','1886',
'The jail across the street from Marfa\'s pink courthouse. SAH Archipedia says Alfred Giles was given the jail to design after he lost the courthouse to James H. Britton; other sources give Giles the courthouse as well. '
'It held prisoners until 1985. SAH Archipedia dates it to 1886 and Courthouses.co to 1885.',
look='Two stories of buff stucco with a white battlemented cornice, an entrance porch on cast-iron columns and corner projections that echo the roofs of the courthouse.',
accn='340 North Highland Avenue. On the east side of the street, across from the courthouse. Look from the street. Its present use was not checked.',
links=[L('SAH Archipedia','https://archipediavm.upress.virginia.edu/buildings/TX-02-FV20'),HM(60809,'Historical Marker Database, with a photo'),CO(36337)],
conf='mixed',
arch='Alfred Giles',archw='SAH Archipedia names Alfred Giles for the jail.',
brick='no',bcol='maybe',stars='3'),

N('old-wheeler-county-jail-1909','Old Wheeler County Jail (1909)','Wheeler','tx','jail','standing',35.44427,-100.27244,'exact','view','walk','','1909',
'The jail Wheeler built when the county seat came over from Mobeetie. The state marker says it was made of concrete and steel, was used for 20 years, and lost only one prisoner.',
look='A small block with projecting corners at the southeast corner of the courthouse square.',
accn='115 East Texas Street. The marker of 1965 says it held a library, a museum and county offices; what is in it now was not checked. Look from the sidewalk.',
links=[THC(5483005780),HM(93681),TE('TexasPanhandleTowns/Wheeler-Texas.htm'),CO(35711)],
brick='no',bcol='none',stars='2'),

N('old-palo-pinto-county-jail','Old Jail Museum','Palo Pinto','tx','jail','standing',32.76603,-98.29852,'exact','open','walk','','1880',
'A sandstone jail finished in 1880 to replace one of logs. The county had its offices on the first floor until the new courthouse was ready, and then the jailer\'s family lived there under the cells. '
'A steel trap door for hangings went in in 1907 and was never used. The last prisoners left in 1941, and the county historical association bought the building in 1968.',
look='A square two-story block of brown sandstone with walls about 32 inches thick, cut-stone arches and bars three deep on the upper windows. There are iron cages on the second floor. '
'The grounds hold log cabins, an old strap-iron cage moved here from Albany, Texas, and a tiny cell that was hauled by wagon to move prisoners.',
accn='At 5th Avenue and Elm Street, one block south of the courthouse square. The state\'s museum listing of August 2021 gave Thursday to Saturday, 10 a.m. to 3 p.m., March through December. Check before a trip: 940-328-4068.',
hours='?',
links=[THC(5363003716),THC(4200000320,'Texas Historical Commission museum listing'),L('Waymarking page','https://www.waymarking.com/waymarks/WM10F1X_Palo_Pinto_County_Jail_Palo_Pinto_TX'),TTJ(1161),TE('Jails/Palo-Pinto-County-Jail-Texas.htm')],
builder='Martin, Byrne and Johnston',archw='The state marker: contractors Martin, Byrne and Johnston of Comanche. The National Register record lists the same firm as architect.',
brick='no',bcol='none',stars='3'),

N('young-county-1884-courthouse-arch-graham','Archway of the 1884 Young County Courthouse','Graham','tx','gov','ruins',33.10627,-98.59002,'site','public','walk','','1884',
'One sandstone arch left standing on the lawn when the rest of a courthouse was pulled down in 1932. It was the entrance to the east hall. Irish workers quarried the stone east of Graham, and '
'the Swedish-born N. J. Rosenquist was the chief stonemason. Fire marshal A. A. Morrison led the effort to keep it when the streets were rebuilt in 1936.',
look='A free-standing doorway of native sandstone on the east side of the present courthouse, with the state marker under it.',
accn='Courthouse Square, on the Elm Street (State Highway 16) side. The arch stands on the county\'s open courthouse lawn.',
links=[THC(5503004899),CO(35263),WM('wmAR52_Young_County_Courthouse_Graham_Texas')],
apart='young-county-courthouse-graham-tx: that is the courthouse of 1932; this is the arch left from the one before it, standing apart on the lawn',builder='N. J. Rosenquist',archw='The state marker names N. J. Rosenquist as chief stonemason; Courthouses.co says he built the courthouse. No architect is named.',
brick='no',bcol='none',stars='3'),
]

PIN_NOTES={
 'santa-rita-no-1-texon':'On the derrick, which shows with its shadow and the engine house beside RM 1675. It fits the written position, 174 feet north of the railroad.',
 'best-texas-jail':'On a small square block with a shadow in the scrub, the only one in the townsite. It fits the written account: south of the tracks and east of the side road that crosses them.',
 'texon-company-town':'On the crossing of old streets in the empty grid south of the railroad. The town spread over the ground around it.',
 'stiles-calaboose-big-lake':'On a small hut on a pale pad beside the fenced rig replica, on the north side of East 12th Street. Which hut is the jail was told from the written account, not from a close picture.',
 'big-lake-orient-depot':'On the green hipped roof at the north end of the park, next to the position of the city\'s marker.',
 'hickman-museum-big-lake':'On the house at the corner lot of 609 North Main Avenue, from the address.',
 'stiles-cemetery-reagan-county':'On the fenced cemetery, where the graves show. The state marker is on the highway a mile to the east.',
 'old-stonewall-county-courthouse-rayner':'On the stepped red hipped roof at the end of the drive south of US 380.',
 'wilson-county-jail-floresville':'On the small red hipped roof on the north side of the square.',
 'old-shelby-county-jail-center':'On the small gabled roof north of the courthouse.',
 'san-augustine-1919-jail':'On the small flat roof at the southeast corner of the courthouse.',
 'old-sterling-county-jail':'On the small square roof southwest of the courthouse.',
 'old-presidio-county-jail-marfa':'On the building at the north end of the block across from the courthouse, from the address and the written account. The two street numbers on that block are not told apart for certain.',
 'old-wheeler-county-jail-1909':'On the small square roof with projecting corners at the southeast corner of the courthouse square.',
 'old-palo-pinto-county-jail':'On the square roof at the corner of 5th Avenue and Elm Street, where the Waymarking position falls.',
 'young-county-1884-courthouse-arch-graham':'On the lawn east of the courthouse, at the foot of a long narrow shadow taken to be the arch. The arch itself is too thin to see from above.',
}
