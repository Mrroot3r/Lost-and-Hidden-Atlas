#!/usr/bin/env python3
# Adair County, Iowa (Greenfield, Adair, Orient, Bridgewater, Stuart), batch ia_vdpk, December 27, 2026, with the old courthouses
# of Crawford and Hamilton Counties, met with in the waiting leads. Sources: the National Register forms, Greenfield's walking tour, the
# county conservation board, the National Park Service, the Wallace Centers of Iowa, the Iowa Department of Transportation, the
# Historical Marker Database, IAGenWeb, the UNI Center for Rural Schools, the Iowa Barn Foundation and local news. Every pin was
# looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
TOUR=L('Greenfield Public Square walking tour','https://www.greenfieldiowa.com/historic-district')
NEAR=L('Wallace Centers of Iowa: Greenfield attractions','https://wallace.org/wallace-farm/nearby-attractions/')
SQ=NR('e7a6f30b-37a1-44f2-83b7-ff439aa4bfc8','National Register form, Greenfield Public Square (PDF)')

BATCH={'key':'ia_vdpk','label':'Iowa: Adair County','added':'2026-12-27 02:26'}

PLACES=[
N('warren-opera-house-greenfield','Warren Opera House and Hetherington Block','Greenfield','ia','theatre','standing',41.30487,-94.46022,'exact','open','drive','','1896',
'Two joined buildings put up in 1896 for E. E. Warren\'s dry goods store, with an opera house over it, and for the Hetherington shop next door. '
'The store opened on December 1, 1896, when, by one account, the crowd pushed so hard that the door broke. The opera house opened on December 14 with a play called '
'"Caprice", to poor reviews. The block stayed in retail use until 1990. A local association formed in 1996 to save it, and it reopened in 2012 as the Warren Cultural Center.',
look='Brick, two and a half stories, on the east side of the courthouse square, at East Iowa Street. A round corner turret faced in pressed metal carries a copper dome and finial. '
'"OPERA HOUSE" is spelled out in stone letters, and "Hetherington" is on the lintel next door, with terra cotta panels and half-round metal ornaments above the windows. '
'Upstairs is the restored auditorium.',
hook='A copper-domed corner turret and an opera house over a dry goods store.',
accn='154 to 156 Public Square, with street parking round the square. An arts center with a gallery and shop. A local visitor page gives office hours of Monday to Friday, 9 to 5; '
'the center\'s own page could not be read, so check before a special trip.',
links=[NR('98f6b6ea-b66a-4ece-9708-15618d3884b4'),W('Warren Opera House Block and Hetherington Block'),NEAR,TOUR],
conf=None,th=None,thn=None,hours='?',brick='?',arch='Bell & Kent',builder='B. F. Garmer',
archw='The National Register form: plans by C. E. Bell and F. Kent of Council Bluffs; the contract went to B. F. Garmer of Greenfield in May 1896.',stars='4'),

N('hotel-greenfield','Hotel Greenfield','Greenfield','ia','hotel','standing',41.30485,-94.45979,'exact','open','drive','','1919–1920',
'A small-town hotel paid for by its own town. Greenfield people formed a company in April 1919, fifteen of them took stock, and a farmer gave a Shorthorn bull to the cause. '
'It opened on April 12, 1920 with 40 rooms, at a cost given as $60,000 in one place and $65,000 in another. Guests stopped using the upper floors in the early 1970s, and those '
'floors were gutted from 1988 and stood sealed until a rebuilding in 2010 and 2011 brought the hotel back.',
look='Three stories of dark, rough-faced brick with a cornice and frieze of cream glazed brick. A gabled entry on two round limestone columns stands out from the front, and '
'the ground floor windows are arched.',
hook='Built by local shareholders and one donated bull.',
accn='110 East Iowa Street, just east of the courthouse square. A working hotel, with street parking. The Free Press building next door is joined to it.',
links=[NR('d7097b7a-082c-4355-9b60-c092f56bfbdc'),NEAR,TOUR],
conf=None,th=None,thn=None,hours='?',brick='no',bcol='dark',arch='William Gordon',builder='Newton Construction Company',
archw='The National Register form names William Gordon as architect and the Newton Construction Company as contractor.',stars='3'),

N('adair-county-free-press-building','Adair County Free Press Building','Greenfield','ia','shop','standing',41.30488,-94.46003,'exact','open','drive','','1903',
'The home of Greenfield\'s newspaper, built in 1903 for Edwin J. Sidey as the Adair County Democrat. The Sidey family ran the paper for generations. Hugh Sidey, '
'who covered the White House for Life and Time magazines, was one of them. The old presses stayed in the building until 2010, when it was joined to the hotel next door.',
look='A lopsided red brick front with round arches picked out in dark purple brick and a stepped brick cornice. Tile additions of 1941 and 1953 stand behind.',
accn='108 East Iowa Street, between the Warren block and the Hotel Greenfield. A restaurant has used the ground floor; its hours were not checked. Street parking.',
links=[NR('71641631-03ef-41d7-ada0-6a055d452a1d'),SQ,NEAR],
conf=None,th=None,thn=None,hours='?',brick='yes',bcol='red',arch='John Karl',builder='John Karl',
archw='The National Register form names John Karl as architect and contractor.',stars='2'),

N('greenfield-public-square','Greenfield Public Square','Greenfield','ia','town','standing',41.30548,-94.46100,'site','public','walk','','1856–1960s',
'A courthouse square of an uncommon kind, called a Lancaster square: the streets come in at the middle of each side instead of at the corners, so every street into town ends at the '
'courthouse. It was laid out in 1856. The National Register district has 52 parts, and 39 of them count toward its history. Norman Lear filmed "Cold Turkey" here in 1969. The '
'tornado of May 21, 2024, which killed people in Greenfield, passed south of the square.',
look='One- and two-story brick fronts in soft red, tan, brown and gray. The Gibbs Block at 346 to 350 (1890) has iron storefronts, 362 has a cornice of rising suns, and '
'the former Greenfield Savings Bank at 102 (1914) had a great arch that has since been filled in. The little wooden bakery at 358 dates from before 1886 and is said to have '
'been moved there on logs.',
hook='The streets run into the middle of each side, not the corners.',
accn='Public streets with parking round the courthouse. The buildings are private businesses. The city\'s walking tour lists them one by one.',
links=[SQ,TOUR,W('Greenfield Public Square Historic District'),W('2024 Greenfield tornado')],
conf=None,th=None,thn=None,brick='some',bcol='mixed',stars='3',
apart='adair-county-courthouse-greenfield: this entry is the whole square and its rows of shops; that one is the courthouse in the middle of it'),

N('greenfield-municipal-light-plant','Greenfield Municipal Light Plant','Greenfield','ia','industry','standing',41.30378,-94.46077,'exact','view','drive','','1940',
'The town\'s own power house, rebuilt in 1940 in the Art Deco style. Greenfield had made its own electricity since 1890. The plant is kept as backup power.',
look='A brown brick front with stepped Art Deco lines, beside the old city hall of the same time and a door or two from the former Carnegie library.',
accn='South First Street, a block south of the square: number 207 in the National Register form, 211 on the city\'s walking tour. A working utility building, not open; look from the sidewalk.',
links=[SQ,TOUR],
conf=None,th=None,thn=None,brick='no',bcol='dark',stars='2'),

N('grand-theatre-greenfield','Grand Theatre','Greenfield','ia','theatre','standing',41.30580,-94.46134,'exact','open','drive','','1927',
'A movie house of 1927, built for $15,000, that has gone on showing films on the north side of the square. In the summer of 2024 its manager '
'chose not to show "Twisters", two months after the tornado that struck the town.',
look='The front was changed by a wood-shingled overhanging roof, so the street side says little about its age. The walking tour notes the first ticket booth and the tin ceilings inside. '
'One list gives 501 seats.',
accn='238 Public Square. Reported to show new films most evenings except Monday, with weekend matinees; check the showtimes first. Street parking.',
links=[TOUR,L('Iowa Backroads: Grand Theatre','https://iowabackroads.com/?p=1419'),L('Cinema Treasures','https://cinematreasures.org/theaters/18219'),L('KJAN news, July 2024','https://www.kjan.com/?p=498581'),SQ],
conf=None,th=None,thn=None,hours='?',brick='?',stars='2'),

N('adair-county-heritage-museum','Adair County Heritage Museum buildings','Greenfield','ia','landmark','standing',41.30432,-94.47187,'site','open','walk','','1889 and later',
'Old buildings brought together on the west edge of Greenfield: the Penn Avenue Church from Richland Township, the wooden Harrison No. 8 school of 1889, a railroad depot and '
'the boyhood home of Governor George Wilson, beside two museum halls. The school was given by its owners after years as a storage shed. Lightning damaged it, and it was repaired in 2003.',
look='A lane curves past the small buildings on a lawn. The church has a little belfry at its north end. Which station the depot came from, and when the church was built, were not found.',
accn='2393 South Lakeview Drive, off Highway 92. Run by the county historical society, with a small gravel lot by the main hall.',
links=[L('City of Greenfield: local attractions','https://www.greenfieldiowa.com/tourism'),L('UNI Center for the History of Rural Schools: Harrison No. 8','https://museum.library.uni.edu/center-rural-schools/locations/adair-county/harrison-no-8')],
conf=None,th=None,thn=None,hours='May to October, Mon to Sat, 1 to 4:30 pm; other months by appointment',brick='?',stars='2'),

N('loucks-grove-church','Loucks Grove Church','Greenfield','ia','worship','standing',41.42490,-94.39474,'exact','view','drive','','1895–1896',
'A white wooden country church built in 1895 for about $1,000, mostly with donated labor, and dedicated on January 26, 1896. In 1995 it was called the only unaltered survivor of its '
'kind in the county, which had 29 churches when it was built. It was a Christian church until 1957. A fire damaged the floor in 1960, and vandals destroyed its records in the late 1960s.',
look='A plain gabled building with six pointed windows and an ogee-arched window over the door, facing the gravel road out of a grove that has nearly closed over it. The National Register form describes a '
'rounded ceiling, the first pine pews and a three-hole outhouse. A visitor in 2005 called it abandoned, and its present condition was not checked. The cemetery is on '
'the hill a quarter mile west.',
hook='The last unchanged one of the county\'s little white churches.',
accn='On Quebec Avenue, about 11 miles northeast of Greenfield. Cared for by a preservation society and used about once a year when the National Register form was written in 1995; look from the road.',
links=[NR('a169cd67-f22e-4b06-ae57-deda1bb20ea7'),W('Loucks Grove Church'),L('IAGenWeb: Loucks Grove Cemetery','https://iagenweb.org/adair/cemeteries/louch%27sgrove/louck%27sgrove.htm')],
conf=None,th=None,thn=None,brick='no',bcol='none',stars='3'),

N('adair-viaduct','Adair Viaduct','Adair','ia','bridge','standing',41.49722,-94.64342,'exact','public','drive','','1923–1924',
'A concrete arch that carries Fifth Street over the railroad in Adair, on what is now Business 80. It was built in 1923 and opened in June 1924, in place of an overpass of 1908. '
'The state inventory counts fewer than ten open-spandrel arches like it in Iowa.',
look='Two arched ribs with open columns between arch and roadway, 80 feet across the tracks, set at a slant and 192 feet long in all. Square towers stand in pairs at each end of a notched '
'concrete rail. The bronze plates boast of 1474 cubic yards of concrete and 118,000 pounds of steel.',
accn='A public street bridge over a working railroad. Look from the streets at either end and stay off the tracks.',
links=[NR('906fc509-a0bd-49f3-a0e3-e0f9d1a9e28a'),L('Iowa DOT: Adair Viaduct','https://iowadot.gov/transportation-development/location-environment/all-historic-bridges/concrete-spandrel/adair-viaduct'),W('Adair Viaduct')],
conf=None,th=None,thn=None,brick='no',bcol='none',arch='Iowa State Highway Commission',builder='Federal Bridge Company',
archw='The National Register form: designed by the Iowa State Highway Commission and built by the Federal Bridge Company of Des Moines.',
stone='Erected in 1923 A.D. by the People of Adair Co, Iowa.',stonew='The National Register form quotes this from the west plate.',stars='3'),

N('jesse-james-train-robbery-adair','Jesse James train robbery site','Adair','ia','curio','marker',41.48339,-94.67570,'exact','public','drive','','1873 and 1954',
'On July 21, 1873 the James gang broke the track here and wrecked a Rock Island train, killing the engineer. They expected a gold shipment, which had been delayed, and left with about '
'$3,000 from the safe and the passengers. The county calls it the world\'s first robbery of a moving train; the plaque says only the first train robbery in the west, and an earlier one '
'took place in Indiana in 1866.',
look='A locomotive wheel nearly as tall as a person, set upright with a plaque. The railroad put it up: 1954 in two accounts, 1964 in another. Seven acres of restored prairie lie round it, '
'and the railroad still passes just to the south.',
hook='A locomotive wheel marks where the James gang wrecked a train.',
accn='A county conservation area at 1156 Anita-Adair Road (County Road G30), about a mile and a half west of Adair. A gravel pull-off loops past the marker. The railroad is private and in use.',
links=[L('Adair County Conservation: parks','https://adaircounty.iowa.gov/conservation/parks/'),L('Historical Marker Database','https://www.hmdb.org/m.asp?m=34280'),L('Atlas Obscura','https://atlasobscura.com/places/site-of-the-first-train-robbery-in-the-west'),W('Adair, Iowa')],
conf=None,th=None,thn=None,brick='no',bcol='none',stars='2'),

N('wallace-birthplace-farm-orient','Henry A. Wallace birthplace farm','Orient','ia','farm','standing',41.23012,-94.36289,'exact','public','walk','','before 1887',
'The farm where Henry A. Wallace, Vice President under Franklin Roosevelt, was born in 1888. His father, Henry C. Wallace, moved here in 1886 and was later Secretary of Agriculture '
'himself. The house was already standing. It was covered in asbestos shingles in 1961, and the marker says it was restored in 1996.',
look='A modest white wooden farmhouse with gardens, prairie and a path of sculpture on 40 acres. The large barn is a replica of 2003; the first one was falling down in 1974.',
accn='2773 290th Street, east of Orient. The Wallace Centers of Iowa say the grounds are open daily for walking round on your own. Guided tours are by appointment, 515-243-7063. Park by the barn.',
links=[L('Wallace Centers of Iowa: the farm','https://wallace.org/wallace-farm/'),NR('3ff2b013-158b-4984-929f-3e500348e2b1'),L('Historical Marker Database','https://www.hmdb.org/m.asp?m=157066')],
conf=None,th=None,thn=None,brick='no',bcol='none',stars='3'),

N('pote-farm-swales-mormon-trail','Mormon Trail swales near Bridgewater','Bridgewater','ia','landmark','traces',41.22890,-94.64380,'area','view','drive','','1846',
'Shallow hollows worn into a pasture by the wagons of 1846, when the Mormons crossed Iowa from Nauvoo. The National Park Service calls them a rare section of '
'original trail. Mormon Trail Park, about three quarters of a mile away, has a sign that tells the story.',
look='Broad soft dips in the grass, easiest to see with low light and when plants are dormant. There is no sign at the swales. No page read gives the exact spot. '
'The pin is on a pasture southwest of the park where a bare-ground laser picture shows a few faint side-by-side hollows, which may be the trail or may be something else.',
accn='The pasture is private. The Park Service says to look from the public roadside only and to park on the road shoulder. The county park at 2828 Delta Avenue is open to all.',
links=[L('National Park Service','https://www.nps.gov/places/mormon-trail-county-park-and-pote-farm-swales.htm'),L('Deseret News, 2015','https://www.deseret.com/2015/12/9/20578431/picturing-history-mormon-trail-county-park-near-bridgewater-iowa'),L('Adair County Conservation: parks','https://adaircounty.iowa.gov/conservation/parks/')],
conf=None,th=[41.23732,-94.63381],thn='gravel lot by the building at Mormon Trail Park, 2828 Delta Avenue',brick='no',bcol='none',stars='2'),

N('vandewater-barn-orient','Vandewater Barn (Meadow Brook Farm)','Orient','ia','barn','standing',41.25772,-94.30047,'exact','view','drive','','1911',
'A red barn of 1911, held together with notched beams, wooden pegs and mortise and tenon joints. It was one of the barns on the Iowa Barn Foundation\'s fall tour of 2023.',
look='A gabled red barn with a wooden cupola in the middle of the roof, close to a gravel road.',
accn='3100 270th Street, about nine miles southeast of Greenfield. Private property: look from the road. The foundation\'s All-State Barn Tour, in September, is when it has been open.',
links=[L('Iowa Barn Foundation: 2023 fall tour guide (PDF)','https://iowabarnfoundation.org/wp-content/uploads/2023/07/IBF-2023-Fall-Tour-Guide.pdf')],
conf=None,th=None,thn=None,brick='?',stars='2'),

N('walnut-center-school-adair','Walnut Center School','Casey','ia','school','standing',41.46018,-94.52901,'exact','view','drive','','1922',
'A one-room country school, Walnut No. 5, still on its own corner in Walnut Township. It was built in 1922 after fire took the one before it. A few years later parents dug the basement by '
'hand with shovels and wheelbarrows. After the country schools closed in the 1950s it was made over for renters: hired men, newlyweds and hunters.',
look='A small wooden schoolhouse with a deck added upstairs. The university\'s rural school list says two merry-go-rounds are still on the grounds.',
accn='Southwest corner of 130th Street and Jordan Avenue, south of the Casey exit of Interstate 80. Privately owned and rented as the Walnut Center Inn in 2024: look from the road.',
links=[L('UNI Center for the History of Rural Schools','https://museum.library.uni.edu/node/102019'),L('Iowa schoolhouses blog, 2014','https://schoolhouses.blogspot.com/2014/08/walnut-5.html')],
conf=None,th=None,thn=None,brick='no',bcol='none',stars='2'),

N('adair-county-poor-farm-cemetery','Adair County poor farm cemetery','Greenfield','ia','burial','standing',41.33425,-94.43333,'site','view','drive','','1885–1956',
'The burial ground of the county poor farm. The county bought the farm in February 1885 and built a house there to plans by Charles E. Shepard of Stuart. About 25 people lived '
'on it at the peak in 1934, and seven were left when it closed in 1956 and was sold.',
look='Twenty-three stones, fifteen with names and eight marked unknown. The aerial picture shows a grassy plot with one dark evergreen beside a gravel road, too far off to make out stones. What is left of the farm buildings was not checked.',
accn='About two and a half miles northeast of Greenfield. The county still owns and keeps up the cemetery, and it lies along a public gravel road. The fields round it are private.',
links=[L('IAGenWeb: Adair County farm','https://iagenweb.org/adair/history/Countyfarm(poorfarm).htm'),L('Adair County: cemeteries','https://adaircounty.iowa.gov/about/cemeteries/')],
conf=None,th=None,thn=None,brick='?',stars='1'),

N('stuart-rock-island-depot','Rock Island Depot, Stuart','Stuart','ia','rail','standing',41.50348,-94.31681,'exact','view','drive','','1879',
'The station of a town made by the railroad. Stuart was a division point with a roundhouse and shops until 1897, when the Rock Island moved them to Valley Junction and about 400 people left. '
'The local paper called what remained a "monument to the folly of trusting the prosperity of a town to a corporation." The National Register form dates the depot to 1868 or 1869, but the form for the hotel across the '
'street says a wooden depot came first in 1869 and this one in 1879. It was abandoned in 1977 and has since been restored.',
look='A long, low station of brick laid over a heavy timber frame, on a limestone foundation, with arched brick window hoods, limestone keystones and a ticket bay on the track side. Ladies and men had separate waiting rooms.',
accn='Front Street, with parking beside it. Rented for events; look from the street at other times. The railroad behind is in use.',
links=[NR('22383ab4-f1f7-4e67-aee8-321823650024'),NR('f4a5684a-0e92-46ee-a80f-722c88a719b1','National Register form, Sexton Hotel (PDF)')],
conf=None,th=None,thn=None,brick='?',stars='3'),

N('sexton-hotel-stuart','Sexton Hotel (Hotel Stuart)','Stuart','ia','hotel','standing',41.50388,-94.31671,'exact','view','drive','','1893–1907',
'John P. Sexton opened an eating house across from the depot in 1893. In 1906 he had it moved back on the lot and built this hotel in front, then faced both in the same brick, so '
'the join is hard to find. It opened in 1907 and later served drivers on the White Pole Road as the Hotel Stuart. Interstate 80 finished it. It was apartments in the 1970s, then stood empty, and '
'a rehabilitation won a state preservation award in 2025.',
look='A corner door set in a small brick and cast stone temple front, aimed at people getting off the train. The street walls are dark red iron-spot brick, flecked with black, laid in bands with a row of diamonds under a heavy '
'pressed metal cornice. The back walls are plain red brick.',
hook='The front door faces the station, to catch passengers.',
accn='203 East Front Street, on the Guthrie County side of town. Shops below and apartments above, by the 2025 award; look from the street.',
links=[NR('f4a5684a-0e92-46ee-a80f-722c88a719b1'),L('Preservation Iowa: Hotel Stuart','https://preservationiowa.org/preservation-at-best/hotel-stuart/'),W('Sexton Hotel')],
conf=None,th=None,thn=None,brick='yes',bcol='red',stars='3'),

N('first-national-bank-stuart-bonnie-clyde','First National Bank, Stuart','Stuart','ia','bank','standing',41.50466,-94.31856,'exact','view','drive','','1877 or 1882',
'Bonnie Parker and Clyde Barrow robbed this small bank on April 16, 1934. Accounts give the take as $1,500 or $2,000. It had been tried before: '
'in 1921 the night watchman, John Kerr Meyers, was killed in an attempted robbery. The bank closed in 1944, and the building was later a police station and shops.',
look='A small brick corner building. New owners began restoring it in 2025 for a business and a home and said they were keeping an old brick wall inside. The marker over the door was missing in July 2026.',
hook='Robbed by Bonnie and Clyde in April 1934.',
accn='100 Northwest Second Street, at Division Street, on the Guthrie County side of town. Privately owned; look from the sidewalk.',
links=[L('Historical Marker Database','https://www.hmdb.org/m.asp?m=44837'),L('WHO Radio, November 2025','https://whoradio.iheart.com/content/2025-11-20-a-stuart-bank-robbed-by-bonnie-and-clyde-is-getting-a-new-life'),L('KJAN news','https://www.kjan.com/?p=549088'),L('Joy Neal Kidney: Stuart bank robberies','https://joynealkidney.com/2024/04/16/stuart-bank-robberies/')],
conf=None,th=None,thn=None,brick='?',stars='2'),

N('all-saints-church-stuart','All Saints Church (Saints Center)','Stuart','ia','worship','standing',41.50705,-94.31741,'exact','open','drive','','1908–1910',
'A domed stone church far grander than its town of about 1,650 people, by the Boston architects who later drew the National Shrine in Washington. The cornerstone was laid in 1908 and it was finished in 1910 for $65,000. '
'On August 22, 1995 an arsonist who hated the Catholic Church poured gasoline through it, and fire companies from 20 towns could save only the walls and a chapel. The parish built elsewhere, but local people bought the shell '
'for $7,200, and the town voted for a bond to rebuild. A new dome was lifted on in 2008 and the inside was finished in 2010.',
look='Walls of carved Bedford limestone in the shape of a Greek cross, with a copper dome 43 feet across, two round towers with small copper domes at the front, and a square bell tower. '
'Inside, the rebuilt hall leaves stone and brick bare.',
hook='Burned to the walls by an arsonist, then rebuilt by its small town.',
accn='320 North Fremont Street by the center\'s own page, 420 in the National Register record; on the Guthrie County side of town. Now the Saints Center for Culture and the Arts, a wedding and event hall. '
'Look from the street any time, or book a tour at 515-985-8210. Street parking.',
links=[NR('3593dee5-2c8e-4956-95aa-5d5aa8a68d89'),W('All Saints Catholic Church (Stuart, Iowa)'),L('Saints Center for Culture and the Arts','http://saintscenter.com/')],
conf=None,th=None,thn=None,hours='tours by appointment',brick='?',arch='Maginnis & Walsh',archw='The National Register form names Maginnis & Walsh of Boston.',
stone='1908',stonew='The National Register form says the cornerstone reads 1908.',stars='4'),

N('old-crawford-county-courthouse-denison','Old Crawford County Courthouse','Denison','ia','gov','standing',42.01656,-95.35659,'exact','view','drive','','1857–1859',
'The first courthouse of Crawford County, given by the town\'s founder, J. W. Denison, a Baptist minister, and finished in 1859. When a new one was wanted it was sold at auction in March 1903 for about $300. '
'It was raised six inches a day, set on giant timbers and drawn across the street with pulleys, capstans and two horses. It has been a saloon, a hotel and a cafe since.',
look='A small two-story building of yellow and red brick with a flat roof, facing the courthouse that took its place. The hill drops away behind, so the basement shows at the back.',
hook='A brick courthouse pulled across the street by two horses.',
accn='1203 Broadway, at South 12th Street. A private commercial building; look from the sidewalk. Street parking round the courthouse.',
links=[L('Crawford County: courthouse history','https://www.crawfordcounty.iowa.gov/about/courthouse_history/'),L('Courthouses.co','https://courthouses.co/?p=5466'),NR('892ae1ac-f9b6-4dc7-bd11-41c74a7126c4','National Register form, present courthouse (PDF)'),W('Crawford County Courthouse (Iowa)')],
conf=None,th=None,thn=None,brick='some',bcol='mixed',stars='3',
apart='crawford-county-courthouse-denison: this is the first courthouse of 1859, moved across the street; that one is the courthouse of 1904 that replaced it'),

N('first-hamilton-county-courthouse-webster-city','First Hamilton County Courthouse, Wilson Brewer Park','Webster City','ia','gov','standing',42.45903,-93.81509,'site','open','walk','','1858–1865',
'A wooden courthouse that took seven years to build. Work began in July 1858 and stalled over money, quarrels and the Civil War, and it opened on October 1, 1865, for $1,934. The county\'s first murder trial '
'was held upstairs in 1869. It was replaced in 1876, dragged off around 1903 to be a house and then flats, given to the county history society in 1981 and moved to this park. Restoration was finished in 2025.',
look='A plain white two-story wooden building, 28 by 50 feet. Round it are two split-log cabins that one guide dates to 1850 and 1856, a railroad depot of about 1895 that is now the museum, a country church, a one-room school and a rusting '
'caboose. The pin is on the group; which roof is the courthouse was not settled from the aerial picture.',
hook='A courthouse that spent most of a century as a house.',
accn='220 Ohio Street, at Superior Street. A city park with a paved path, a parking lot on the south side and no admission charge. Court exhibits were planned for 2026; ask at the depot museum, 515-228-6600.',
links=[L('Freeman Journal, February 2024','https://freemanjournal.net/news/local-news/2024/02/new-life-for-hamilton-countys-first-courthouse'),L('Freeman Journal, November 2025','https://www.freemanjournal.net/news/local-news/2025/11/wilson-brewer-park-marks-a-successful-year'),L('Wilson Brewer Park and Depot Foundation','https://chamber.visitwebstercityiowa.com/connections/52031-wilson-brewer-park-depot-foundation/'),L('SAH Archipedia','https://sah-archipedia.org/node/12614'),L('Courthouses.co','https://courthouses.co/?p=5519')],
conf=None,th=[42.45867,-93.81526],thn='parking lot on the south side of the park',hours='depot museum Fri and Sat 1 to 4 pm, May to October; tours by appointment',brick='no',bcol='none',stars='3'),
]

