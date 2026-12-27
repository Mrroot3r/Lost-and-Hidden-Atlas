#!/usr/bin/env python3
# Campbell County, Kentucky (Newport, Bellevue, Dayton, Fort Thomas, Southgate, Wilder, Melbourne, Camp Springs), batch ky_jfbz,
# December 27, 2026, with eight courthouses, jails and offices elsewhere in Kentucky left over from the courthouse work. Sources:
# National Register forms (Park Service), the City of Fort Thomas, the National Cemetery Administration, Courthouses.co,
# Wikipedia, the Kentucky Historical Society, Eastern Kentucky University, WVXU, WCPO, the Northern Kentucky Tribune,
# LINK nky, Civil War News, Clio, the Historical Marker Database and the pages of the places themselves. Every pin was looked
# at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(i,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+i)
def CO(n): return L('Courthouses.co','https://courthouses.co/?p=%d'%n)

BATCH={'key':'ky_jfbz','label':'Kentucky: Campbell County','added':'2026-12-27 05:33'}

PLACES=[
N('fort-thomas-water-tower','Fort Thomas water tower','Fort Thomas','ky','water','standing',39.06760,-84.44692,'exact','public','drive','','1890–1892',
'A water tower dressed as a castle, at the gate of the army post that replaced Newport Barracks. The walls stand round a metal standpipe '
'that held 100,000 gallons for the post. The Cincinnati engineer Patrick Rooney designed it and Henry Schriver built it for $10,995. '
'The city says 1890; the National Register form says 1890 to 1892.',
look='A square stone shaft 102 feet high, wider at the foot, with narrow slits and a battlemented top that juts out on stone brackets. In front stand two '
'Spanish cannon captured in Cuba, cast in Barcelona in 1768 and 1769. A big bronze plaque by Clement Barnhorn honors the Sixth Infantry.',
accn='At South Fort Thomas Avenue and Pearson Street, at the entrance to Tower Park, a city park. Free to walk up to. Whether the inside ever opens was not checked.',
links=[NR('aedff2c9-8ee2-47d3-b8ca-1c4345c23058','National Register form, Fort Thomas Military Reservation (PDF)'),L('City of Fort Thomas, Tower Park','https://ftthomas.org/recreation-2/parkssheltersfields/tower-park/'),L('Campbell County history pages, Fort Thomas','https://www.usgenwebsites.org/KYCampbell/fthomashistory.htm')],
conf='mixed',th=[39.06773,-84.44625],thn='Lot on Pearson Street, beside the tower',
arch='Patrick Rooney',builder='Henry Schriver',archw='The National Register form names Patrick Rooney, civil engineer of Cincinnati, as designer and Henry Schriver as builder.',
brick='no',stars='4'),

N('fort-thomas-army-post','Fort Thomas army post','Fort Thomas','ky','fort','standing',39.06807,-84.44445,'site','public','walk','','1887–1896',
'The army post on the bluff that took over from Newport Barracks. Congress voted the money in 1887, and the post was dedicated in June 1890 and named for '
'General George H. Thomas. The city says about 80,000 people were inducted into the forces here before it closed in 1964. The city took over much of it in the '
'early 1970s and made it Tower Park.',
look='The pin is on the mess hall of 1888 to 1892: one great brick room 150 feet long under a slate roof, with round-arched windows and a pressed tin '
'ceiling. A short walk southwest is the drill hall of 1896, with a portcullis pattern over its arched doors. Brick officers\' houses with towers, oriels and '
'clipped gables curl round Alexander Circle; numbers 1, 6 and 7 are the showiest.',
accn='Tower Park is open ground run by the city, with trails and parking. The mess hall is rented for events and the drill hall is a recreation center. '
'The houses on Alexander Circle, Greene Street and Pearson Street are private homes: look from the sidewalk. A small military and community museum stands in the '
'park; the city\'s page gives no hours for it, so check before you go.',
links=[NR('aedff2c9-8ee2-47d3-b8ca-1c4345c23058','National Register form, Fort Thomas Military Reservation (PDF)'),NR('10e77e92-6581-4428-af7a-38cb276d663e','National Register form, the mess hall (PDF)'),
L('City of Fort Thomas, the mess hall','https://ftthomas.org/recreation-2/facilities/mess-hall/'),L('Advisory Council on Historic Preservation','https://www.achp.gov/node/8998')],
conf='',th=[39.06811,-84.44387],thn='Lot beside the mess hall',
builder='Henry Schriver',archw='The National Register form says the post was mostly built by the local contractor Henry Schriver.',
brick='?',stars='3'),

N('shaler-battery-evergreen-cemetery','Shaler Battery, Evergreen Cemetery','Southgate','ky','fort','ruins',39.06566,-84.47304,'exact','public','drive','','1861–1863',
'A Union gun battery on a hilltop, one of the ring of earthworks thrown up to keep Confederate troops out of Cincinnati. It held twelve guns and never fired one in anger. '
'It was named for Dr. Nathaniel Shaler, whose vineyard covered the hill, and Cincinnati\'s Black Brigade is said to have built it in 1862. The cemetery, begun in the 1840s, grew round it.',
look='A red-roofed bandstand sits where the powder magazine was. Round it are the larger earthwork, part of an earth ramp and small drainage '
'ditches. Elsewhere in the cemetery is a walled soldiers\' lot with an old howitzer at each corner, and the grave of William Horsfall, a drummer boy who earned the '
'Medal of Honor at 15.',
accn='Evergreen Cemetery, 25 Alexandria Pike. The National Cemetery Administration, which keeps the soldiers\' lot, says it is open daily from sunrise to sunset. '
'You can drive the cemetery roads. This is a working cemetery: keep off the graves and leave the earthworks as they are.',
links=[W('Shaler Battery'),W('Evergreen Cemetery (Southgate, Kentucky)'),L('Civil War News, May 2023','https://civilwarnews.com/issues/2023/may/evergreen-cemetery-southgate-ky-a-civil-war-site-worth-visiting/'),
L('National Cemetery Administration','https://www.cem.va.gov/cems/lots/evergreen.asp')],
conf='',brick='no',stars='3'),

N('purple-people-bridge-newport','Purple People Bridge','Newport','ky','rail','standing',39.09636,-84.49599,'site','public','walk','','1868–1872; 1896–1897',
'The first railroad bridge over the Ohio at Cincinnati opened here in April 1872. The trusses you see were put up between August 1896 and February 1897 on the old piers, '
'widened by half. Trains stopped in the 1980s and cars in 2001. It reopened as a footbridge in 2003, painted purple.',
look='Long purple steel trusses, about half a mile of them. The upstream halves of the limestone piers are the originals of 1872. A plaque over the south portal names the company '
'and the chief engineer, M. J. Becker.',
accn='Free for walkers and bicycles, from Newport on the Levee or from the Cincinnati bank. The City of Newport took it over in 2025. Stone fell from a pier in 2024; after repairs the bridge '
'reopened on June 3, 2026.',
links=[NR('6f646e15-33e8-429e-966c-dbfd2b1f0145'),W('Purple People Bridge'),L('WVXU, June 2026','https://www.wvxu.org/local-news/2026-06-03/purple-people-bridge-reopens-to-bikes-joggers-walkers-and-pets-after-repairs')],
conf='',arch='M. J. Becker; Jacob Linville',builder='Edge Moor Bridge Company; Jutte and Foley',
archw='The National Register form: first bridge designed by Jacob Linville; present trusses under chief engineer M. J. Becker, steel by the Edge Moor Bridge Company, masonry by Jutte and Foley.',
stone='NEWPORT & CINCINNATI BRIDGE COMPANY. 1896. M.J. BECKER CHIEF ENGINEER.',stonew='The National Register form quotes the plaque on the south portal.',
brick='no',stars='3'),

N('camp-springs-stone-houses','Camp Springs German stone houses','Camp Springs','ky','town','standing',38.99727,-84.36301,'area','view','drive','','c.1850–1880',
'German families from the Rhine wine country settled Four Mile Creek around 1850, planted vines and built in the local limestone. Much of what they built still '
'stands along Four Mile Road, and more than a dozen of the houses and farms went on the National Register together in 1983.',
look='The pin is at Blau\'s Four Mile House, a stone tavern of about 1850 to 1870 backed into the hill beside the road. To the south, by the turn for St. Joseph\'s, is the big stone '
'Reitman house, once the Four and Twelve Mile Hotel, almost on the pavement, with a round stone smokehouse across the road. To the north is Peter Kort\'s stone '
'store of 1880. The form calls the round German smokehouses here the only recorded group in Kentucky.',
accn='See them from Four Mile Road (Route 547). All are private houses and farms, so stay on the road; it is narrow, with little shoulder. The tavern at the south end is the one place to stop.',
links=[NR('21c8b5e1-7faf-4330-8a78-5c930c0ac89d','National Register form, Blau\'s Four Mile House (PDF)'),NR('1c9badd5-fd1c-4f2a-87fb-8e411338e090','National Register form, Reitman\'s St. Joseph House (PDF)'),
NR('c4264f18-42a8-4f61-841d-9eb1c3db3083','National Register form, Kort Grocery (PDF)'),W('Camp Springs, Kentucky'),L('Camp Springs history','https://www.campsprings.com/history')],
conf='',brick='no',stars='3'),

N('camp-springs-house','Camp Springs House','Camp Springs','ky','tavern','standing',39.00698,-84.36651,'exact','view','drive','','c.1860–1870',
'A big stone tavern and home that William Uthe, a Prussian innkeeper and blacksmith, had built beside the Four Mile Pike. It was later a post office and stage stop as well. The '
'ground floor was still a tavern when it was surveyed in 1979.',
look='Three and a half stories of rough limestone under a metal roof, with tooled cornerstones and low arches over the windows. A stone kitchen is joined to '
'the back, with a vaulted cellar under its porch. A large dance hall once filled the north side of the ground floor.',
accn='On the east side of Four Mile Road, right beside the pavement. Look from the road. What the building is used for now was not confirmed; it is not the brick Camp Springs Tavern a mile south.',
links=[NR('672019e1-d1c1-455b-afec-2566254dc500'),W('Camp Springs House')],
conf='',brick='no',stars='3'),

N('st-joseph-camp-springs','St. Joseph\'s Church','Camp Springs','ky','worship','standing',38.99409,-84.36159,'exact','open','drive','','1864–1865',
'The brick church of the first country Catholic parish in Campbell County, on a hill over the German farms of Four Mile Creek. The parish began in the 1850s; '
'the bricks for this church were burned on a farm nearby. The date plate over the door is in German.',
look='A plain, low-gabled brick church with a belfry, showy inside: carved altarpieces, stained glass given between 1910 and 1912, and murals by Leon Lippert, a student of '
'Frank Duveneck. The old parish cemetery is on the slope to the north.',
accn='6833 Four Mile Road, up the hill from Stonehouse Road. An active parish of the Diocese of Covington. The grounds and cemetery can be seen any day; no current Mass schedule from the parish was read.',
links=[NR('d9e33632-3bab-44db-90c7-d42d692f5fbe'),W('St. Joseph Catholic Church (Camp Springs, Kentucky)')],
conf='',hours='?',th=[38.99396,-84.36116],thn='Church parking lot',brick='?',stars='3'),

N('camp-springs-tavern-kremer-house','Camp Springs Tavern (Matthias Kremer House)','Camp Springs','ky','tavern','standing',38.99303,-84.36278,'exact','open','drive','','1865; 1880s',
'Matthias Kremer, a Prussian shoemaker and grape grower, built this house in 1865 with bricks made in the field across the street. A tavern wing was added in the '
'1880s, and the Neltner family, who farm across the road, bought and restored it in 2016.',
look='A small brick house at the road junction, with star-shaped iron anchors in the walls. The front carries a painted fox and hens; a 17-foot portrait of a '
'local musician covers part of the patio side.',
accn='7009 Stonehouse Road, at Four Mile Road. A working tavern with food trucks and music. Its days change, so check with the tavern before you drive out.',
links=[NR('57ed3803-d4d5-48d6-9b5e-95b0750bc185'),L('Neltner Small Batch, the tavern','https://www.neltnersmallbatch.com/the-place/'),
L('WCPO, August 2020','https://www.wcpo.com/entertainment/local-a-e/murals-at-melbournes-camp-springs-tavern-remind-passersby-that-life-is-good')],
conf='',hours='?',brick='?',stars='2'),

N('st-johns-lutheran-cemetery-camp-springs','St. John\'s Lutheran Cemetery','Camp Springs','ky','burial','standing',39.01436,-84.38256,'exact','public','drive','','c.1847–',
'The burying ground of the German Lutherans of Tug Fork and Four Mile Creek, used from about 1847. Their stone church of 1866 beside it was pulled down in 1961.',
look='About 275 graves on a small knoll. The one to find is a tombstone carved as a tree trunk by John Wittman, the Camp Springs blacksmith who died in 1884, hung with a squirrel, '
'a dove, an anchor and chain links. Local tradition says it took three horses to move it here.',
accn='Lower Tug Fork Road, beside the present St. John\'s Lutheran Church. Church ground: visit quietly in daylight and do not rub or lean on the stones.',
links=[NR('a83baa7e-2778-4886-b86e-0d425ff2e910')],
conf='',brick='no',stars='2'),

N('st-anne-convent-melbourne','St. Anne Convent','Melbourne','ky','inst','standing',39.02987,-84.37952,'exact','ask','drive','','1919',
'The provincial house of the Sisters of Divine Providence, built in 1919. Filmgoers know it as Wallbrook, the hospital in Rain Man (1988). The Diocese of Covington '
'announced in 2012 that it was buying the convent and its retreat center.',
look='A long, tall institutional block facing a loop drive, reached by a straight avenue across open fields. The old oaks of the avenue seen in the film were cut and new ones planted in 2008.',
accn='1000 St. Anne Drive. Private religious property, used for retreats and as a home for the sisters. Ask before going up the drive for a look, and do not go inside uninvited.',
links=[W('St. Anne Convent')],
conf='',brick='?',stars='3'),

N('st-john-the-baptist-johns-hill','St. John the Baptist Church, John\'s Hill','Wilder','ky','worship','standing',39.04679,-84.48523,'exact','view','drive','','1858',
'A stone church put up by German Catholic farmers to replace a log one of 1847. Lightning struck and burned the log church during the parish picnic on the feast of St. John in '
'1857. The National Register form calls this the best preserved of the county\'s first German churches.',
look='Two stories of coursed rubble stone, seven windows long, raised on a basement, with a wooden bell tower over the front door. A brick wing was added behind '
'in the 20th century, and the sanctuary was modernized in 1941.',
accn='1307 John\'s Hill Road, right beside the road. A parish church: look from the road and the churchyard. Mass times were not checked.',
links=[NR('41d07bf8-f05f-4570-b506-af31740e5227'),W('St. John the Baptist Roman Catholic Church (Wilder, Kentucky)'),L('Historical Marker Database','https://www.hmdb.org/m.asp?m=175137')],
conf='',brick='no',stars='2'),

N('st-pauls-episcopal-newport','St. Paul\'s Episcopal Church','Newport','ky','worship','standing',39.09280,-84.49726,'exact','view','walk','','1871',
'A stone Gothic church on the courthouse square, designed by J. R. Neff for a congregation founded in 1844.',
look='Rough-faced stone with stepped buttresses, pointed windows in pairs and a side tower that holds the entrance. The form describes dark paneling, open scissor '
'trusses and stained glass inside.',
accn='15 Court Place, facing the side of the Newport courthouse. Look from the street. Service times were not checked.',
links=[NR('abbfd43f-a050-467e-b1da-e7ecc717c9ab')],
conf='',arch='J. R. Neff',archw='The National Register form: designed by J. R. Neff and built in 1871.',
brick='no',stars='2'),

N('salem-methodist-stained-glass-theatre-newport','Salem Methodist Church (Stained Glass Theatre)','Newport','ky','worship','standing',39.08839,-84.49303,'exact','view','walk','','1882–1883',
'The church of Newport\'s German Methodists, by the Cincinnati architect Samuel Hannaford, who also designed the pastor\'s house next door. The National Register form calls it his only surviving church in the Gothic style. '
'A tornado took the steeple in 1986, and the Footlighters, a theater company, bought the damaged building and turned it into a playhouse.',
look='Patterned masonry in the busy Victorian Gothic manner, with large art glass windows, a gilt 1882 over the door and an old iron fence. The tower stops short where the steeple was.',
accn='802 York Street, at West 8th Street. Look from the sidewalk, or see the inside by buying a ticket to a show.',
links=[NR('9764e6da-3cbf-419f-b7f5-ff803fd2af65'),L('ArtsWave Guide','https://guide.artswave.org/print/venue/3663/'),L('Cincinnati Cares, the Footlighters','https://cincinnaticares.org/listing-item/footlighters')],
conf='',arch='Samuel Hannaford',archw='The National Register form names Samuel Hannaford as architect of the church and the parsonage.',
brick='?',stars='3'),

N('southgate-house-newport','Southgate House (Thompson House)','Newport','ky','mansion','standing',39.09356,-84.49619,'exact','view','walk','','1812; 1814–1821',
'Richard Southgate, a lawyer and early landowner in Newport, built this house, and tradition says British prisoners of the War of 1812 did some of the work. John T. Thompson, inventor of the '
'Thompson submachine gun, was born here. The Knights of Columbus bought it in 1914, and from 1976 it was a music hall. Sources give 1812 or 1814 to 1821 for the first building.',
look='An early brick house laid in Flemish bond, wearing a late Victorian hat: a mansard story with a ballroom, colored slates and a four-story entrance tower.',
accn='24 East Third Street, across from Newport on the Levee. It was for sale and not in use as a music hall in January 2026, so look from the sidewalk. Shows called Southgate House Revival are in another building, on East 6th Street.',
links=[NR('112dff64-95ff-478e-86a8-d19e1dc787fc'),L('Northern Kentucky Tribune, January 2026','https://nkytribune.com/2026/01/newports-thompson-house-is-for-sale-has-rich-history-of-lincoln-tommy-guns-ghosts-music')],
conf='mixed',brick='?',stars='3'),

N('taylor-mansion-newport','Taylor Mansion (Bellevue)','Newport','ky','mansion','standing',39.09645,-84.49228,'exact','view','walk','','c.1845; c.1890',
'The home of General James Taylor, who laid out Newport in 1795. It is the third house on the spot; the second burned in 1842. About 1890 '
'the family turned the front round to Third Street and rebuilt much of the outside as the estate was sold off in lots. Forms for the house and its district give the mid-1840s and about 1837.',
look='A big square house of stuccoed brick with raised corner blocks, on a rise behind smaller houses. Inside, the form describes a sweeping half-spiral stair, rich plaster ceilings and the Taylor arms in amber glass.',
accn='335 East Third Street, in the East Row district. Private, let for weddings and events: look from the sidewalk.',
links=[NR('bf5187cf-0719-4b58-8d7a-906764b68491'),NR('65ba82dc-f5b6-4f60-9a1c-8f448fe44a4a','National Register form, Mansion Hill district (PDF)')],
conf='mixed',brick='no',stars='2'),

N('wiedemann-house-newport','Charles Wiedemann House','Newport','ky','mansion','standing',39.08880,-84.48245,'exact','view','drive','','c.1893–1895',
'The hillside mansion of Newport\'s beer family. It was built for Agnes Wiedemann, widow of the brewer George Wiedemann, and then lived in for nearly thirty years by '
'their son Charles, who ran the brewery. Later it was the home of the bishops of Covington.',
look='Hard pressed brick and carved sandstone under a tall pyramid of slate, with stepped and curled Flemish gables that show against the trees.',
accn='1102 Park Avenue. Private, run as a wedding and event house under the name Wiedemann Hill Mansion. Look from the street unless you are a guest.',
links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/84001401'),L('Cincinnati Magazine','https://www.cincinnatimagazine.com/bridalbuzz/venue-wedding-wiedemann-hill-mansion/')],
conf='',arch='Samuel Hannaford & Sons',builder='Jas. Griffith & Sons',archw='The National Register form attributes the design to Samuel Hannaford & Sons and names Jas. Griffith & Sons as builders.',
brick='?',stars='3'),

N('east-row-newport','East Row (Mansion Hill and East Newport)','Newport','ky','town','standing',39.09593,-84.49145,'area','public','walk','','c.1870–1910',
'General Taylor\'s estate, cut into lots by his heirs and filled mostly in the 1880s and 1890s with the tall brick houses of Newport merchants and manufacturers.',
look='The pin is at 313 Overton Street, a house of solid limestone built about 1891 for a paper box manufacturer, the only one of its kind here. Also look for the Italianate Saunders mansion at Fourth and '
'Washington, about 1873, the Italianate house at 522 Overton, about 1875, with its Gothic coach house, and the shingled house at 315 East Third.',
accn='Walk the public sidewalks of Overton, Washington, Park and East Third to Sixth Streets. The houses are private homes.',
links=[NR('65ba82dc-f5b6-4f60-9a1c-8f448fe44a4a','National Register form, Mansion Hill (PDF)'),NR('fcf15088-9115-4336-9675-0d327b6408cd','National Register form, East Newport (PDF)')],
conf='',brick='?',stars='3'),

N('monmouth-street-newport','Monmouth Street','Newport','ky','town','standing',39.09321,-84.49530,'site','public','walk','','c.1830–1950',
'Newport\'s old main street, and in the 1940s and 1950s the shop front of a town known across the country for illegal gambling. The National Register form tells that story, from the Cleveland '
'syndicate to the Senate crime hearings that found one of the nation\'s major mobs at work here.',
look='Brick and terra cotta storefronts from Third to Eleventh Street, most of them late Victorian to 1930s. The pin is at number 336, the Captain Reed house of the 1830s, one of the oldest in the city and a '
'rare Federal survivor.',
accn='Public sidewalks and street parking. The buildings are shops, bars and private houses.',
links=[NR('3d11edd8-2c9e-495f-9a16-3787ac7c6fd8')],
conf='',brick='?',stars='2'),

N('marianne-theater-bellevue','Marianne Theater','Bellevue','ky','theatre','standing',39.10837,-84.48126,'exact','view','walk','','1941–1942',
'A neighborhood movie house designed by Paul B. Kiel in 1941 and opened in 1942 by its owner, Peter L. Smith. When it closed is told differently: some say after a fire in 1992, others about 2000. '
'The city has owned it since 2014. Under an agreement of August 2026 a nonprofit has until December 2027 to raise a million dollars to bring it back.',
look='An Art Deco front of glazed tile and porcelain enamel with glass block, a black tiled ticket booth, three cobalt stripes and a pointed neon marquee with the name in script.',
accn='Fairfield Avenue, in the middle of Bellevue\'s main street. Closed: enjoy the front from the sidewalk.',
links=[NR('d8d75147-7b3c-4995-bdc3-9ff4462d47c6'),L('WVXU, August 17, 2026','https://www.wvxu.org/local-news/2026-08-17/new-plan-marianne-theater-bellevue'),L('WVXU, August 27, 2026','https://www.wvxu.org/local-news/2026-08-27/when-did-the-well-known-marianne-theater-really-close')],
conf='mixed',arch='Paul B. Kiel',archw='The National Register form names Paul B. Kiel, registered architect.',brick='?',stars='3'),

N('sacred-heart-church-bellevue','Sacred Heart Church','Bellevue','ky','worship','standing',39.10354,-84.48112,'exact','open','walk','','1892–1893',
'The tall Gothic church of Bellevue\'s German Catholics, by Louis Picket of Cincinnati. A windstorm in July 1915 twisted its wooden spire, and John Francis Sheblessy designed the curved cupola that replaced '
'it. In 1923 the brick was covered with stucco made to look like Indiana stone.',
look='A single front tower with a clock face in each of four pointed gables, false flying buttresses and a rounded cupola with a lantern. The parish history describes wall paintings by Leon Lippert '
'and a carved high altar from the Tyrol inside.',
accn='341 Taylor Avenue. An active church of Divine Mercy Parish. The inside is best seen quietly before or after Mass.',
links=[NR('31d5b1e7-711b-4c92-b1c6-4f1f54297f21'),L('Parish Mass times','https://dmsbcatholic.com/divine-mercy'),L('Parish history','https://sites.rootsweb.com/~kycampbe/sacredhearthistory.htm')],
conf='',hours='Mass Sat 5:30 pm, Sun 7:30 and 11 am',
arch='Louis Picket; John Francis Sheblessy',archw='The National Register form: church by Louis Picket of Cincinnati, cupola by John Francis Sheblessy.',
brick='no',stars='2'),

N('harlan-hubbard-studio-fort-thomas','Harlan Hubbard Studio','Fort Thomas','ky','house','standing',39.07805,-84.45264,'exact','open','walk','','1938–1939',
'The one-room painting studio that Harlan Hubbard, artist and writer, built with his own hands behind the house he shared with his mother. He and his wife Anna later left it to drift '
'down the Ohio and Mississippi in a shantyboat they also built. It has never had electricity or water.',
look='A small building of old handmade brick, timber and stone with a slate roof, set down among the trees. The one big window is an arched steel frame meant for a church; it fell off a truck and he was given it. Sources give 1938 '
'and 1939.',
accn='Behind 129 Highland Avenue, at the edge of Highland Hills Park. Cared for by the Fort Thomas Forest Conservancy and opened only on its open studio days; otherwise do not walk in through the private yards.',
links=[NR('51cf8f9f-934c-40ff-b246-a6e230736f82'),L('Clio','https://theclio.com/entry/104792'),L('Fort Thomas Living, June 2026','https://livingmagazines.com/2026/06/15/fort-thomas-forest-conservancy-upcoming-programs/'),W('Harlan Hubbard')],
conf='mixed',hours='Only on announced open studio days',builder='Harlan Hubbard',archw='The National Register form quotes his journal: he laid the brick and mixed the mortar himself.',
brick='?',stars='3'),

N('doyle-country-club-dayton','Doyle Country Club','Dayton','ky','park','standing',39.11347,-84.45464,'site','view','drive','','1913–',
'A country club only in name: a summer camp on the Ohio where working families from the river towns put up small cottages from 1913 and danced on weekends. It came back after the floods of 1937, 1964 and 1997.',
look='Rows of little frame cottages, thirteen of them old enough to count in the National Register listing, round a screened wooden dance pavilion.',
accn='Private and seasonal, off Mary Ingles Highway east of Dayton. There is no public way in; you can only glimpse it from the highway.',
links=[NR('6e28fbf4-5cf1-4d5a-b7a9-e3dd95fd94e1')],
conf='',brick='no',stars='2'),

N('beverly-hills-supper-club-memorial','Beverly Hills Supper Club memorial','Southgate','ky','landmark','marker',39.06441,-84.46008,'site','public','drive','','2023',
'The nightclub on the hill above burned on May 28, 1977, with the club packed for a show, and 165 people died. The fire led to changes in fire safety rules across the country. Nothing '
'of the club is left. The hill is now a housing development, and this memorial at its entrance was dedicated on May 28, 2023, the 46th anniversary.',
look='A small landscaped memorial beside the entrance drive. It lists the names of those who died, the fire companies that answered the call and the safety '
'rules that followed.',
accn='Along U.S. 27 at Memorial Pointe Drive, with a few parking spaces. The site is to be a city park. Families of the dead come here, so please be quiet and respectful. The streets above are private homes.',
links=[L('Northern Kentucky Tribune, May 2023','https://nkytribune.com/?p=379450'),L('WCPO, 2023','https://www.wcpo.com/news/local-news/its-going-to-be-positive-new-memorial-honors-victims-of-beverly-hills-supper-club-fire')],
conf='',brick='?',stars='1'),

# Elsewhere in Kentucky
N('old-simpson-county-jail-franklin','Old Simpson County Jail','Franklin','ky','jail','standing',36.72382,-86.57878,'site','open','walk','','1879–1880; c.1835',
'A stone jail made to look like a medieval fortress, to put people off crime; it held prisoners until 1986. The brick house beside it, from about 1835, was itself the '
'jail from 1860 to 1879, and Civil War prisoners or their guards drew on its upstairs walls. It then became the jailer\'s home.',
look='Pale local limestone with walls two feet thick and slots for windows. In the red brick jailer\'s house, charcoal figures of soldiers of both armies cover the plaster of a second-floor '
'room; one looks like General John Hunt Morgan.',
accn='206 North College Street. Home of the Simpson County Archives and Museum. Free, donations welcome. Closed on federal holidays.',
links=[L('Simpson County Archives and Museum','https://archives.simpsoncounty.us/'),L('Kentucky Historical Society marker','https://history.ky.gov/markers/old-stone-jail-and-jailers-residence'),
L('American Battlefield Trust','https://www.battlefields.org/visit/heritage-sites/simpson-county-archives-and-museum-old-simpson-county-jail-and-jailers'),CO(25316)],
conf='',hours='Tue–Fri 9–4, Sat 9–2',arch='McDonald Brothers',archw='Courthouses.co names the McDonald Brothers of Louisville as architects and contractors, with Peter Pfeiffer as supervisor.',
brick='some',bcol='red',stars='3'),

N('old-calloway-county-log-courthouse-murray','Old Calloway County log courthouse','Murray','ky','gov','standing',36.62282,-88.31047,'area','public','walk','','1823',
'The county\'s first courthouse, a one-room log building put up at Wadesboro in 1823 for $100. It was used until a brick one replaced it in 1831, moved to Murray after that town became the '
'county seat in the 1840s, and lived in as a house for more than a century.',
look='A small log house with a hipped roof, facing east. A state marker stands with it in the park.',
accn='In Central Park, a city park off Gil Hopson Drive, north of the square. The pin is at the marker; trees hide the cabin itself in the aerial picture. Whether it is ever opened was not found.',
links=[L('Historical Marker Database','https://www.hmdb.org/m.asp?m=179560'),L('Explore Kentucky History','https://explorekyhistory.ky.gov/items/show/486'),CO(16742)],
conf='',brick='no',stars='2'),

N('old-green-county-clerks-office-greensburg','Old Green County Clerk\'s Office','Greensburg','ky','gov','standing',37.26039,-85.50110,'exact','view','walk','','1818',
'A one-room stone office for the county and circuit clerks, used until 1842. After 1877 it was the home of a woman remembered as Aunt Eunice, who had been enslaved by the Vaughan family at the inn next door. '
'The city later bought and repaired it. The state survey said this and the old courthouse nearby were the only stone ones of their kind left in Kentucky.',
look='One gabled room of squared limestone set into the slope down to Goose Creek, with flat stone arches over the openings, a chimney at the east end and a wooden shingle roof.',
accn='East Court Street, a few steps from the old stone courthouse. City property, called a museum in 2002; no opening hours were found, so count on seeing the outside.',
links=[NR('88f3ba9a-6ece-4e7a-9e2c-b4e33d7babb6'),NR('acdac99e-1a4b-433b-a783-8d4bf18407b5','National Register form, Downtown Greensburg (PDF)'),L('Wikipedia','https://en.wikipedia.org/wiki/Green_County_Court_Clerk%27s_Office')],
conf='',brick='no',stars='2'),

N('green-county-courthouse-greensburg','Green County Courthouse','Greensburg','ky','gov','standing',37.26115,-85.50350,'site','view','walk','','1931–1933',
'The courthouse that took over from the stone one of 1804. It was built off the public square, which the National Register form for the town reads as a wish to keep the square an open meeting place.',
look='Two stories of red brick in a plain Georgian manner, facing north, with a basement that shows as the ground falls away behind.',
accn='201 West Court Street. County property: look from the street.',
links=[CO(31734),NR('acdac99e-1a4b-433b-a783-8d4bf18407b5','National Register form, Downtown Greensburg (PDF)')],
conf='mixed',arch='Edgar W. Archer',builder='Globe-Wernickle Company',archw='Courthouses.co names Edgar W. Archer of Louisville as architect and the Globe-Wernickle Company of Cincinnati as contractor.',
brick='yes',bcol='red',stars='2',
apart='old-green-county-courthouse-greensburg: that is the stone courthouse of 1804 on the public square; this is the brick one of the 1930s down West Court Street'),

N('old-federal-building-richmond-ky','Old Federal Building','Richmond','ky','gov','standing',37.74874,-84.29674,'exact','view','walk','','1890s',
'Post office, tax office and federal court in one, built for more than $100,000 by Samuel Rice, a local contractor who was later mayor. It became the city hall in 1970 and a county courthouse in 1999. '
'Sources give 1890 to 1891, 1891 to 1895 and 1896 to 1897 for the work.',
look='Four stories of rough and smooth Rockcastle County stone, with three round arches at the door, stubby eight-sided columns and a square clock tower with an open belfry and a steep '
'pyramid roof. The university\'s history page calls it the county\'s only formal example of Richardsonian Romanesque.',
accn='351 West Main Street. A working courthouse: look from the street, or go in on court business through security.',
links=[L('Eastern Kentucky University, Madison\'s Heritage Rediscovered','https://digitalcollections.eku.edu/exhibits/show/rediscovered/richmond/federal'),CO(31727)],
conf='mixed',builder='Samuel Rice',archw='Eastern Kentucky University\'s page and Courthouses.co both name Samuel Rice as contractor; neither names the architect.',
brick='no',stars='3'),

N('caldwell-county-courthouse-princeton','Caldwell County Courthouse','Princeton','ky','gov','standing',37.10908,-87.88201,'exact','view','walk','','1939–1940',
'The fourth courthouse on this square, built by local men on New Deal relief wages to plans by Lawrence Casner of Madisonville. The one at Dixon, in Webster County, is almost its twin.',
look='A massive gray Art Deco block, three stories in the middle with lower wings, and tall flat pilasters beside the doors on all four sides. The courtroom seats 450 and the jail was on the top floor.',
accn='100 East Market Street, in the middle of Court Square. A working courthouse: look from the square.',
links=[NR('e38ca602-16f8-46d8-9a00-15a9a99c86f0','National Register form, downtown Princeton (PDF)'),CO(16732)],
conf='',arch='Lawrence Casner',builder='Works Progress Administration',archw='Courthouses.co names Lawrence Casner of Madisonville as architect and the Works Progress Administration as contractor.',
brick='no',stars='2'),

N('old-grayson-county-jail-leitchfield','Old Grayson County Jail','Leitchfield','ky','jail','standing',37.48022,-86.29265,'site','view','walk','','1934',
'A small county jail of the Depression years, called a piece of relief-program public architecture in the National Register form. It was privately owned when the square was surveyed in the 1980s.',
look='A narrow block whose street front is worked in patterns of brick and stone, with flat pilasters and a three-part Palladian window.',
accn='113 East Main Street, just off the courthouse square. Private when surveyed and present use not known: look from the sidewalk.',
links=[NR('53b3e6cb-a03a-44f9-80be-1edc2a1b95ed','National Register form, Court Square (PDF)')],
conf='',brick='?',stars='2'),

N('old-fulton-county-jail-hickman','Old Fulton County Jail','Hickman','ky','jail','standing',36.57262,-89.19656,'site','view','drive','','1914',
'A small jail that W. J. Spradlin and Son, builders from this county, designed and put up in 1914. W. J. Spradlin had built the town\'s courthouse ten years before.',
look='Two stories of white brick, wood and concrete, standing by itself behind a fence with the river levee at its back.',
accn='204 Clinton Street, at Carroll Street. Present owner and use not known: look from the street only.',
links=[CO(25232)],
conf='',arch='W. J. Spradlin and Son',builder='W. J. Spradlin and Son',archw='Courthouses.co names W. J. Spradlin and Son of Fulton County as both architect and contractor.',
brick='?',stars='2'),
]

