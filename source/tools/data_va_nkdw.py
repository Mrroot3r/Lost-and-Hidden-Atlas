#!/usr/bin/env python3
# Grayson County, Virginia (Independence, Fries, Mouth of Wilson, Elk Creek and the Whitetop country), with Galax and the
# New River Trail next door and eleven courthouse-square buildings elsewhere in Virginia, batch va_nkdw, December 27, 2026.
# Sources: the Virginia Department of Historic Resources' register pages and its 2002 survey of Grayson County, SAH
# Archipedia, the Historical Marker Database, Virginia State Parks, the Forest Service, Virginia Tech, county and town pages.
from data_b import N

def L(t,u): return [t,u]
SURVEY=L('Historic architectural survey of Grayson County, 2002 (PDF)','https://dhr.ar.virginia.gov/pdf_files/SpecialCollections/GY-029_AH_Survey_Grayson_County_2002_WORSHAM_report_TEXT.pdf')
def SAH(n,t): return L('SAH Archipedia: '+t,'https://sah-archipedia.org/node/%d'%n)
def DHR(s,t): return L('Virginia Department of Historic Resources: '+t,'https://www.dhr.virginia.gov/historic-registers/%s/'%s)
def NR(n): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%n)
def HM(n,t): return L('Historical Marker Database: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)

BATCH={'key':'va_nkdw','label':'Virginia: Grayson County','added':'2026-12-27 06:30'}

PLACES=[
N('brookside-mill-independence-va','Brookside Farm and Mill','Independence','va','mill','standing',36.62284,-81.22192,'site','view','drive','','1876–1960',
'A grist mill that ran on Saddle Creek from 1876 until its dam washed out in 1960. Robert Landreth and a millwright from '
'Speedwell built it for Captain M. B. Cox and Squire John Phipps. The state\'s 2002 survey of the county calls it one of the best '
'preserved in the region.',
look='A small, square timber-framed mill of two and a half stories among the buildings of an old farm on US 58. An 1876 springhouse '
'and smokehouse, a miller\'s cabin and a service station of 1918 belong to the same farm.',
accn='Private farm at 4161 Wilson Highway. See it from the road only. No visitor hours were found.',
links=[DHR('038-0009','Brookside Farm and Mill'),SURVEY,NR('05001272')],builder='Robert Landreth',archw='named in the state\'s survey of the county',
brick='no',stars='3'),

N('fries-mill-town-va','Fries mill town and dam','Fries','va','town','standing',36.7153,-80.9782,'site','public','drive','','1901–1989',
'A cotton mill town built from nothing on the New River. Colonel Francis H. Fries and W. C. Ruffin founded the Washington Mills '
'Company in 1901, a 39-foot dam was begun that April, and the mill opened in 1903 with about 300 one-story houses for its '
'workers. The mill closed at the end of the 1980s (one history says 1988, another 1989) and has been torn down. Lewis Hine '
'photographed its workers in 1910, and Henry Whitter, a mill hand here, recorded some of the first country music records in 1923.',
look='Rows of small company houses climb the hill above the river. The dam still crosses the New River just upstream and still makes '
'power, beside the bare ground where the mill stood. An open-air market on the site of the depot and the railroad\'s old milepost '
'P 45 mark the start of the New River Trail.',
hook='The mill is gone, but its dam still makes power.',
accn='Town streets and a town parking lot by the trail. The New River Trail is open dawn to dusk. The dam and its powerhouse belong to a '
'power company: look from the bank. The houses are private homes.',
links=[L('National Register form, Fries Boarding Houses (PDF)','https://www.dhr.virginia.gov/wp-content/uploads/2018/04/220-5015_Fries_Boarding_Houses_2007_NRfinal.pdf'),
L('Virginia Tech: the Fries Textile Mill Collection','https://scuablog.lib.vt.edu/2019/08/15/processing-the-fries-textile-mill-collection/'),
L('Appalachian Trail Histories: Fries','https://appalachiantrailhistory.org/items/show/925'),
L('Virginia State Parks: Treasures where the trail begins','https://www.dcr.virginia.gov/state-parks/blog/treasures-where-the-trail-begins'),
L('Blue Ridge Country: the old Fries depot','https://blueridgecountry.com/travel/old_fries_depot/'),
HM(65695,'Fries'),HM(65717,'Fries')],
conf='mixed',th=[36.71527,-80.97698],thn='Town parking by the start of the New River Trail',brick='?',stars='3'),

N('fries-boarding-houses','Fries Boarding Houses','Fries','va','hotel','standing',36.71736,-80.97853,'site','view','drive','','c.1905',
'Twin boarding houses put up about 1905 by the Washington Mills Company for people who came to work in its cotton mill. During the '
'influenza of 1918 they housed the crews who buried the dead. The company sold one of them in 1962.',
look='Two two-story frame houses side by side on the hill above the recreation center, in a plain Colonial Revival style, on stuccoed brick '
'basements. No. 362 is almost unchanged, with a two-level porch on Tuscan columns. No. 364 has vinyl siding.',
accn='362 and 364 Grayson Street. Private: see them from the street.',
links=[L('National Register form (PDF)','https://www.dhr.virginia.gov/wp-content/uploads/2018/04/220-5015_Fries_Boarding_Houses_2007_NRfinal.pdf'),DHR('220-5015','Fries Boarding Houses'),NR('07001139')],
brick='no',stars='2'),

N('fries-recreation-center','Fries Recreation Center','Fries','va','civic','standing',36.71674,-80.97861,'exact','open','drive','','1910',
'The mill company\'s social hall for its workers, built as the Lyceum in 1910 and run as a YMCA from 1923. It grew to hold a movie '
'theater, a library and a bowling alley, much of it added in 1948.',
look='A large hall in the middle of the mill village. Inside are the renovated theater, the town library and lanes for duckpin bowling, '
'the small-ball game that few places still have.',
accn='316 West Main Street. Visitor pages give two different evenings for the music: check before you go.',
links=[L('Visit Southwest Virginia: Historic Fries Theater','https://visitswva.org/attractions/historic-fries-theater/'),
L('Visit Southwest Virginia: Fries Community Center','https://visitswva.org/attractions/fries-community-center-inc/')],
hours='Saturday programs 7 to 9 pm; other hours not found',brick='?',stars='3'),

N('spring-valley-grayson-va','Spring Valley','Fries','va','town','standing',36.73765,-81.06645,'site','view','drive','','c.1790–1950s',
'A farming valley of 4,220 acres that is a National Register historic district. Its buildings run from a log Primitive Baptist church, '
'dated about 1800 or about 1850 and now a barn, to a store of about 1896 that also held the post office and an Odd Fellows lodge.',
look='The T. C. Vaughan store stands at the crossroads hamlet on Postal Lane. Around it are Ebenezer Methodist Church of about 1884, the '
'vacant Spring Valley Academy of about 1880, a brick house called the O\'Donnell Place and Walnut Hill, a house of about 1790. The log '
'Stephen G. Bourne House of about 1830 has its own listing but stands half a mile up a private road and cannot be seen.',
accn='See it from the public roads. The houses, the store and the farm buildings are private.',
links=[L('National Register form, Spring Valley Rural Historic District (PDF)','https://www.dhr.virginia.gov/VLR_to_transfer/PDFNoms/038-5269_Spring_Valley_RHD_2010_NR_FINAL.pdf'),
DHR('038-5269','Spring Valley Rural Historic District'),DHR('038-0018','Stephen G. Bourne House'),NR('11000062')],
brick='some',stars='3'),

N('fields-dam-mouth-of-wilson','Fields Dam','Mouth of Wilson','va','water','standing',36.60238,-81.31107,'exact','view','drive','','c.1930',
'A dam and power plant put up by the Fields family, who ran the woolen mill at Mouth of Wilson. One history gives 1930 as the year it was '
'finished. The state\'s survey says it was built to power the mill, which is gone.',
look='A low dam right across the New River beside US 58, with white water over its whole length and a building at the road end.',
accn='Look from the roadside. Who owns the dam now, and whether it still makes power, was not found. Keep off the dam and well back from it in a boat.',
links=[SAH(2107,'Mouth of Wilson'),SURVEY],brick='?',stars='3'),

N('fields-store-mouth-of-wilson','Fields Company store and Fields Motor Company','Mouth of Wilson','va','shop','standing',36.58835,-81.33642,'site','view','drive','','c.1900–1922',
'What is left of the company village at Mouth of Wilson, where a woolen mill was set up in 1884. The Fields Manufacturing Company\'s '
'store and office, of about 1900, once had a soda fountain. The Fields Motor Company opened in 1922: Ford cars came by rail to '
'Troutdale and were put together and sold here.',
look='Two old commercial buildings where US 58 meets Virginia 16. The store is wood and pressed metal with a false front. The two-story car dealership '
'also has a false front, and its roof is carried on bowstring trusses.',
hook='Fords came by train in pieces and were put together here.',
accn='Private: see them from the roads. Whether either is open was not found.',
links=[SAH(2107,'Mouth of Wilson'),SURVEY],brick='no',stars='3'),

N('fields-house-mouth-of-wilson','Fields House','Mouth of Wilson','va','mansion','standing',36.58765,-81.33691,'exact','view','drive','','1884–1906',
'The home of the family who ran the mill at Mouth of Wilson. The back half dates from 1884 and the front from 1906, by E. L. '
'Robbins, who also built the county\'s 1908 courthouse. The family lived here from 1907 to 2009.',
look='A big white wooden Queen Anne house, with projecting gables and bays, on the rise above the crossroads.',
accn='12615 Wilson Highway. Private: see it from the road.',
links=[SAH(2107,'Mouth of Wilson'),L('Sale page with a history of the house','https://ashecountyrealestate.com/blog/historic-fields-mansion-for-sale')],
builder='E. L. Robbins',archw='named by SAH Archipedia',brick='no',stars='3'),

N('davis-bourne-inn-independence','Davis-Bourne Inn','Independence','va','mansion','standing',36.62478,-81.15168,'exact','view','drive','','c.1800 and later',
'A Queen Anne house on a wooded rise at the edge of Independence. A log house of about 1800 is said to be inside it.',
look='A tall wooden house with a three-story corner tower under a domed roof. SAH Archipedia thinks the design came from George F. Barber, the '
'mail-order architect, but gives no proof.',
accn='119 Davis Street. It has been run as an inn; whether it takes guests now was not checked. See it from the drive.',
links=[L('SAH Archipedia: Davis-Bourne Inn','https://sah-archipedia.org/buildings/VA-02-GY4')],brick='no',stars='3'),

N('pear-tree-store-independence-va','Pear Tree store','Independence','va','shop','standing',36.62214,-81.15265,'exact','view','drive','','c.1890',
'A one-story wooden store of about 1890, a rare small example of Gothic Revival on a main street, a few steps from the old courthouse.',
look='Board-and-batten walls under a steep roof, with deeply scalloped boards hanging along the edge of the gable.',
accn='122 West Main Street. See it from the sidewalk. What is in it now was not checked.',
links=[SAH(2102,'Independence')],brick='no',stars='2'),

N('mount-carmel-church-school-fries','Mount Carmel Church and School','Fries','va','worship','standing',36.69841,-81.05797,'site','view','drive','','c.1897',
'A one-room church that local people built about 1897 on the bank of Elk Creek and also used as their public school. A flood in 1944 '
'damaged it, and a notch cut in a corner board shows how high the water came. Regular use ended in the 1980s.',
look='A small white-boarded building, about 35 feet by 25, set on massive rough stones ten feet from a gravel road. The original '
'pews and wide floorboards are still inside, and there is a privy of about 1950.',
hook='A notch in the corner board marks the flood.',
accn='1759 Clito Road, a gravel road. See it from the road. No open hours were found.',
links=[L('Virginia Department of Historic Resources: preliminary form, 2024 (PDF)','https://www.dhr.virginia.gov/wp-content/uploads/2024/11/038-5392_Mt.Carmel_Ch_2024_PIF_for_WEB.pdf')],
brick='no',stars='3'),

N('bald-rock-church-grayson-va','Bald Rock Methodist Church','Independence','va','worship','standing',36.70004,-81.31275,'exact','view','drive','','c.1905',
'A country church of about 1905 that the state\'s survey counts among the best preserved in the county.',
look='A plain wooden church with a belfry, alone in a meadow at a bend of a gravel road.',
accn='Roberts Cove Road. See it from the road. Service times were not found.',
links=[SURVEY],brick='no',stars='2'),

N('flat-rock-church-independence-va','Flat Rock Church','Independence','va','worship','standing',36.64174,-81.11006,'exact','view','drive','','1889 and later',
'The congregation was founded in 1889 and built its church straight on a bare outcrop of rock, which gave it the name.',
look='A small church in a clearing in the woods with naked gray rock all round it, stained glass in the windows and a roof of pressed metal shingles.',
hook='It stands on bare rock.',
accn='Silver Hill Road. See it from the road. Service times were not found.',
links=[SURVEY],brick='?',stars='3'),

N('saddle-creek-primitive-baptist','Saddle Creek Primitive Baptist Church','Independence','va','worship','standing',36.62284,-81.22449,'exact','view','drive','','c.1900',
'The meeting house of a Primitive Baptist congregation that dates from 1842. The building is from about 1900.',
look='A plain wooden building on stone piers, with two double doors in the front, beside its graveyard on US 58 and just west of Brookside mill.',
accn='On Wilson Highway (US 58), with a paved turnout. See it from outside. Meeting days were not found.',
links=[SURVEY,L('New River Notes: Saddle Creek church','https://www.newrivernotes.com/?p=777')],brick='no',stars='2'),

N('grayson-highlands-homestead','Grayson Highlands homestead cabins','Mouth of Wilson','va','farm','standing',36.6288,-81.4795,'site','open','walk','','c.1900–1973',
'Mountain cabins gathered in a state park below Mount Rogers. The Weavers Cabin is of logs cut in 1902. The Spencer Cabin, by '
'John Calvin Ingram in the early 1900s, was moved here, and so was the Pendry family\'s cabin, in 1973.',
look='Log cabins, a spring house, a cane mill and a stone bridge in a clearing by the picnic area. The Weavers Cabin is hemlock and yellow poplar outside '
'and chestnut inside.',
accn='Grayson Highlands State Park, 829 Grayson Highland Lane. Parking fee of $7. Whether the cabins are open inside depends on the season and was not checked.',
links=[L('Grayson Highlands State Park','https://www.dcr.virginia.gov/state-parks/grayson-highlands'),HM(162840,'Grayson Highlands homestead'),HM(162842,'Grayson Highlands homestead'),HM(162843,'Grayson Highlands homestead')],
hours='Park open daily 8 am to 10 pm',brick='no',stars='3'),

N('grant-school-goodwill-grange','Old rock school (Goodwill Grange)','Grant','va','school','standing',36.66076,-81.39884,'exact','open','drive','','date not found',
'The old stone school at Grant. The Goodwill Grange, a farmers\' society set up here in 1959, took it over as its hall.',
look='A stone building beside the road with open pasture behind it. Part of it is a community computer room.',
accn='840 Grange Hall Road. The year it was built was not found.',
links=[L('Grayson County: the Historic Goodwill Grange Hall','https://graysoncountyva.com/business/the-historic-goodwill-grange-hall')],
hours='Computer center Mon to Fri 11 to 5',brick='no',stars='2'),

N('mount-rogers-school-whitetop','Mount Rogers School','Whitetop','va','school','standing',36.59344,-81.53407,'site','view','drive','','c.1932',
'A four-room mountain school of about 1932 whose walls are tumbled rocks from the creek, hauled up by horse and sled. A large brick '
'addition of the 1950s was pulled down in 2022. The school closed in 2010 or 2011: two sources differ.',
look='Walls of round creek stones, and a second building that was the school\'s storehouse, in a wide lawn between the road and the creek. '
'There are plans to make it a music and craft center.',
hook='Its walls came out of the creek by horse and sled.',
accn='On US 58 at Whitetop, west of Grayson Highlands State Park. It was unoccupied when last described: see it from outside.',
links=[L('Virginia Outdoors Foundation: Mount Rogers School','https://www.vof.org/2022/10/10/mount-rodgers-school-grayson-county/'),
L('Virginia Tech: study for a music and craft center (PDF)','https://cece.vt.edu/content/dam/cece_vt_edu/projects/Feasibility%20Assessment%20of%20Western%20Grayson%20Music%20and%20Craft%20Center.pdf')],
conf='mixed',brick='no',stars='3'),

N('matthews-farm-museum-galax','Matthews Living History Farm Museum','Galax','va','farm','standing',36.62522,-80.95316,'exact','open','drive','','c.1900',
'A small mountain farm with a house of about 1900, kept as a museum of how families here lived and worked.',
look='A farmhouse under restoration, a barn, a blacksmith\'s shop and a spring house in a fold of pasture and woods.',
accn='476 White Pine Road, a few miles west of Galax. It closes for the winter: the museum\'s page says when it opens again.',
links=[L('Matthews Farm Museum: our story','https://matthewsfarmmuseum.org/our-story'),L('Matthews Farm Museum: visiting','https://matthewsfarmmuseum.org/?p=67')],
hours='Tue to Sat 10 to 4 in season; closed from November 21, 2026',brick='?',stars='2'),

N('comers-rock-ccc-shelter','Comers Rock shelter and overlook','Elk Creek','va','park','standing',36.76352,-81.22346,'site','open','drive','','1930s',
'A log picnic shelter with a big stone fireplace, built by the Civilian Conservation Corps on top of Iron Mountain. A fire tower once '
'stood on the rock close by, and people tell two different stories of how it got its name.',
look='The shelter stands by a small campground at about 3,800 feet. A short path climbs to the overlook at 4,035 feet, where the tower was. The tower is gone.',
accn='Jefferson National Forest, on Forest Road 57, four miles of gravel from US 21.',
links=[L('Recreation.gov: Comers Rock Campground','https://www.recreation.gov/camping/campgrounds/256934'),L('Appalachian Trail Histories: Comers Rock','https://appalachiantrailhistory.org/items/show/956')],
hours='Mid April to late October',builder='Civilian Conservation Corps',archw='named by the Forest Service',brick='no',stars='3'),

N('phipps-store-fox-va','Phipps Store and Fox Post Office','Fox','va','shop','standing',36.60946,-81.29424,'site','view','drive','','c.1900',
'The store and post office of the crossroads settlement of Fox, put up about 1900. It kept trading until the 1980s.',
look='A two-story wooden store at the fork of the roads, with fields on every side.',
accn='Private and no longer a store: see it from the road.',
links=[SURVEY],brick='no',stars='2'),

N('troutdale-va-boom-town','Troutdale','Troutdale','va','town','standing',36.7021,-81.4405,'site','public','drive','','1904–1934',
'A mountain boom town that has almost emptied. The railroad came in 1904 and factories for chairs and furniture followed, until a history written in 1953 could count 2,500 people or more. '
'Around 1920 the sugar crop failed in Cuba, the furniture orders were cancelled, the bank closed in March 1921, and the tracks were taken up in 1934. '
'The writer Sherwood Anderson\'s house, Ripshin, is nearby.',
hook='A failed sugar crop in Cuba broke this town.',
look='A thin line of buildings along Virginia 16. The state\'s survey named the Midway Hotel of 1906, a drugstore, a produce building of about 1910, a '
'concrete bank of 1912, a Baptist church of 1911 and a Methodist church of 1917. The survey was in 2002, and what still stands was not checked one by one.',
accn='See it from the public road. The buildings are private.',
links=[SURVEY,L('New River Notes: a history of Troutdale','https://www.newrivernotes.com/history-of-troutdale-virginia/')],
brick='?',stars='2'),

# next door: Galax and the New River Trail
N('rex-theater-galax','Rex Theater','Galax','va','theatre','standing',36.66185,-80.92395,'site','open','drive','','1938',
'A movie house of 1938 that is now a hall for bluegrass and old-time music and the home of the radio show Blue Ridge Backroads.',
look='A front of white glass panels with stepped black glass borders and a small round window. A neon sign in red, black and white, topped by a crown, stands over the V-shaped marquee.',
accn='113 East Grayson Street, with street parking. Check the date of the next show first.',
links=[SAH(1816,'Rex Theater')],hours='Friday evening concerts',brick='?',stars='3'),

N('downtown-galax','Downtown Galax','Galax','va','town','standing',36.6616,-80.9246,'site','public','walk','','1906 and later',
'The business streets of Galax, a National Register historic district of 67 buildings. The best row is ten two-story brick buildings on the 100 block of West Grayson Street, put up between about 1900 and the 1940s.',
look='The old Vass Kapp Hardware of 1906 has arched windows and an entrance cut across the corner under a column. The Mountain Loan Building of 1925, 117 West Grayson, is '
'faced in buff glazed brick with prism glass over the windows.',
accn='See it from the public sidewalks. Street parking.',
links=[SAH(1815,'Downtown Galax'),DHR('113-5001','Galax Commercial Historic District'),NR('02000593')],
brick='some',bcol='mixed',stars='2'),

N('gordon-felts-house-galax','Gordon C. Felts House','Galax','va','mansion','standing',36.66468,-80.92654,'site','view','drive','','1930',
'A Spanish-style mansion of 1930 in a mountain furniture town, by the architects Garry and Sheffey of Bluefield, West Virginia.',
look='A stuccoed house of two and a half stories under a red clay-tile roof, with a bluestone terrace, a pergola and heavy Doric columns.',
accn='404 North Main Street. Private: see it from the street.',
links=[DHR('113-5002','Gordon C. Felts House'),NR('01001572'),L('Wikipedia: Gordon C. Felts House','https://en.wikipedia.org/wiki/Gordon_C._Felts_House')],
arch='Garry and Sheffey',archw='named by the Virginia Department of Historic Resources',brick='no',bcol='maybe',stars='3'),

N('rosenwald-felts-school-galax','Rosenwald-Felts School','Galax','va','school','standing',36.6690,-80.9109,'exact','view','drive','','1926–1969',
'A school for Black children built in 1926 with help from the Rosenwald Fund. It was made to the fund\'s two-teacher plan, enlarged in 1956 and '
'closed in 1969.',
look='A brick school on a stone foundation at the end of a short road. The addition of 1956 wraps round two sides and part of a third.',
accn='105 Rosenwald Felts Drive. It is a community center and a Head Start school: see it from outside.',
links=[DHR('113-5041','Rosenwald-Felts School'),HM(304871,'Rosenwald-Felts School')],brick='?',stars='2'),

N('byllesby-dam-powerhouse','Byllesby Dam and powerhouse','Byllesby','va','water','standing',36.78605,-80.93408,'exact','view','walk','','1911–1912',
'One of a pair of early power dams on the New River, built in 1911 and 1912 by crews that included many Italian immigrants. The other, Buck Dam, '
'is three miles downstream.',
look='A concrete dam 528 feet long and 44 feet high with an old brick powerhouse at one end. The New River Trail, on the old railroad bed, passes '
'right beside it.',
accn='See it from the New River Trail, a state park open dawn to dusk. There is trail parking about a mile upstream. The dam and plant are closed to '
'the public. This part of the trail was shut for flood repairs in 2025: check with the park first.',
links=[SAH(1825,'Byllesby and Buck dams'),HM(162872,'Byllesby Dam'),L('Library of Virginia: Byllesby Dam photographs','https://multipleexposure.virginiamemory.com/2011/05/18/byllesby-dam-photograph-collection/'),
L('New River Trail State Park','https://www.dcr.virginia.gov/state-parks/new-river-trail')],
th=[36.77352,-80.93646],thn='New River Trail parking at Byllesby',brick='some',stars='3'),

N('fries-junction-trestle','Fries Junction trestle','Fries','va','rail','standing',36.76022,-80.95619,'exact','public','hike','','date not found',
'The longest bridge on the New River Trail, 1,089 feet from end to end. It carried the railroad over the New River where the branch from Fries '
'met the line from Galax, and it is now part of a state park.',
look='A long, low railroad bridge, straight across the river and its gravel bars, with a deck for walkers, bicycles and horses. There is no road to it.',
hook='Walk 1,089 feet of railroad bridge over the New River.',
accn='New River Trail State Park, open dawn to dusk. The branch from Fries to the junction is 5.5 miles each way. Parts of the trail close for bridge '
'and flood repairs: check with the park first.',
links=[L('New River Trail State Park','https://www.dcr.virginia.gov/state-parks/new-river-trail'),L('Virginia State Parks: the trail\'s trestles','https://www.dcr.virginia.gov/insights/preserving-the-trestles-of-new-river-trail-state-park'),
L('Virginia State Parks: visiting the trail','https://www.dcr.virginia.gov/state-parks/blog/visit-new-river-trail-part-2')],
th=[36.71527,-80.97698],thn='Town parking at Fries, the start of the trail',brick='no',stars='3'),

# courthouse squares elsewhere in Virginia
N('russell-county-courthouse-lebanon-va','Russell County Courthouse','Lebanon','va','gov','standing',36.90125,-82.07935,'exact','view','drive','','1874–1875',
'The courthouse of 1874 and 1875 replaced one that burned in 1872. The columns of its porch are said to have been saved from the ruins. Felix Grundy Ketron was the builder.',
look='A red brick courthouse with a tall columned porch and a clock cupola on Main Street, with wings of 1891, 1905, 1922 and 1958.',
hook='Its columns came through the fire that destroyed the last courthouse.',
accn='53 East Main Street. Open for county business on working days; look at the outside at any time.',
links=[SAH(2604,'Russell County Courthouse'),L('Virginia Association of Counties: Russell County\'s courthouse','https://www.vaco.org/county-connections/visit-russell-county-and-the-russell-county-historic-courthouse/')],
builder='Felix Grundy Ketron',archw='named by the Virginia Association of Counties and SAH Archipedia',brick='yes',bcol='red',stars='3'),

N('staunton-city-hall-opera-house','Old Opera House (Staunton city offices)','Staunton','va','theatre','standing',38.14983,-79.07122,'exact','view','drive','','c.1870–1920s',
'Built as a hall and opera house, in 1869 and 1870 by one account and about 1877 by another. The city bought it in 1878, and it has served as the city hall and since 1993 as a court.',
look='A deep hall behind a later front by the Staunton architect T. J. Collins\'s firm. The National Register form dates that front to 1927, and two other accounts to 1929 and 1930.',
accn='113 East Beverley Street, in the middle of downtown. See it from the sidewalk.',
links=[L('Courthouses.co: Staunton','https://courthouses.co/?p=97171')],
arch='T. J. Collins & Son',archw='the later front, named in the National Register form for the Beverley district',conf='mixed',brick='?',stars='2'),

N('rouss-city-hall-winchester','Rouss City Hall','Winchester','va','gov','standing',39.18410,-78.16437,'exact','view','drive','','1900–1901',
'A grand city hall named for the merchant Charles Broadway Rouss, a benefactor of Winchester. The Hiram Masonic Lodge laid its cornerstone in May 1900 and it opened in March 1901. '
'It cost about $62,000.',
look='A large hall of pale yellow and white brick by Frank H. Jackson of Washington. An auditorium with 770 seats was once upstairs.',
accn='15 North Cameron Street. City offices, open on working days. Look at the outside at any time.',
links=[L('City of Winchester: Rouss City Hall','https://www.winchesterva.gov/News-Happenings/About/History/Rouss-City-Hall-History')],
arch='Frank H. Jackson',archw='named by the City of Winchester',brick='no',bcol='buff',stars='3'),

N('old-pittsylvania-clerks-office-chatham','Old Pittsylvania Clerk\'s Office','Chatham','va','gov','standing',36.82623,-79.39966,'site','view','drive','','c.1812',
'The county clerk worked in this little brick building, put up in 1812 or 1813, until the present courthouse opened in 1853. The county historical society restored it in the 1980s.',
look='A one-story L-shaped brick office with a Flemish bond front, on a lane behind the main street.',
accn='16 Court Place. The historical society has a small museum in it; its hours were not found.',
links=[NR('82004580'),SAH(2352,'Chatham'),L('Virginia 250: the clerk\'s office museum','https://va250.org/placestovisit-detail?id=279'),L('Wikipedia: Pittsylvania County Clerk\'s Office','https://en.wikipedia.org/wiki/Pittsylvania_County_Clerk%27s_Office')],
brick='?',stars='2'),

N('fluvanna-old-stone-jail-palmyra','Old Stone Jail','Palmyra','va','jail','standing',37.85993,-78.26437,'exact','ask','drive','','1828–1829',
'The stone jail of Fluvanna County, finished in 1828 or 1829 to a design by John Hartwell Cocke, who also designed the courthouse close by. Enslaved masons did the work, probably Peyton Skipwith and Charles Moss among them.',
look='A small, thick-walled stone jail on the green south of the courthouse. It has been the county historical society\'s museum since 1964.',
accn='14 Stone Jail Street. Tours by arrangement with the historical society. The green is open.',
links=[DHR('032-0040','Fluvanna County Courthouse Historic District'),L('Virginia 250: Old Stone Jail','https://va250.org/placestovisit-detail?id=951')],
arch='John Hartwell Cocke',builder='John G. Hughes; Richard McCary',archw='named in the state\'s history pages',brick='no',stars='3'),

N('hanover-old-stone-jail','Old Stone Jail','Hanover','va','jail','standing',37.76276,-77.36660,'site','view','drive','','c.1835',
'A stone jail of about 1835 beside a courthouse a hundred years older. By 1841 it held criminals and people caught fleeing slavery, while debtors were kept in an older jail that is gone.',
look='A small two-story building of sandstone on the courthouse green. Two cells fill the lower floor, and an iron cell was put in in the 1930s. The old clerk\'s office also stands on the green.',
accn='The green at Hanover Courthouse is open. No hours were found for the inside of the jail.',
links=[L('Hanover County Historical Society: the Old Stone Jail','https://hanoverhistorical.org/oldstonejail.html'),DHR('042-0086','Hanover County Courthouse Historic District'),SAH(962,'Hanover Courthouse')],
conf='mixed',brick='no',stars='3'),

N('louisa-old-jail','Old Louisa County Jail','Louisa','va','jail','standing',38.02430,-78.00339,'site','view','drive','','1818–1868',
'A jail first built in 1818 and rebuilt in 1868 after a fire. It stands almost against the domed courthouse and has belonged to the county historical society as a museum.',
look='A small red brick jail at the southeast corner of the courthouse.',
accn='On the courthouse square. See it from outside. The historical society\'s main museum is at 214 Fredericksburg Avenue, Monday to Friday 10 to 4: ask there about the jail.',
links=[SAH(967,'Louisa County Courthouse')],brick='yes',bcol='red',stars='2'),

N('rappahannock-old-jail-washington-va','Old Rappahannock County Jail','Washington','va','jail','standing',38.71106,-78.15918,'site','view','drive','','1836',
'The county jail of a very small county seat in the Blue Ridge foothills. John W. Fant, a Stafford County carpenter, had the contract, and it was finished in 1836. It took prisoners until 2014.',
look='A brick building of the 1830s with end chimneys and later additions, on the lane behind the courthouse. The county has been repairing its brickwork, windows, roof and porch.',
hook='It held prisoners for 178 years.',
accn='383 Porter Street. Closed inside, and used for storage when last described. See it from the lane.',
links=[L('A history of Washington, Virginia (PDF)','https://washingtonva.gov/wp-content/uploads/2025/11/Washington-Virginia-a-History.pdf'),
L('Rappahannock News, January 2023','https://www.pressreader.com/usa/rappahannock-news/20230112/281663964111067'),SAH(955,'Rappahannock County Courthouse')],
builder='John W. Fant',archw='named in the town\'s history',conf='mixed',brick='?',stars='2'),

N('greensville-bank-building-emporia','Greensville Bank Building','Emporia','va','bank','standing',36.68696,-77.54208,'site','view','drive','','1900',
'A bank finished in 1900 on the corner of the courthouse square, later county offices. Its banking room is lined with pressed tin from the Klugel metal works in the same town.',
look='Outside, a plain two-story brick front painted white. Inside, tin walls and a coffered tin ceiling covered in ornament, with the old vault and its fancy doorway.',
hook='A plain brick box with a room of patterned tin inside.',
accn='On the courthouse square at Main Street. County property: whether visitors can see the room was not found.',
links=[L('National Register form, Greensville County Courthouse Complex (PDF)','https://dhr.am.virginia.gov/wp-content/uploads/2023/03/109-0002_Greensville_County_Courthouse_Complex_1983_Final_Nomination.pdf'),DHR('109-0002','Greensville County Courthouse Complex')],
brick='no',bcol='painted',stars='3'),

N('klugel-sheet-metal-building-emporia','H. T. Klugel sheet metal building','Emporia','va','shop','standing',36.69440,-77.53647,'exact','view','drive','','1914',
'Harry T. Klugel\'s firm made ornament in sheet metal, each piece designed to order, and in 1914 it put up its own front as an advertisement. The state calls it probably the most original '
'use of galvanized architectural metal in Virginia.',
look='A whole storefront of pressed and galvanized metal, with lions\' heads, on an ordinary street. The Klugel shop also made the cornice of the old Merchants and Farmers Bank on South Main Street.',
hook='A metal shop that wore its own work as a front.',
accn='135 East Atlantic Street. See it from the sidewalk. It was later turned into a store.',
links=[DHR('109-0005','H. T. Klugel Architectural Sheet Metal Work Building'),NR('73002208')],
builder='H. T. Klugel',archw='named by the Virginia Department of Historic Resources',brick='?',stars='4'),

N('chesterfield-old-jail','Old Chesterfield County Jail','Chesterfield','va','jail','standing',37.37694,-77.50688,'exact','open','drive','','1892',
'The county\'s jail of 1892, in use until 1962. It stands behind the old courthouse, by a 1980 copy of the first one of 1749.',
look='A small two-story jail with its cells, shown by the historical society along with the museum next to it.',
accn='6813 Mimms Loop, on the old courthouse green. Free parking lots around the green.',
links=[L('Chesterfield Historical Society: museum and jail','https://www.chesterfieldhistory.com/museum-and-jail.html')],
hours='Tue to Fri 10 to 4, Sat 10 to 2',brick='?',stars='2'),
]

PIN_NOTES={
'brookside-mill-independence-va':'Pinned at the farm\'s own address, on the group of roofs just south of US 58; which roof is the mill is not clear from above.',
'fries-mill-town-va':'Pinned at the foot of the village by the trail and the town parking lot. The dam is 800 m west.',
'fries-boarding-houses':'Pinned on the roofs at the listed address on Grayson Street, uphill from the recreation center.',
'fries-recreation-center':'Pinned on the large dark roof of the recreation center.',
'spring-valley-grayson-va':'Pinned on the road at the hamlet, close to the old store\'s address on Postal Lane.',
'fields-dam-mouth-of-wilson':'Pinned on the line of white water across the river.',
'fields-store-mouth-of-wilson':'Pinned at the junction, beside its largest old roof. The two buildings stand on either side of the road.',
'fields-house-mouth-of-wilson':'Pinned on the big white-roofed house.',
'davis-bourne-inn-independence':'Pinned on the many-gabled roof at the top of the drive.',
'pear-tree-store-independence-va':'Pinned on the small roof between two larger buildings on West Main Street.',
'mount-carmel-church-school-fries':'Pinned at the address, under trees on the west side of the road; the roof shows only faintly from above.',
'bald-rock-church-grayson-va':'Pinned on the pale roof at the bend of the road.',
'flat-rock-church-independence-va':'Pinned on the roof beside the bare rock.',
'saddle-creek-primitive-baptist':'Pinned on the roof beside the graveyard.',
'grayson-highlands-homestead':'Pinned in the clearing with the small cabin roofs.',
'grant-school-goodwill-grange':'Pinned on the building at the Grange\'s address.',
'mount-rogers-school-whitetop':'Two buildings stand on the lawn. The pin is on the western one, whose size fits the four-room school better.',
'matthews-farm-museum-galax':'Pinned on the farmhouse at the museum\'s address.',
'comers-rock-ccc-shelter':'Pinned at the mapped picnic area in thick woods; the shelter\'s roof does not show from above.',
'phipps-store-fox-va':'Pinned on the building at the fork of the roads, opposite a house.',
'troutdale-va-boom-town':'Pinned at the middle of the village.',
'rex-theater-galax':'Pinned at the theater\'s street address.',
'downtown-galax':'Pinned near the corner of Main and Grayson Streets.',
'gordon-felts-house-galax':'Pinned at the house\'s street address.',
'rosenwald-felts-school-galax':'Pinned on the school\'s long roof.',
'byllesby-dam-powerhouse':'Pinned on the white-roofed powerhouse at the end of the dam.',
'fries-junction-trestle':'Pinned on the bridge over the river.',
'russell-county-courthouse-lebanon-va':'Pinned on the courthouse at its street address.',
'staunton-city-hall-opera-house':'Pinned on the deep dark roof on the north side of the street.',
'rouss-city-hall-winchester':'Pinned on the city hall\'s roof.',
'old-pittsylvania-clerks-office-chatham':'Pinned at the street address, in a tight group of small buildings.',
'fluvanna-old-stone-jail-palmyra':'Pinned on the small roof south of the courthouse.',
'hanover-old-stone-jail':'Pinned on the small tall building southeast of the courthouse, the one that best fits the jail; no map names it.',
'louisa-old-jail':'Pinned on the small roof at the southeast corner of the courthouse.',
'rappahannock-old-jail-washington-va':'Pinned at the address the county gives for the jail.',
'greensville-bank-building-emporia':'Pinned on the roof at the northwest corner of the courthouse square.',
'klugel-sheet-metal-building-emporia':'Pinned on the building at the street address.',
'chesterfield-old-jail':'Pinned on the small roof behind the old courthouse.',
}
