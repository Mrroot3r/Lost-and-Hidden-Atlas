#!/usr/bin/env python3
# Brooks County, Georgia (Quitman, Dixie, Grooverville, Morven, Barney), and eleven old jails, city halls, courthouses and a store
# elsewhere in Georgia that waited in the leads, batch ga_lmwt, December 27, 2026. Sources: National Register forms, Vanishing
# Georgia, the Historical Marker Database, the Georgia Trust, WWALS Watershed Coalition, Valdosta State University's collections,
# courthouses.co, Explore Georgia and the counties' own pages. Pins looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NRHP(r): return L('National Register nomination','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/%s_text'%r)
def CC(p,t): return L('Courthouses.co: '+t,'https://courthouses.co/?p=%d'%p)
def VG(s,t): return L('Vanishing Georgia: '+t,'https://vanishinggeorgia.com/'+s)
def HM(m,t): return L('Historical Marker Database: '+t,'https://www.hmdb.org/m.asp?m=%d'%m)
def UNF(n,t): return L('University of North Florida architecture collection: '+t,'https://digitalcommons.unf.edu/historical_architecture_main/%d'%n)
def VSU(n,t): return L('Valdosta State University archives: '+t,'https://dlg.usg.edu/record/valdosta_col10428-5487_%d'%n)
QD=L('National Register nomination, Quitman Historic District','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/82002388_text')
WQ=W('Quitman, Georgia')

BATCH={'key':'ga_lmwt','label':'Georgia: Brooks County and leads','added':'2026-12-27 02:26'}