PIN_NOTES={
'fort-thomas-water-tower':'The tower and its long shadow are plain on the aerial at the park entrance, at the mapped point for the water tower.',
'fort-thomas-army-post':'Set on the mess hall, whose long hipped roof with small dormers matches the form; the officers\' houses round Alexander Circle are about 400 yards east.',
'shaler-battery-evergreen-cemetery':'Set on the red-roofed bandstand, seen on the aerial, that marks the battery\'s powder magazine.',
'purple-people-bridge-newport':'Set on the truss at the Newport bank as seen on the aerial.',
'camp-springs-stone-houses':'The mapped point for the Reitman house at Blau\'s Four Mile House; the aerial shows an old house tight against the road there. The other houses are spread along more than a mile of Four Mile Road.',
'camp-springs-house':'The large building beside the road on the aerial, at the mapped point for the Camp Springs House.',
'st-joseph-camp-springs':'The church with its rounded end is plain on the aerial beside the parking lot.',
'camp-springs-tavern-kremer-house':'The red-roofed building at the road junction, at the street address.',
'st-johns-lutheran-cemetery-camp-springs':'Set among the rows of stones beside the present church, seen on the aerial.',
'st-anne-convent-melbourne':'The long block on the loop drive at the end of the avenue, seen on the aerial.',
'st-john-the-baptist-johns-hill':'The church roof beside John\'s Hill Road at the street address, with the cemetery behind.',
'st-pauls-episcopal-newport':'The western of the two gabled buildings across Court Place from the courthouse; the form puts the newer parish house to the east.',
'salem-methodist-stained-glass-theatre-newport':'The long church roof at the corner of York and West 8th Streets, at the street address.',
'southgate-house-newport':'The large house set back behind trees at the street address, seen on the aerial.',
'taylor-mansion-newport':'The large hipped roof behind the row of houses at the street address.',
'wiedemann-house-newport':'The big many-gabled roof on the wooded hillside at the street address.',
'east-row-newport':'The address point of 313 Overton Street, one house in a district of many blocks.',
'monmouth-street-newport':'The address point of 336 Monmouth Street, one house in a district of eight blocks.',
'marianne-theater-bellevue':'The mapped point for the theater, on the long flat roof seen on the aerial.',
'sacred-heart-church-bellevue':'The mapped point for the church, on the tall roof that throws the longest shadow in the block.',
'harlan-hubbard-studio-fort-thomas':'The mapped point for the studio, on a small roof in the trees north of the houses.',
'doyle-country-club-dayton':'Set among the cottages at the listed position, seen on the aerial.',
'beverly-hills-supper-club-memorial':'Set on the round plaza with parking beside Memorial Pointe Drive; the mapped memorial point is a few yards away.',
'old-simpson-county-jail-franklin':'Set on the pale stone building with the hipped roof at the street address; the jailer\'s house is joined on its north side.',
'old-calloway-county-log-courthouse-murray':'The position given for the state marker; trees hide the cabin on the aerial.',
'old-green-county-clerks-office-greensburg':'A roof of the right size at the listed position, across the alley from the old inn as the form describes.',
'green-county-courthouse-greensburg':'The flat-roofed building on the south side of West Court Street at the street address, which fits the description; no second source shows it.',
'old-federal-building-richmond-ky':'The steep roofs and the long tower shadow are plain at the street address.',
'caldwell-county-courthouse-princeton':'The big block in the middle of the square on the aerial.',
'old-grayson-county-jail-leitchfield':'The narrow flat-roofed block about 150 feet east of the square on the north side, where the form puts the jail.',
'old-fulton-county-jail-hickman':'The tall building standing alone at the street address, seen on the aerial.',
}