PIN_NOTES={
'first-hamilton-county-courthouse-webster-city':'Set among the park buildings north of the parking lot; which one is the courthouse was not made out.',
'warren-opera-house-greenfield':'Set by eye on the long roof on the east side of the square, on the south corner of East Iowa Street.',
'hotel-greenfield':'Set by eye on the dark roof two doors east of the square, which the address point for 110 East Iowa Street falls beside.',
'adair-county-free-press-building':'Between the Warren block and the hotel, where the Register form puts it, set by eye on the aerial picture; the roofs run close together.',
'greenfield-public-square':'The north lawn of the square, beside the courthouse, so the two pins do not cover each other.',
'greenfield-municipal-light-plant':'The address point for 207 South First Street.',
'grand-theatre-greenfield':'The address point for 238 Public Square, in the north row.',
'adair-county-heritage-museum':'The moved church, whose small belfry shows on the aerial picture.',
'loucks-grove-church':'A gabled roof showing through the trees on the east side of Quebec Avenue, close by the point the map gives for the church.',
'adair-viaduct':'The bridge deck over the railroad; cloud covers part of the aerial picture.',
'jesse-james-train-robbery-adair':'The marker database\'s point, on the pull-off beside the road.',
'wallace-birthplace-farm-orient':'The white house south of the big barn, set by eye.',
'pote-farm-swales-mormon-trail':'The pasture southwest of Delta Avenue and 290th Street, which fits the Park Service\'s words; the dips cannot be made out on the aerial picture, and the laser picture shows only faint hollows there, so the pin is a best guess at the area.',
'vandewater-barn-orient':'The red barn at the farm\'s address, set by eye.',
'walnut-center-school-adair':'The small building on the southwest corner of the crossing, as the directions describe.',
'adair-county-poor-farm-cemetery':'The county\'s own cemetery list gives a point in the field here; the pin was moved to the grassy roadside plot with one evergreen just west of it. No stones could be made out.',
'stuart-rock-island-depot':'The long roof beside the tracks, set by eye.',
'sexton-hotel-stuart':'The L-shaped roof at the corner across from the depot, set by eye.',
'first-national-bank-stuart-bonnie-clyde':'The corner roof at 100 Northwest Second Street, on the south side.',
'all-saints-church-stuart':'The domed roof, set by eye.',
'old-crawford-county-courthouse-denison':'The corner roof at Broadway and South 12th Street, which the address point and the description both fit.',
}