PLACES=[
N('spook-bridge-quitman-ga','Spook Bridge','Quitman','ga','bridge','ruins',30.7898,-83.45168,'exact','boat','boat','','c. 1920',
'An abandoned concrete arch bridge over the Withlacoochee River on the old road between Quitman and Valdosta, covered in graffiti and left to the woods. '
'It was built about 1920; the exact year is not known. In the mid-1940s a gas truck tore away 50 to 100 feet of the railing, and it was never put back. '
'The highway was moved, both ends were blocked, and ghost stories filled the gap.',
look='Open concrete arches standing in the river, with a stretch of railing missing on the deck. From below, on the water, the arches show best.',
hook='A gas truck took out the railing in the 1940s and nobody ever replaced it.',
accn='The deck and the old road to it are closed, and the sheriff has arrested people for trespassing, so do not walk in. The river is a public paddling trail, '
'and paddle trips come down to the bridge from the Troupville Boat Ramp on the Little River; the next public ramp downstream is Knights Ferry. The bank just below the bridge '
'belongs to a timber company, which has opened it for a few organized trips only. Expect shoals and fallen trees in the river.',
links=[W('Spook Bridge'),L('WWALS Watershed Coalition: hike to Spook Bridge, 2017','https://www.wwals.net/blog/2017/11/13/hike-spook-bridge-2017-11-11/'),L('WWALS Watershed Coalition: Troupville to Spook Bridge by boat','https://wwals.net/?p=48135'),L('WWALS Watershed Coalition: river water trail','https://wwals.net/water-trails/wlrwt')],
conf='mixed',brick='no',stars='4',starsw='graffiti-covered arches in the river, closed since the road moved'),

N('blue-springs-resort-quitman-ga','Blue Springs (Wade Spring) resort','Quitman','ga','water','ruins',30.789789,-83.455695,'site','view','drive','','c. 1900s',
'In the early 1900s this was a resort: a small hotel, cottages, a railroad spur and its own depot, all for one blue spring beside the Withlacoochee. '
'In November 1903 about 15 million gallons of water a day came out of it. The spring was ruined before the 1960s, and the story is that someone used dynamite.',
look='Broken pool walls and the remains of a canopy beside the culvert on the old road. The hotel, cottages and depot are gone.',
hook='A spring resort that lost its spring.',
accn='On private land; the spring itself needs the owner\'s permission. What can be seen is seen from Blue Springs Road, the old highway that ends at Spook Bridge.',
links=[L('WWALS Watershed Coalition: Wade Spring, 2017','https://wwals.net/2017/05/28/wade-spring-2017-05-21/'),L('WWALS Watershed Coalition: Blue Spring, 1903 and 1911 accounts','https://wwals.net/2016/04/02/blue-spring-and-mcintyre-spring-withlacoochee-river-brooks-county-ga-1903-11/')],
brick='?',stars='2'),

N('quitman-historic-district-ga','Quitman','Quitman','ga','town','standing',30.78503,-83.55885,'area','public','walk','','1859',
'Two avenues 132 feet wide cross in the middle of this small county seat, both with trees and grass down the center, just as the county surveyor Jeremiah Wilson drew them in 1859. '
'Fires in 1869, 1875 and 1897 took the wooden stores, and the brick blocks that followed came partly from two brickyards in town. '
'In August 1864 four men, John Vickery and three enslaved men named Nelson, George and Sam, were executed here for planning a slave uprising. The marker for them stands downtown.',
look='Water oaks hung with Spanish moss along North Court Street, brick fronts of the 1880s to 1910s with iron columns and pressed-metal cornices, a stained glass awning of 1912 at the old Quitman Jewelry Company, '
'the Royal Cafe of 1913 and the town\'s own opera house of 1887 at 220 East Screven Street, now city offices. Many of the brick fronts are painted, and some stand empty.',
hook='Quitman still has the double avenues of 1859, trees and all.',
accn='Public streets, best on foot. Screven Street is US 84 and carries trucks. The houses are private.',
links=[QD,HM(40368,'Civil War Slave Conspiracy'),WQ,VG('2009/05/19/royal-cafe-1913-quitman/','Royal Cafe'),VG('2017/02/19/commercial-block-quitman/','commercial block')],
brick='?',stars='3'),

N('first-presbyterian-church-quitman-ga','First Presbyterian Church','Quitman','ga','worship','standing',30.78611,-83.5603,'exact','view','walk','','1909',
'A small domed church with a temple front, across the street from the back of the courthouse. '
'James Pierpont, who wrote "Jingle Bells", played the organ for this congregation; he died before the present church went up in 1909.',
look='Pale rust-colored brick, four white columns across the front and a green metal dome. Interior not checked.',
hook='The man who wrote "Jingle Bells" was organist for this congregation.',
accn='Look from the street. No service times checked.',
links=[VG('2015/11/06/first-presbyterian-church-1909-quitman/','First Presbyterian Church'),L('Waymarking: First Presbyterian Church, Quitman','https://www.waymarking.com/waymarks/WMG4YM_1909_First_Presbyterian_Church_Quitman_GA'),WQ],
brick='yes',bcol='red',stone='First Presbyterian Church Erected 1909',stonew='The cornerstone as quoted on the Waymarking page',stars='3'),

N('brooks-county-museum-quitman-ga','Brooks County Museum (old library)','Quitman','ga','library','standing',30.78559,-83.55879,'exact','open','walk','','1933',
'Quitman\'s library of 1933, designed by the Valdosta architect Lloyd Greer, was saved by 13 civic clubs and is now the county museum. '
'The garden beside it remembers Betty Sheffield, the Quitman woman the Betty Sheffield Supreme camellia is named for, and holds about 30 camellia bushes. The Register form gives 1945 for the building.',
look='The garden has a life-size bronze of Betty Sheffield, and the museum inside keeps Civil War things and family history records.',
hook='A life-size bronze of the woman behind a famous camellia.',
accn='121 North Culpepper Street, telephone (229) 263-6000. The garden is open in daylight.',hours='Tue to Fri 1 to 4 pm; garden in daylight',
links=[UNF(2857,'old library, Quitman'),L('American Camellia Society: Betty Sheffield Memorial Garden','https://americancamellias.com/gardens-nurseries/american-camellia-trail-gardens/camellia-trail-gardens-by-state/georgia/betty-sheffield-memorial-garden'),QD],
conf='mixed',brick='?',arch='Lloyd Greer',archw='The University of North Florida architecture collection and the National Register form',stars='2'),

N('merchants-and-farmers-bank-quitman-ga','Merchants and Farmers Bank','Quitman','ga','bank','standing',30.78515,-83.5577,'site','view','walk','','1898',
'A narrow bank of 1898 with a stone front in a row of brick stores. Its three pointed windows upstairs belong on a chapel more than on a bank. '
'It was the First National Bank from 1905.',
look='Two stories, granite and marble on the front, an arcade of three pointed windows above. The ground floor has been altered. Interior not checked.',
hook='Three church windows over a bank door.',
accn='312 East Screven Street; look from the sidewalk.',
links=[L('Valdosta State University archives: Merchants and Farmers Bank','https://vtext.valdosta.edu/xmlui/handle/10428/6783'),UNF(2199,'Merchants and Farmers Bank'),QD],
brick='?',stars='2'),

N('quitman-free-press-building-ga','Old library (Quitman Free Press building)','Quitman','ga','library','standing',30.78475,-83.56129,'exact','view','walk','','1880',
'A two-story brick house of books with a porch running all the way round the upper floor. It cost $1,000, was built of brick fired in town, and the library opened upstairs on January 31, 1880. '
'The first librarian was Lillie Pierpont, daughter of the man who wrote "Jingle Bells". It has since been known as the Quitman Free Press building, after the town newspaper.',
look='A second-floor veranda circles the whole building. Timbers inside are hewn by hand.',
hook='The daughter of the "Jingle Bells" composer lent out the books here.',
accn='202 West Screven Street; look from the sidewalk.',
links=[VSU(6793,'Brooks County Library building'),UNF(2873,'Quitman Free Press'),WQ],
apart='brooks-county-museum-quitman-ga: this is the library building of 1880, the other is its successor of 1933 two blocks east',brick='?',stars='3'),

N('hotel-general-quitman-ga','Hotel General Quitman','Quitman','ga','hotel','standing',30.78524,-83.55705,'exact','view','walk','','1927–1928',
'When the Hotel Marie burned in 1926, Quitman put up this three-story brick hotel of 52 rooms on the same spot. It cost $100,000 and opened early in 1928.',
look='Three stories of brick at the corner of East Screven Street. What it is used for now was not found.',
hook='52 rooms, built on the ashes of the Hotel Marie.',
accn='400 East Screven Street; look from the sidewalk.',
links=[VSU(6784,'Hotel General Quitman'),QD],
brick='?',stars='2'),

N('quitman-post-office-ga','Quitman Post Office','Quitman','ga','post','standing',30.78512,-83.55663,'exact','open','walk','','1916',
'A small-town post office of about 1916 that the government built to impress: red brick, a marble cornice and pilasters topped with carved acanthus leaves. It cost $50,000 and is still the post office.',
look='Arched windows, a stone base, tooth-like blocks under the marble cornice and old iron lampposts.',
accn='410 East Screven Street; a working post office.',hours='?',
links=[L('Valdosta State University archives: Quitman Post Office','https://vtext.valdosta.edu/items/60a0c292-50ad-4cf0-9c11-00968f7e16b9'),UNF(3980,'Quitman Post Office')],
brick='yes',bcol='red',stars='2'),

N('bentley-house-quitman-ga','Bentley House','Quitman','ga','house','standing',30.78481,-83.56435,'exact','view','walk','','c. 1860',
'The merchant Benjamin Bentley had this Greek Revival house built about 1860, when the town was a year old. The Georgia Trust gives the design to the architect John Wind; an owner\'s historian called that most likely. '
'It took more than ten years to restore and won a Georgia Trust award in 2025. Another survey dates it about 1865.',
look='A Greek Revival house with Palladian touches, rebuilt porches and nine-over-nine windows. Inside, the doors are painted to look like a finer wood.',
hook='Built when Quitman was one year old.',
accn='508 West Screven Street. A private home; look from the sidewalk.',
links=[L('Georgia Trust: Bentley House award','https://www.georgiatrust.org/preservation-awards/bentley-house/'),VG('2019/10/12/bentley-house-circa-1860-quitman/','Bentley House'),L('Valdosta State University archives: Bentley House','https://vtext.valdosta.edu/items/8d1d3e9f-c336-415a-b6d7-5a389540f1c6')],
conf='mixed',brick='?',stars='3'),

N('harris-ramsey-norris-house-quitman-ga','Harris-Ramsey-Norris House','Quitman','ga','house','standing',30.78669,-83.56821,'exact','view','walk','','c. 1860–1870',
'A one-story Greek Revival cottage that may be the oldest house in Quitman. One account says about 1860; the National Register form says about 1870.',
look='A steep triangular porch roof on four square posts in front of a low cottage.',
accn='1004 West Lafayette Street. A private home; look from the street.',
links=[NRHP('08000832'),VG('2019/10/12/harris-ramsey-norris-house-circa-1860-quitman/','Harris-Ramsey-Norris House')],
conf='mixed',brick='?',stars='2'),

N('branch-house-quitman-ga','Branch House','Quitman','ga','house','standing',30.78757,-83.56047,'exact','view','walk','','1937',
'A large brick house by the architects Hentz, Reid and Adler, empty for more than 25 years. On December 17, 1937, Lee and Jamie Branch were shot dead here at the breakfast table by her brother, '
'who was found insane and sent to the state hospital at Milledgeville.',
look='Old trees and a corner lot on North Court Street. The house was derelict when last written about in 2023. Later owners said they mean to restore it.',
hook='Two people were shot at breakfast here in 1937.',
accn='402 North Court Street. Private and unsafe inside; look from the street.',
links=[VG('2023/12/21/the-1937-murders-that-shocked-quitman/','the 1937 murders')],
brick='?',arch='Hentz, Reid & Adler',archw='Vanishing Georgia\'s caption; a later owner says there that the plans are kept at Georgia Tech',stars='3'),

N('walker-street-school-quitman-ga','Walker Street School','Quitman','ga','school','ruins',30.7881,-83.56212,'exact','view','walk','','1930',
'The architect Lloyd Greer gave Quitman a long red brick school with an arcaded entrance and a roof of red clay tile. It burned on June 20, 2025, and investigators suspected arson. The Register form also gives 1937 as its date.',
look='The burned shell of the school as of the summer of 2025. Whether the walls still stand has not been checked since, and older satellite pictures show it whole, with its red roof.',
hook='Lost to fire in June 2025.',
accn='A burned building; stay out and look from the street.',
links=[VG('2025/06/23/quitmans-historic-walker-street-school-lost-to-fire/','lost to fire'),L('WTXL: Walker Street School destroyed by fire','https://www.wtxl.com/bainbridge/historic-walker-street-school-in-quitman-destroyed-by-fire'),VG('2019/10/14/walker-street-school-1930-quitman/','before the fire'),QD],
conf='mixed',brick='yes',bcol='red',arch='Lloyd Greer',archw='The National Register form for the district and Vanishing Georgia',stars='2'),

N('west-end-cemetery-quitman-ga','West End Cemetery','Quitman','ga','burial','standing',30.78454,-83.56679,'exact','public','walk','','1859',
'The town cemetery of 1859 lies behind an ornate iron fence and gate of 1873, under water oaks and camellias. Confederate soldiers were buried here in the last year of the war, 17 of them unknown. '
'On Memorial Day in 1871, orphans from a Confederate home in Mississippi came to the service, and one of them found her father\'s grave by chance.',
look='The cast iron fence and gate on the highway, then old family plots in deep shade.',
hook='A visiting orphan found her own father\'s grave here in 1871.',
accn='On US 84 west of downtown. The marker says the local chapter of the Daughters of the Confederacy owns and keeps it. Go by day; opening hours not found.',
links=[HM(26978,'Quitman\'s West End Cemetery'),VG('2018/02/27/west-end-cemetery-quitman/','West End Cemetery')],
brick='?',stars='3'),

N('bethel-ame-church-quitman-ga','Bethel A.M.E. Church','Quitman','ga','worship','standing',30.77672,-83.56108,'exact','view','walk','','1903',
'A Black Methodist congregation that began in 1866, the year after the war, dedicated this church in August 1903. Its two front towers are of different heights.',
look='Two uneven towers over the front. The walls were covered in stucco in 2016. Interior not checked.',
accn='Look from the street. No service times found.',
links=[VG('2024/06/28/bethel-a-m-e-church-1903-quitman/','Bethel A.M.E. Church')],
brick='no',bcol='maybe',stars='2'),

N('henry-gray-turner-house-quitman-ga','Henry Gray Turner House','Quitman','ga','mansion','standing',30.7786,-83.54913,'exact','view','drive','','c. 1895',
'A congressman ordered his house by mail. Henry Gray Turner built it about 1895 from plans signed by Munn and Company of New York, the publishers of Scientific American, who sold house designs through their magazine. '
'It came with speaking tubes between the rooms.',
look='A rambling shingled house with a porch wrapped round it on paired columns, set deep in 20 acres of trees, with a carriage house that has diamond-paned windows. Mantels inside are of bare firebrick or glazed tile, as the 1979 form describes them.',
hook='House plans by mail order from Scientific American.',
accn='1000 Old Madison Road. A private home when it was listed, far back in the trees; little or nothing shows from the road. Do not go in without permission.',
links=[NRHP('80000977')],
brick='no',fireb='mantels featuring exposed firebrick or glazed tile',arch='Munn & Company',archw='The National Register form: the plans carry the firm\'s name',stars='3'),

N('bethlehem-primitive-baptist-church-quitman-ga','Bethlehem Primitive Baptist Church and Cemetery','Quitman','ga','worship','ruins',30.76799,-83.59836,'exact','view','drive','','1861',
'Bare cypress boards, never painted, made this country church of about 1861 a rare thing to come across. The congregation dates from 1834. '
'A storm opened the roof in 2023, and a visitor reported at the end of 2024 that falling trees had destroyed the building in a hurricane. The cemetery remains.',
look='Fifty-two visible graves in the woods and a sycamore said to have been planted in 1861. Older satellite pictures still show the church roof among the trees.',
hook='It stood unpainted for more than 160 years, then the trees came down.',
accn='Down an unpaved road southwest of Quitman. The church ruin is unsafe; ask before walking in.',
links=[NRHP('04001239'),VG('2024/04/11/brooks-countys-bethlehem-primitive-baptist-church-facing-an-uncertain-future-after-recent-storm-damage/','storm damage, 2024'),HM(14747,'Bethlehem Primitive Baptist Church')],
conf='mixed',brick='no',stars='2'),

N('liberty-baptist-church-grooverville-ga','Liberty Baptist Church','Grooverville','ga','worship','standing',30.72223,-83.72808,'exact','view','drive','','c. 1858',
'A white country church from before the Civil War, on a sand road through the woods at what is left of Grooverville. The people held in slavery by its members had their own door and an enclosed stair up to a gallery, and both are still there. '
'The congregation was organized in 1841 and is gone; the building is kept as a meeting hall.',
look='Four columns, each cut from solid pine, stand on brick bases. Above them is a belfry with a metal spire. The tall windows come to a point and have louvered shutters. '
'Inside, the walls are of pine planed by hand and the pews are boards two feet wide. A rear wing dates from about 1952.',
hook='The separate door and stair for the enslaved are still there.',
accn='On unpaved Liberty Church Road. Privately owned; look from the road.',
links=[NRHP('13000609'),VG('2013/09/23/liberty-baptist-church-1858-grooverville/','Liberty Baptist Church')],
brick='no',stars='3'),

N('grooverville-methodist-church-ga','Grooverville Methodist Church','Grooverville','ga','worship','standing',30.7223,-83.7270,'exact','view','drive','','c. 1856',
'This meeting began in 1832 under a brush arbor on the Ramsey plantation. About 1856 plantation carpenters built the church from lumber sawed by a Mr. Linton. It stands a short way through the trees from the Baptist church of the same years.',
look='A plain wooden church in a fenced clearing beside a sand road.',
accn='Privately owned and fenced; look from the road.',
links=[HM(10025,'Grooverville Methodist Church'),VG('2013/09/23/grooverville-methodist-church-circa-1856-brooks-county/','Grooverville Methodist Church')],
brick='no',stars='2'),

N('crossroads-rosenwald-school-dixie-ga','Cross Roads Rosenwald School','Dixie','ga','school','standing',30.83456,-83.66581,'area','view','drive','','c. 1927–1928',
'A two-teacher country school for Black children, built with help from the Rosenwald Fund, that has kept its first siding, doors, windows and even its blackboards. '
'It taught grades one to eight and has been empty for many years. The Georgia Trust put it on its Places in Peril list for 2025, and there is a plan to make it a community center.',
look='A one-story wooden schoolhouse shaped like a T. The girls\' restroom, a small building with three stalls, still stands too.',
hook='The blackboards are still on the walls.',
accn='Near the crossing of Dry Lake, Simmon Hill and Hodges roads outside Dixie. Private land; look from the road. Which building near the crossing is the school could not be told from the air.',
links=[L('Georgia Trust: Crossroads Rosenwald School','https://www.georgiatrust.org/places-in-peril/crossroads-rosenwald-school/'),L('WALB: Crossroads Rosenwald School seeks preservation','https://www.walb.com/2025/02/26/historic-crossroads-rosenwald-school-dixie-seeks-preservation/'),L('Georgia Department of Community Affairs: Georgia Register listing','https://dca.georgia.gov/node/21641')],
conf='mixed',brick='no',stars='3'),

N('hickory-head-academy-ga','Hickory Head Academy','Hickory Head','ga','school','standing',30.71232,-83.61028,'site','view','drive','','1867 or 1869',
'A country school opened just after the Civil War on land given in 1866, and the neighborhood has never let go of the building. When classes ended in 1925 it became the farmers\' club, which shipped hams and brought in ice from Maine by way of Savannah. '
'It has been a polling place, and people still gather in it.',
look='A small gabled hall near Hickory Head Baptist Church, whose own building dates from about 1873. Interior not checked.',
hook='The farm club here once ordered its ice from Maine.',
accn='Look from the road; it is opened for community events.',
links=[VG('2024/07/13/hickory-head-academy-community-club-circa-1866-brooks-county/','Hickory Head Academy'),VG('2024/07/13/hickory-head-baptist-church-circa-1873-brooks-county/','Hickory Head Baptist Church')],
conf='mixed',brick='?',stars='2'),

N('morven-school-ga','Old Morven School','Morven','ga','school','standing',30.94325,-83.49825,'exact','view','walk','','1914–1936',
'Morven kept adding to its brick school: two stories in 1914 and 1915, a north wing about 1923 and a one-story part in 1935 and 1936. It closed in 1993. Former pupils restored it, and it is now the city hall.',
look='A long line of brick school buildings on Second Street.',
accn='178 Second Street. City offices; look from outside.',
links=[HM(164634,'The Old Morven School'),VG('2018/02/27/morven-school-1915/','Morven School')],
brick='?',stars='2'),

N('mount-zion-camp-ground-morven-ga','Mount Zion Camp Ground and church','Morven','ga','worship','standing',30.9609,-83.49945,'exact','public','drive','','1828; 1881',
'Methodists held their first camp meeting here in 1828, before there was any Methodist church in the area. For more than fifty years people came to a brush arbor and prayed from sunrise until after candle-lighting. '
'The camp meetings ended in 1881 and this church was built. Its own sign says 1856.',
look='A small country church at the edge of a wide old cemetery. A state marker tells the story by the road.',
hook='They prayed from sunrise until after candle-lighting.',
accn='On Campground Road just off Georgia 76, north of Morven. The cemetery and marker are open ground by day. No service times found.',
links=[HM(14761,'Mount Zion Camp Ground'),VG('2018/02/27/mt-zion-campground-united-methodist-church-1881-brooks-county/','Mt. Zion Campground church')],
conf='mixed',brick='?',stars='2'),

N('barney-colored-elementary-school-ga','Barney Colored Elementary School','Barney','ga','school','standing',31.00412,-83.51501,'exact','view','drive','','1933',
'One of six schools in Brooks County built with Rosenwald money, this one opened in 1933 and taught Black children in grades one to six until 1959. It was restored in 2013 and is a stop on the Georgia Civil Rights Trail.',
look='Tall windows set side by side to light the classrooms, and sliding doors inside that turned them into one hall. It had an industrial room as well.',
accn='426 First Avenue, with a marker out front. No opening hours found.',
links=[HM(234828,'Barney Colored Elementary School'),VG('2018/02/27/barney-colored-elementary-school-1933/','Barney Colored Elementary School')],
brick='?',stars='3'),

N('popes-store-millpond-barwick-ga','Pope\'s Store and Millpond','Barwick','ga','shop','standing',30.8930,-83.7277,'area','view','drive','','not dated',
'A shut country store beside a cypress millpond that is a landmark of the county. People used to pay to fish here and cool off with a drink from the store\'s ice chest. It was open as late as the 1980s, and by 2013 the vines had almost hidden it.',
look='From the air the pond is a dark ring of water round an island of cypress and swamp trees. The store was last pictured in 2015 and could not be picked out under the trees from above.',
hook='Cypress, black water and a store the vines were swallowing.',
accn='The pond and store are private. Look from the road only.',
links=[VG('2015/11/11/brewer-popes-store-barwick/','Brewer Pope\'s Store')],
brick='?',stars='3'),

# elsewhere in Georgia, from the leads
N('old-barrow-county-jail-winder-ga','Old Barrow County Jail','Winder','ga','jail','standing',33.99284,-83.72212,'exact','open','walk','','1915',
'A jail made to look like a small castle, with a hanging tower inside. James J. Baldwin designed it in 1915, and it has been the county museum since 1993. The gallows tower and the cells are still in place.',
look='Dark red brick and concrete, built like a castle.',
hook='The hanging tower is part of the tour.',
accn='74 West Athens Street, free; telephone (770) 307-1183. One tourism page gives 1914 for the building.',hours='Mon to Fri 1 to 4 pm',
links=[L('Explore Georgia: Barrow County Museum','https://exploregeorgia.org/winder/general/historic-sites-trails-tours/barrow-county-museum'),CC(12113,'Barrow County'),VG('2020/02/28/old-barrow-county-jail-1915-winder/','old jail')],
conf='mixed',brick='yes',bcol='red',arch='James J. Baldwin',archw='Courthouses.co and Vanishing Georgia',th=[33.99262,-83.72181],thn='Parking lot beside the museum',stars='3'),

N('old-clinch-county-jail-homerville-ga','Old Clinch County Jail','Homerville','ga','jail','standing',31.03723,-82.74875,'exact','view','walk','','1893–1894',
'Homerville built a fireproof brick jail in 1893 and 1894 for $3,175 and used it for 33 years. When the county was ready to pull it down in 1927, the Woman\'s Club took it over, threw out the cells and made it a clubhouse. They sold bonds to pay for the work, and husbands of the members bought many of them.',
look='A small square two-story block behind the courthouse with arched windows below and Italian-looking ones above. The 1979 form describes pressed-tin ceilings and upper floors on iron vaults. Interior not checked.',
hook='The Woman\'s Club saved it by throwing out the cells.',
accn='On Court Square; look from outside. Whether the club still uses it was not found.',
links=[NRHP('80000994'),W('Old Clinch County Jail')],
brick='?',arch='Thomas Firth Lockwood',builder='Manly Jail Works',archw='The National Register form',stars='3'),

N('old-dawson-county-jail-dawsonville-ga','Old Dawson County Jail','Dawsonville','ga','jail','standing',34.42155,-84.11996,'exact','open','walk','','1881',
'The county\'s jailer lived downstairs and the prisoners slept upstairs in this brick jail of 1881, first in wooden cells and then, from 1931, in steel ones by the Manly Jail Works. It has been an antiques shop since and is now the town\'s welcome center, with the cells and the sheriff\'s rooms on show.',
look='Red brick walls 13 inches thick with brick brackets under the eaves, and iron grates still on the upstairs windows.',
hook='The first cells here were made of wood.',
accn='54 Highway 53 West, a block from the old courthouse. Check that the welcome center is open before a long drive.',hours='?',
links=[NRHP('85002083'),L('Dawson County: historic jail','https://www.dawsoncountyga.gov/node/1582'),L('Destination Dawsonville: Dawson County Historic Jail','https://destinationdawsonville.com/directory/dawson-county-historic-jail')],
brick='yes',bcol='red',builder='M. B. McGinty',archw='The National Register form',th=[34.42179,-84.11908],thn='Parking lot by the courthouse square',stars='3'),

N('old-clayton-county-jail-jonesboro-ga','Old Clayton County Jail','Jonesboro','ga','jail','standing',33.52286,-84.35280,'exact','open','walk','','1869',
'Union cavalry burned the county\'s offices in August 1864, and this jail and the courthouse down the street were the replacements of 1869. The brick was made by hand in kilns in town. The jailer lived below and the cells were above. One account says the upper floor was only added in 1880. It was a private home after 1898 and is now a museum.',
look='A small two-story brick jail with arched windows and doors, under big trees on King Street.',
hook='After 1898 somebody made the jail their home.',
accn='125 King Street. Tours are arranged with Historical Jonesboro, telephone (770) 473-0197.',hours='?',
links=[L('National Register nomination, Jonesboro Historic District','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/72000381_text'),L('City of Jonesboro: historical tour','https://jonesboroga.gov/OnlineHistoricalTour.aspx'),VG('2022/05/21/clayton-county-jail-1869-jonesboro/','Clayton County jail')],
conf='mixed',brick='?',builder='Mansfield & Chapman',archw='The National Register form for the district',stars='3'),

N('old-effingham-county-jail-springfield-ga','Old Effingham County Jail','Springfield','ga','jail','standing',32.37445,-81.31606,'site','open','walk','','1935',
'From the street this looks like a comfortable brick house, and half of it was: the sheriff\'s family had seven rooms downstairs with fireplaces and glass-fronted cabinets. Upstairs the steel cells, bunks and locks of 1935 are all still there. It held prisoners until 1993 and is now the county historical society\'s museum.',
look='Two stories of brick with an arched porch, brick parapets at the gable ends and three chimneys. Bars are still on the upstairs windows.',
hook='The cells upstairs still have their steel bunks.',
accn='1002 Pine Street, telephone (912) 754-2170.',hours='Mon 9 am to noon; Tue to Fri 9 am to 1 pm',
links=[NRHP('06000845'),L('Explore Georgia: Effingham Historical Society and Museum','https://exploregeorgia.org/springfield/arts-culture/museums/effingham-historical-society-and-museum'),UNF(2786,'Effingham County Jail')],
brick='?',arch='Walter P. Marshall',builder='Manly Jail Works',archw='The National Register form; Manly made the cells',stars='3'),

N('old-emanuel-county-sheriffs-office-swainsboro-ga','Old Emanuel County Sheriff\'s Office','Swainsboro','ga','gov','standing',32.59667,-82.33481,'exact','view','walk','','1912',
'A little temple of a sheriff\'s office from 1912, by L. F. Goodrich of Augusta. It is all that is left of the courthouse square: the last courthouse beside it was pulled down in 2000 and a park took its place. The Chamber of Commerce fixed up the office and moved in.',
look='One story of brick with a triangular gable on paired columns and arched windows with keystones.',
hook='The courthouse went; the sheriff\'s office stayed.',
accn='On the city square; look from the park. Chamber of Commerce offices.',
links=[NRHP('95000715'),L('City of Swainsboro: downtown history','https://cityofswainsboro.org/downtown/history/'),HM(20793,'Swainsboro'),W('Emanuel County Courthouse')],
brick='?',arch='L. F. Goodrich',archw='The National Register form',stars='2'),

N('athens-city-hall-ga','Athens City Hall','Athens','ga','gov','standing',33.95968,-83.3764,'exact','view','walk','','1902–1904',
'A copper eagle with bullet holes stands on top of this city hall. Someone shot at the pigeons in the late 1960s, and ten rounds hit the weathervane. '
'County carpenters rebuilt the clock tower themselves in 2006 with old heart pine saved from a flea market floor, and a retired blacksmith mended the bird.',
look='Buff brick over a ground floor of Lexington granite, with limestone trim, porches on three sides and a tall clock tower with a lantern on top.',
hook='The eagle on the clock tower had ten bullet holes in it.',
accn='301 College Avenue. Look from the street; the city and county government works inside.',
links=[L('Athens-Clarke County: City Hall history','https://accgov.com/85/City-Hall-History'),CC(12228,'Clarke County')],
brick='no',bcol='buff',arch='L. F. Goodrich',builder='J. W. Barnett',archw='Courthouses.co',stars='3'),

N('old-rome-post-office-ga','Old Post Office and Courthouse','Rome','ga','post','standing',34.25377,-85.17141,'exact','view','walk','','1896; 1904; 1911; 1941',
'Rome\'s post office and federal courthouse of 1896 looks like an Italian palace that came out all in one go. In fact it was made longer three times, in 1904, 1911 and 1941, in the same buff brick and with the same details. It stood empty in 1975 and is now the Floyd County Administration Building.',
look='Terracotta panels under the lower windows, entrances between round columns, arches above and round windows like portholes just below the roof.',
hook='A row of portholes under the eaves.',
accn='12 East Fourth Avenue. County offices; look from the street.',
links=[NRHP('75000592'),W('Floyd County Administration Building')],
brick='no',bcol='buff',stars='2'),

N('rabinowitz-building-alma-ga','Rabinowitz Building','Alma','ga','shop','standing',31.54310,-82.46696,'exact','view','walk','','1915',
'A storefront of shiny green and white glazed brick, put up in 1915 for William Rabinowitz, a Jewish immigrant who sold dry goods on the ground floor. The big room upstairs was the courthouse of brand new Bacon County until 1920. Later it was a church, a theatre, a furniture store and a sewing factory.',
look='Green and white glazed brick across the front under a pressed-metal cornice. The brickwork is by a local builder, Manning Sullivan, who made such fronts his specialty. The house and garage behind it are gone.',
hook='A county courthouse upstairs over a dry goods store.',
accn='203 West 11th Street, across from the park; look from the sidewalk.',
links=[NRHP('87001238'),VG('2009/02/09/rabinowitz-building-1915-alma/','Rabinowitz Building'),W('Rabinowitz Building')],
brick='no',bcol='glazed',builder='Manning Sullivan',archw='The National Register form',stars='3'),

N('old-glascock-county-courthouse-gibson-ga','Glascock County Courthouse of 1858','Gibson','ga','gov','standing',33.23345,-82.59420,'site','view','walk','','1858',
'Glascock County\'s first courthouse is a white wooden building that looks like a house, which is what it became. Judge William Gibson gave the money for it and the town took his name. When the brick courthouse was built in 1919 the old one was moved off the site and turned into a home.',
look='Two stories of white clapboard with green shutters and a porch with an open balcony on top.',
hook='Somebody lives in the county\'s first courthouse.',
accn='102 East Main Street at Pebbles Street. A private home; look from the sidewalk only. The pin is on the street corner, not on a house.',
links=[CC(12441,'Glascock County'),W('Glascock County Courthouse')],
apart='glascock-county-courthouse-gibson-ga: this is the first courthouse of 1858, moved off the site; the other is the brick one that replaced it in 1919',brick='no',stars='2'),

N('white-building-claxton-ga','White Building','Claxton','ga','shop','standing',32.16074,-81.90438,'site','view','walk','','before 1923',
'It is called the White Building, and it is red. R. King White put up this three-story brick block, and when Evans County was formed in 1914 it was the only courthouse the new county had until 1923. A doctor had his office in it afterwards.',
look='Three stories of red brick and concrete in the row facing the railroad. Pictures up to 2020 show it standing.',
hook='The White Building is red.',
accn='15 East Railroad Street; look from the sidewalk.',
links=[CC(12374,'Evans County'),W('Evans County Courthouse')],
brick='yes',bcol='red',builder='R. King White',archw='Courthouses.co',stars='2'),
]

PIN_NOTES={
'spook-bridge-quitman-ga':'Wikipedia\'s point, moved about 12 m to the middle of the pale deck that the satellite picture shows over the dark river.',
'blue-springs-resort-quitman-ga':'The point given by WWALS Watershed Coalition, on Blue Springs Road by the culvert; the spring walls are under trees on the picture.',
'quitman-historic-district-ga':'The middle of the brick blocks on Screven Street.',
'first-presbyterian-church-quitman-ga':'OpenStreetMap\'s point; the picture shows the round dome.',
'brooks-county-museum-quitman-ga':'The middle of the museum building as OpenStreetMap has it.',
'merchants-and-farmers-bank-quitman-ga':'The street address, moved to the east end of the row of stores on the north side; which store is the bank does not show from above.',
'quitman-free-press-building-ga':'The street address; the picture shows a separate building with a pale roof there.',
'hotel-general-quitman-ga':'The street address, moved about 25 m to the tall white-roofed corner block.',
'quitman-post-office-ga':'The post office building as OpenStreetMap has it.',
'bentley-house-quitman-ga':'The street address; the ring is on the white-roofed house.',
'harris-ramsey-norris-house-quitman-ga':'The street address, moved 9 m to the house.',
'branch-house-quitman-ga':'The street address; the ring is on the large house at the corner.',
'walker-street-school-quitman-ga':'Moved to the middle of the red roof on a satellite picture taken before the fire.',
'west-end-cemetery-quitman-ga':'The marker\'s own area; graves show under the trees south of the highway.',
'bethel-ame-church-quitman-ga':'The street position; the ring is on a long building at the corner.',
'henry-gray-turner-house-quitman-ga':'The National Register form\'s point, moved to the large house in the clearing.',
'bethlehem-primitive-baptist-church-quitman-ga':'The National Register form\'s point; a small roof shows in the trees on a picture taken before the storms.',
'liberty-baptist-church-grooverville-ga':'The National Register form\'s point; the ring is on the building.',
'grooverville-methodist-church-ga':'Moved about 40 m from the marker\'s point to the building in the clearing.',
'crossroads-rosenwald-school-dixie-ga':'The crossing of the roads that the listing names. The picture shows a house-sized building with a small one beside it just northwest of the crossing, and nothing says that it is the school.',
'hickory-head-academy-ga':'The small gabled building across the road from Hickory Head Baptist Church. No source gives the position, so this is the likely building and not a certain one.',
'morven-school-ga':'The marker\'s point, moved to the long school building.',
'mount-zion-camp-ground-morven-ga':'Moved from the marker by the road to the church building in the cemetery.',
'barney-colored-elementary-school-ga':'The marker\'s point; the ring is on the building.',
'popes-store-millpond-barwick-ga':'The Popes Mill point on the map, where the road crosses the outlet of the pond. The store does not show under the trees.',
'old-barrow-county-jail-winder-ga':'The museum as OpenStreetMap has it, on the white roof.',
'old-clinch-county-jail-homerville-ga':'Wikipedia\'s point, on a small square roof behind the courthouse.',
'old-dawson-county-jail-dawsonville-ga':'OpenStreetMap\'s point for the jail; the ring is on the building.',
'old-clayton-county-jail-jonesboro-ga':'The street address; a corner of the roof shows under the trees.',
'old-effingham-county-jail-springfield-ga':'The street address. Two old roofs stand about 40 m apart there, so the pin is given as near and not exact.',
'old-emanuel-county-sheriffs-office-swainsboro-ga':'Moved to the dark hipped roof at the southwest corner of the square, west of where the courthouse was, as the National Register form describes.',
'athens-city-hall-ga':'OpenStreetMap\'s point, on the building with porches on three sides.',
'old-rome-post-office-ga':'Wikipedia\'s point; the ring is on the green metal roof.',
'rabinowitz-building-alma-ga':'Wikipedia\'s point, moved a few metres to the dark roof across the street from the park.',
'old-glascock-county-courthouse-gibson-ga':'The corner of East Main and Pebbles streets; which house is the old courthouse does not show from above, so the pin is on the street.',
'white-building-claxton-ga':'The street address, in the row of stores facing the railroad.',
}
