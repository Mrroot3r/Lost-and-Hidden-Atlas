#!/usr/bin/env python3
# East Feliciana Parish, Louisiana (Clinton, Jackson, Ethel, Norwood, Slaughter), batch la_zkrf, December 27, 2026, with seven old
# courthouse and jail leads elsewhere in the state. Sources: National Register records and forms from the Park Service, the Historical
# Marker Database, Feliciana tourism pages, 64 Parishes, Louisiana State Parks, SAH Archipedia, courthouses.co, Beauregard tourism,
# WBRZ, the Louisiana Trust and parish minutes. Every pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def REC(r): return L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+r)
def FORM(g,t='National Register form (PDF)'): return L(t,'https://npgallery.nps.gov/GetAsset/'+g)
def HM(n,t): return L(t+' (Historical Marker Database)','https://www.hmdb.org/m.asp?m=%d'%n)
def CO(n,t): return L('Courthouses.co: '+t,'https://courthouses.co/?p=%d'%n)
CT=L('Feliciana tourism: Clinton walking tour','https://felicianatourism.org/tourclint.htm')
JT=L('Feliciana tourism: Jackson walking tour','https://felicianatourism.org/tourjax.htm')
FA=L('Feliciana tourism: places to see','https://felicianatourism.org/attraction.htm')
JHD=FORM('29844035-688e-46ab-a662-0eea049bbfeb','National Register form, Jackson Historic District (PDF)')

BATCH={'key':'la_zkrf','label':'Louisiana: East Feliciana Parish','added':'2026-12-27 10:29'}

PLACES=[
N('marston-house-clinton-la','Marston House','Clinton','la','bank','standing',30.86217,-91.01921,'exact','view','drive','','1837',
'A bank and a banker’s home under one roof. The bank had the two north rooms on the ground floor from 1837 to about 1888, and the cashier lived in the '
'rest. Henry Marston, born in Boston in 1794, was its cashier and later owned the building. A bill of 1838 '
'charges for taking down the columns and putting them up again “after the late storm.”',
look='Six round columns two stories tall, with scrolled Ionic tops, across a front 50 feet wide. The walls are plastered brick that was first scored to look like '
'blocks of stone. The front door weighs 500 pounds, and a walk-in vault is still set in one corner of the old banking room. The four chimneys are hidden inside the walls.',
hook='In 1838 the columns had to come down and go up again after a storm.',
accn='On Bank Street, which took its name from it. The parish owned it when it went on the National Register in 1972. The local tourism page says it is the home of the garden club and is '
'rented for private events. Look from the street unless you have arranged a visit.',
links=[REC('72000551'),FORM('1556a7b5-da5e-4c5f-9e02-73f2ae4b2dbe'),CT],brick='no',bcol='none',stars='3'),

N('silliman-institute-clinton-la','Silliman Institute','Clinton','la','school','standing',30.85913,-91.01961,'exact','view','drive','','1850–1894',
'Three school buildings joined end to end behind one long row of columns. The first went up about 1850, the second about 1860 in place of one that burned '
'in 1858, and the third in 1894. William Silliman founded the school to teach young women, and it opened in 1852. The tourism page says it was a hospital in the '
'Civil War.',
look='A Greek temple front, a plainer middle building and a third with a mansard roof, which the National Register form calls a rarity in Louisiana. '
'The fronts are stuccoed brick. The auditorium has stained glass and a pressed tin ceiling. The rooftop cupola is gone.',
accn='On Bank Street south of downtown. It is a private school in daily use: look from the street, and not while children are about.',
links=[REC('83000504'),FORM('f0672f13-946b-4ee5-a778-b4a62efeeabf'),CT],brick='no',bcol='none',stars='3'),

N('st-andrews-episcopal-church-clinton-la','St. Andrew’s Episcopal Church','Clinton','la','worship','standing',30.86215,-91.01601,'exact','view','drive','','1871',
'A small wood Gothic church of 1871. Services began here in 1842 and the parish was organized in 1852. The National Register form counts '
'only about half a dozen churches of this kind in Louisiana.',
look='Board-and-batten walls, narrow pointed windows and sawn trim under the eaves, with a gabled spire. Inside is a make-believe vault with wooden ribs, and '
'most of the stained glass is the first set. The chandeliers are original too, the tourism page says.',
accn='At Church and St. Andrew’s Streets. No page giving service times was read, so count on seeing the outside.',
links=[REC('84001282'),FORM('a52f5cc7-18a4-4f1a-95d1-c87a1d078340'),HM(92420,'St. Andrew’s marker'),CT],brick='no',stars='3'),

N('brame-bennett-house-clinton-la','Brame-Bennett House','Clinton','la','house','standing',30.86358,-91.01572,'exact','view','drive','','1839–1840',
'A Greek temple of a house, begun after Dr. Dana Davis bought the lot in April 1839. Judge Franklin D. Brame, a Confederate '
'cavalryman captured at Port Hudson, had it from 1886. Government surveyors drew it up in 1936 as a model of the style.',
look='Six Greek Doric columns under a pediment with a fan-shaped window that slides open. The frieze has triglyphs a foot apart, each held with small wooden dowels. '
'Behind it, a little well cover has the same grooved blocks, and the kitchen and office building has a two-column temple front of its own.',
hook='Even the well has a Greek temple roof.',
accn='At 227 South Baton Rouge Street (LA 67). It is a private home: look from the sidewalk only.',
links=[REC('73000866'),FORM('b3ca5537-39ff-4384-a41c-12681581d4f7'),CT],brick='no',bcol='none',trig='yes',
legow='The National Register form: “The frieze is composed of triglyphs which are placed one foot apart. Small wooded dowels were used to achieve this effect.”',stars='3'),

N('boatner-house-clinton-la','Boatner House','Clinton','la','house','standing',30.8636,-91.01506,'exact','view','drive','','c.1835',
'A Creole cottage in a town that thought of itself as wholly English. The National Register form calls it a unique example here of the French way of laying out a house.',
look='It stands end-on to the road, with its porch along the side and four doors opening on to it. The frame is pegged together from hand-sawn timber. The form '
'calls the carved mantels inside the finest in town.',
accn='Across South Baton Rouge Street (LA 67) from the Brame-Bennett House. It is a private home: look from the sidewalk only.',
links=[REC('80001719'),FORM('90fbcd50-bbf1-479f-b04f-69eee92e1606')],brick='no',stars='2'),

N('wall-house-clinton-la','Wall House','Clinton','la','house','standing',30.86707,-91.01374,'exact','view','drive','','1830s and c.1895',
'A plain house of the 1830s, the home of a Methodist minister named Isaac Wall, that Isaac D. Wall Jr. dressed up as a Queen Anne cottage about 1895.',
look='The turret has a pointed roof, the only full one in Clinton. Each porch column carries four sawn brackets, two facing out and two to the sides.',
accn='On Woodville Street east of the courthouse. It is a private home: look from the street only.',
links=[REC('84001285'),FORM('dffad7f3-d91c-4ee5-9748-85f49b761e64')],builder='Isaac D. Wall Jr.',archw='The National Register form names Isaac D. Wall Jr. as the builder of about 1895',brick='no',stars='2'),

N('woodside-clinton-la','Woodside','Clinton','la','house','standing',30.86560,-91.01619,'exact','view','walk','','c.1830 and c.1875',
'A cottage of about 1830 that grew two tall wings and a Gothic front about 1875. The tourism page dates it about 1847 and says it was the home of the comptroller of the '
'Clinton Military Academy, a school that stood across the street and is gone.',
look='The porch is a run of eight sawn arches. One wing still has its lacy edging under a steep roof. From some angles it looks like several houses pushed together.',
accn='On St. Helena Street, a block or two east of the courthouse. It is a private home: look from the sidewalk only.',conf='mixed',
links=[REC('84000012'),FORM('b4de5c3e-a432-4b91-ba18-846adc9e363c'),CT],brick='no',stars='2'),

N('clinton-high-school-1903-la','Clinton High School of 1903','Clinton','la','school','standing',30.86302,-91.01935,'exact','view','drive','','1903',
'A big wooden schoolhouse, empty and looking for a rescuer. It was built in under five months in 1903: ground was broken on April 18, and it was done by the end of August for a bid of $6,375. It was for white students only. A brick '
'school took over in 1938. The state preservation trust put it on its endangered list in 2025, saying demolition had been talked about. In March 2026 the parish took it '
'off its surplus list and voted to back grants to restore it.',
look='Two stories of white clapboard with a small porch on paired columns. It once had a tall portico and a cupola. Charred wood in the attic hints at a fire '
'that took them.',
accn='At 11050 Bank Street, about 100 yards north of the Marston House. The parish owns it and it is closed: look from the street.',
links=[REC('05000505'),FORM('f5ce07ac-3ca5-4bb5-b26f-de19c6a51e68'),L('Louisiana Trust: endangered places','https://www.lthp.org/endangered-places/clinton-high-school'),
L('Parish minutes, March 2, 2026 (PDF)','https://efparish.org/wp-content/uploads/2026/01/March-2-2026-Regular-Meeting-Minutes.pdf')],
arch='W. P. Miller',builder='W. P. Miller',archw='The National Register form names W. P. Miller of Baton Rouge as architect and builder',brick='no',stars='3'),

N('clinton-high-school-1938-la','Clinton High School of 1938','Clinton','la','school','ruins',30.86250,-91.01372,'exact','view','drive','','1938',
'The brick school that replaced the wooden one of 1903, and is now the worse off of the two. It was empty and falling apart by 2005, when it went on the National Register. '
'On the satellite picture most of the roof has fallen in.',
look='Three stories of brick and concrete with giant paired columns and a grand stair up to the door. The auditorium behind had skylights.',
accn='At 12525 Cedar Street, beside Plank Road (LA 67). A public body owned it in 2005. It is closed and unsafe: look from the street and stay out.',conf='mixed',
links=[REC('05000506'),FORM('87020c4f-7e92-4400-a284-76b71ecf4834'),W('1938 Clinton High School')],
arch='Herman J. Duncan',builder='W. M. Bozeman',archw='The National Register form names Herman J. Duncan as architect and W. M. Bozeman as builder',brick='?',stars='3'),

N('hope-terrace-clinton-la','Hope Terrace','Clinton','la','house','standing',30.85983,-91.01616,'exact','view','drive','','1842',
'Built in 1842 by John Rhea. The tourism page says he helped found the Clinton and Port Hudson Railroad and presided over the West Florida Convention of 1810, whose republic lasted '
'74 days. The house was later a girls’ school.',
look='A two-story wood house, one room deep, with fluted Doric columns on both levels of the porch. The upper level was added soon after the first, in almost the same design.',
accn='At Church and Silliman Streets, behind trees. It is a private home: look from the street only.',
links=[REC('86001493'),FORM('43033de5-c2fc-45e4-bcb1-fbfe3c627051'),CT,HM(85780,'First European Settlers marker')],builder='John Rhea',archw='The National Register form names John Rhea as builder',brick='no',stars='2'),

N('heyman-stewart-house-clinton-la','Heyman-Stewart House','Clinton','la','house','standing',30.86146,-91.01854,'exact','view','drive','','c.1905',
'A Queen Anne house of about 1905. The National Register form ranks it among the best of the ten or fifteen of its kind in the parish.',
look='The porch wraps the corner and swells into a turret, with turned and sawn woodwork in the Eastlake manner.',
accn='At 10943 Bank Street, near the Marston House. It is a private home: look from the street only.',
links=[REC('01001211'),FORM('5d6bf3fb-b2a4-4044-bee7-d82929e0c1c6')],brick='no',stars='2'),

N('clinton-confederate-cemetery-la','Clinton Confederate Cemetery','Clinton','la','burial','standing',30.86230,-91.02180,'site','public','walk','','1860s',
'Hundreds of soldiers of both armies lie here, most in graves with no marker, along the west edge. The sick and wounded came up from the siege of Port Hudson by '
'train, and many went no farther. Townspeople lie here too, among them James Holmes and Susan Bostwick, who developed Clinton, and John Rhea of the railroad.',
look='Four grassy acres with scattered old stones and family plots under big trees.',
accn='On Marston Street, west of the Marston House. It is a state cemetery. No page giving gate hours was read, so go in daylight.',
links=[L('American Battlefield Trust','https://www.battlefields.org/visit/heritage-sites/clinton-confederate-state-cemetery'),CT,
L('Waymarking: Clinton Confederate Cemetery','https://waymarking.com/waymarks/wm5WY8_Clinton_Confederate_Cemetery_Clinton_LA')],brick='?',stars='2'),

N('carroll-house-clinton-la','Carroll House','Clinton','la','house','standing',30.83427,-91.01266,'exact','view','drive','','c.1820',
'A cottage from another state. It was built about 1820 for Dr. Edward Carroll at Liberty, Mississippi, and hauled some thirty miles to the edge of Clinton in 1975.',
look='Plain outside, with porch columns cut from flat two-inch boards to look like real ones. The parlor is the prize: beaded boards, a paneled lower wall and a '
'big carved mantel with reeded panels.',
accn='At 9553 Bank Street Extension, south of town, set back in woods. It is a private home and may not show from the road.',
links=[REC('98000679'),FORM('10595f11-9f98-4766-bf07-514bfee4c5ad')],brick='no',stars='2'),

N('avondale-plantation-home-clinton-la','Avondale Plantation Home','Clinton','la','mansion','standing',30.86299,-90.98601,'exact','view','drive','','early to mid-1800s',
'A plantation house the Boy Scouts could not afford to keep. It stood rotting at their Camp Avondale until 1980, when new owners moved it a mile and three quarters to '
'this hilltop and restored it.',
look='A raised cottage with six square posts across the porch, a five-part front and end chimneys. The three big dormers were added in the early 1900s, and the side wings were rebuilt after the move.',
accn='East of Clinton, down a long private drive. It is a private home: do not go up the drive.',
links=[REC('82000434'),FORM('733c2f1e-f102-44c6-b7a4-4cb6df572eb6')],brick='no',stars='2'),

N('holly-grove-clinton-la','Holly Grove','Clinton','la','mansion','standing',30.92852,-90.94967,'exact','view','drive','','c.1850',
'A brick plantation house built about 1850 for the planter William Woodward. After the war left it in debt it was sold at a sheriff’s sale in 1872. His widow, Amanda Woodward, bought '
'it and lived on here until 1917.',
look='Four giant flat pilasters on the front and four on the back, where most Louisiana houses would have columns. The National Register form says the only others like it in '
'the state are public buildings. The brick has been painted.',
accn='At 10929 Rouchon Lane, northeast of Clinton, well back from the lane. It is a private home: look from the lane only.',
links=[REC('97000058'),FORM('238c36af-cca8-4f7b-9d0d-fa39043ff884')],brick='no',bcol='painted',stars='2'),

N('fairview-plantation-ethel-la','Fairview Plantation House','Ethel','la','mansion','standing',30.86372,-91.09203,'exact','ask','drive','','c.1830',
'A tall, thin farmhouse of about 1830, two rooms wide and one deep, a shape settlers brought from the Carolinas. It is one of a handful left in this '
'parish.',
look='A one-story porch across the front, chimneys outside the end walls, and inside a wide arch with a keystone at the back of the hall. Doors are painted to look like finer wood, '
'and one mantel to look like marble.',
accn='At 8338 Highway 963, west of Clinton. It is a private home. An older tourism page says groups of 20 or more could tour by appointment; whether that still holds was not '
'confirmed, so ask first.',
links=[REC('93000821'),FORM('ef630435-1e9e-42cf-bf56-6c0122a02644'),FA],brick='no',stars='2'),

N('lane-plantation-house-ethel-la','Lane Plantation House','Ethel','la','mansion','standing',30.80894,-91.08174,'exact','view','drive','','c.1825',
'A Carolina-style farmhouse of about 1825 that was still in the hands of the same family, there since about 1830, when it went on the National Register in 1993.',
look='Two stories, one room deep, with a low porch in front and chimneys outside each end. Walls and ceilings are planks with a beaded edge, and four '
'homemade mantels imitate the fashion of the day.',
accn='At the end of Lane Lane, south of Ethel. It is a private home in the woods and does not show from the public road.',
links=[REC('93000322'),FORM('fdcca2e4-601d-47f2-81b0-0e73aef61d5b')],brick='no',stars='1'),

N('centenary-college-jackson-la','Centenary College West Wing','Jackson','la','school','standing',30.84262,-91.21220,'exact','open','walk','','1837',
'What is left of a college that lost its students to the Civil War. The minutes for October 7, 1861, read “Students have all gone to war.” It began as the College of Louisiana in 1825 and '
'became Centenary in 1845. Its huge main hall of 1857 seated 2,000 people. The wounded filled these dormitories in 1862 and 1863, and a battle was fought on the grounds '
'on August 3, 1863. The college left for Shreveport in 1906 or 1908, by different accounts, and the hall came down in 1935.',
look='A brick dormitory one room deep and two stories tall, with 19 fat stuccoed columns down the front and round both ends. A wooden professor’s house of about 1837 stands nearby. '
'Small white fences mark where two columns of the lost hall stood. A graveyard on the hill holds 75 to 100 soldiers from the hospital.',
hook='A lone dormitory with 19 giant columns, beside the ghost of a hall that held 2,000.',
accn='At 3522 College Street. It is Centenary State Historic Site, run by Louisiana State Parks: $6, or $10 with a guided tour. The buildings open only by appointment or for '
'special programs, so call 225-654-3775 first.',
hours='Grounds Thursday to Saturday, 9–5. Buildings by appointment. Closed Thanksgiving, Christmas and New Year’s Day.',conf='mixed',
links=[REC('79001062'),FORM('f0c93a5e-850b-4c0e-9e64-0a4f96a11ea2'),L('Louisiana State Parks','https://lastateparks.com/historic-sites/centenary-state-historic-site'),
L('64 Parishes','https://64parishes.org/entry/centenary-state-historic-site'),HM(108620,'Main Academic Building marker'),HM(85521,'Cemetery marker')],
builder='Alexander Smith',archw='64 Parishes names Alexander Smith as contractor of the West Wing in 1837',brick='?',stars='4'),

N('jackson-historic-district-la','Jackson Historic District','Jackson','la','town','standing',30.83800,-91.21480,'site','public','walk','','1815–1930s',
'A whole small town that never grew big enough to fill its own street plan. Jackson was the seat of the undivided Feliciana Parish from 1815 to 1824, then a college town. '
'The National Register form counts 124 structures over 135 acres, more than 40 of them Greek Revival.',
look='Roseneath, of about 1832, has a full Greek temple front with fluted columns. The brick Presbyterian church of 1852, at Bank and Erin Streets, was built with a gallery for the '
'enslaved. The Methodist church of 1852 to 1854 and the Baptist church of 1860 are brick Gothic. The old Masonic hall of about 1826 is a brick temple with four columns. '
'The Old Centenary Inn at 1740 Charter Street was built with bricks, columns and woodwork from the college’s pulled-down East Wing.',
accn='Park on Charter Street (LA 10) and walk. The houses are private homes, and the churches and shops keep their own hours.',
links=[REC('80001722'),JHD,JT,HM(91969,'Jackson marker'),HM(85820,'Methodist Church marker')],brick='some',stars='3'),

N('milbank-jackson-la','Milbank','Jackson','la','bank','standing',30.83666,-91.21546,'exact','open','walk','','c.1835',
'The banking house of the Clinton and Port Hudson Railroad, built about 1835. It has since been a hotel and a dance hall, and is now an inn and house tour.',
look='A tall brick house, five windows wide, under a hipped roof with one large chimney in the middle. The columns are rough, round and made of stuccoed brick, as on nearly all the '
'grandest Greek Revival houses in Jackson.',
accn='At 3045 Bank Street, a few steps south of Charter Street. Call 225-634-5901 before you go: the pages read are undated.',
hours='The tourism page says it is open for tours but gives no days or times. Call ahead.',
links=[REC('80001722'),JHD,JT,L('Explore Louisiana: Milbank','https://www.explorelouisiana.com/lodging/bed-breakfasts-and-guesthouses/milbank-historic-house-and-bed-breakfast')],
name2='Millbank',brick='?',stars='3'),

N('bank-of-jackson-town-hall-la','Old Bank of Jackson (Town Hall)','Jackson','la','bank','standing',30.83709,-91.21624,'exact','view','walk','','1906',
'A little country bank of 1906 with a big idea of itself. The town restored it and moved in as the town hall.',
look='A corner turret with an onion dome on top. The National Register form says it is “built of pink brick with rose colored mortar.” The windows sit under '
'broad round arches, and stepped-out bricks draw a line along the roof.',
hook='An onion dome on a bank of pink brick laid in rose-colored mortar.',
accn='At 1610 Charter Street (LA 10), on the corner. It is a working town office: look from the sidewalk.',
links=[REC('80001722'),JHD,JT],brick='?',stars='3'),

N('taylor-house-woodlawn-jackson-la','Taylor House (Woodlawn)','Jackson','la','mansion','standing',30.83658,-91.15738,'exact','view','drive','','c.1850',
'A plantation house left standing in the middle of a state hospital. James Warren Taylor built it about 1850, and in 1912 it was sold to the state with 1,000 acres. It stood '
'empty in 1997, when there was hope of making it a museum.',
look='A big wood house with a two-story porch only as wide as the hall, on paired square columns under a heavy pediment. The form says that is more the way of Virginia and the '
'Carolinas. The old kitchen and wash house still stand beside it.',
accn='On the grounds of Villa Feliciana hospital, 5000 LA 10, east of Jackson. The grounds are for patients and staff: ask at the hospital before going in. What use the house has now was not '
'confirmed.',name2='Woodlawn',
links=[REC('97001518'),FORM('36b22928-86f4-4e20-ba2d-5bd47db7c32a')],builder='James Warren Taylor',archw='The National Register form says James Warren Taylor built it',brick='no',stars='2'),

N('asphodel-plantation-jackson-la','Asphodel Plantation','Jackson','la','mansion','standing',30.78678,-91.21734,'exact','view','drive','','c.1820–1830',
'Benjamin Kendrick built this cottage about 1820 to 1830. John James Audubon painted Kendrick’s daughter, Isabel Fluker, and her sons. Union soldiers set the house on fire, and the fire went out by '
'itself. A marker in Jackson says seven Fluker sons and their father died in the Civil War. Later two sisters lived here and hardly left the '
'grounds for some 40 years, into the 1940s.',
look='A low Greek Revival house with six Doric columns, and a little temple wing with two more on each side. The back is two stories, because the house is built into a slope. The iron stair rail there came '
'from the Marigny House in New Orleans. The family cemetery is part of the listing.',
hook='Soldiers lit it, the fire quit, and two sisters stayed in for 40 years.',
accn='On LA 68 south of Jackson, deep in the woods down its own drive. No page read says it is open, so treat it as private. It does not show from the highway.',
links=[REC('72000552'),FORM('4f38ed2d-bf6d-4490-85ad-356e6265ec56'),W('Asphodel Plantation'),HM(226717,'Joe Fluker marker')],
builder='Benjamin Kendrick',archw='The National Register form says Benjamin Kendrick built it',brick='?',stars='3'),

N('linwood-plantation-jackson-la','Linwood','Jackson','la','mansion','standing',30.72453,-91.23103,'exact','view','drive','','c.1848',
'Sarah Morgan wrote much of “A Confederate Girl’s Diary” here between August 1862 and April 1863, with the guns of Port Hudson in earshot. Albert G. Carter had the house built '
'about 1848. Ninety-five people were enslaved here on the eve of the war.',
look='A two-story wood house with tall columns front and back. The gabled roof dates from 1905, and the back columns were later replaced with square brick ones. An unusual plan makes room for a long '
'ballroom across the rear.',
accn='The state marker is on LA 68, a mile northeast of the house. The house is private: read the marker and go no farther.',
links=[REC('80001723'),FORM('df28214e-6599-4f65-9416-8dd604a2e719'),HM(93427,'Linwood marker')],
builder='Albert G. Carter',archw='The National Register form names Albert G. Carter as builder',brick='no',stars='2'),

N('glencoe-plantation-jackson-la','Glencoe','Jackson','la','mansion','standing',30.89030,-91.15563,'exact','view','drive','','1897',
'A fairy-tale castle of a farmhouse, built in 1897 by Robert Thompson and Millie Scott Thompson after an earlier house burned. The tourism page dates it about 1903. The National Register form calls it '
'“probably the largest and most elaborate late Victorian country house in the state.” The architect is said to have been a Mr. Kennedy, and no more is known.',
look='Two square towers with spires, a fat round turret with a cone on top, and gables between them edged in wooden lace. The shingles are cut in scallops and diamonds and '
'the roofs are slate. For all its size it is only one room deep, so that every breeze goes through.',
hook='Three towers, wooden lace and a slate roof, out in the pastures.',
accn='On the west side of LA 68, about six miles north of Jackson, at the end of an oak-lined drive. It is private, and no page read says it takes visitors: look from the road only.',conf='mixed',
links=[REC('80001725'),FORM('d275f320-8beb-4559-b6a4-435c9cac7d5f'),L('64 Parishes: Glencoe Plantation','https://64parishes.org/entry/glencoe-plantation'),FA],
name2='Thompson House, Westerfields',builder='Robert Thompson',archw='The National Register form names Robert Thompson Sr. as builder',brick='no',stars='4'),

N('wildwood-plantation-jackson-la','Wildwood Plantation House','Jackson','la','mansion','standing',30.7026,-91.26147,'site','view','drive','','c.1850',
'A plantation house of about 1850 that was brought up to date in 1893, and signed. A strip of the 1893 porch trim carries the name G. D. Dawson of Jackson and the year.',
look='The older house shows in the plan and doors, and the 1890s in the porch.',
accn='Off LA 68 near US 61, southwest of Jackson, hidden in trees. It is a private home: it does not show from the road.',
links=[REC('88000977'),FORM('8d467fd6-e10c-416d-8e04-5387268b3c80')],
brick='no',stars='1'),

N('oakland-plantation-gurley-la','Oakland Plantation House','Gurley','la','mansion','standing',30.87155,-91.14452,'exact','ask','drive','','1827',
'Thomas W. Scott built this Carolina-style house in 1827, the National Register form says. The tourism page has about 1837.',
look='Two stories, one room deep, with eight windows in a row across the upstairs front. A brick kitchen as old as the house is joined to it. One mantel has tiny standing Doric columns set into its corners, '
'which the form calls probably unique in the state.',
accn='At 6165 Highway 963, west of Gurley. It is a private home. An older tourism page says groups of 20 or more could tour by appointment; whether that still holds was not confirmed, so ask first.',conf='mixed',
links=[REC('80001720'),FORM('bc6c67c3-996f-4830-91a3-795638f2a85a'),FA],builder='Thomas W. Scott',archw='The National Register form names Thomas W. Scott as builder',brick='?',stars='2'),

N('hickory-hill-plantation-jackson-la','Hickory Hill','Jackson','la','mansion','standing',30.92708,-91.15137,'exact','view','drive','','c.1810–1815',
'One of the oldest brick houses in the parish. The nomination says it was built about 1810 and took on its columned front by 1815. A recent sale notice says 1804. It joined the National Register in June 2025, after '
'two members of the state review board voted no. One of them was troubled that the papers left out the history of the whole plantation.',
look='A two-story brick block with four Doric columns and a sunburst window high in the gable. The nomination says its nearest twin is in Natchez, Mississippi.',
accn='At 6139 Highway 952, northeast of Jackson, about 300 feet back in the woods. It is a private home and may not show from the road.',conf='mixed',
links=[L('National Register weekly list, June 20, 2025','https://www.nps.gov/subjects/nationalregister/weekly-list-2025-06-20.htm'),
L('State review committee minutes, April 2025 (PDF)','https://wwwcfprd.doa.louisiana.gov/boardsandcommissions/MeetingMinutes/320_NR%20Review%20Committee%20MINUTES%20040325.pdf')],brick='?',stars='3'),

N('richland-plantation-norwood-la','Richland','Norwood','la','mansion','standing',30.98892,-91.03415,'exact','view','drive','','1830s',
'Elias Norwood’s house on one of the highest hills in the parish. The date usually given is 1820, but the National Register form thinks the 1830s more likely. The census counted 17 people enslaved here in 1820, 65 '
'in 1830 and 91 in 1840. In the 1880s Abel Norwood gave the railroad 75 acres and the town of Norwood grew up on it. Charles E. Wilson, Eisenhower’s secretary of defense, bought the place '
'in 1955.',
look='Brick walls covered in stucco and scored to look like cut stone, with a columned porch and paired chimneys at each end joined by a parapet with a half-moon window. Inside, a stair winds three quarters of a '
'turn up to the third floor.',
accn='On LA 442 east of Norwood, near the Mississippi line. It is a private farm: look from the road only.',conf='mixed',
links=[REC('79001064'),FORM('9ebb44cd-4c3a-411d-b711-a73d7265cebb')],builder='Elias Norwood',archw='The National Register form names Elias Norwood as builder',brick='no',bcol='none',stars='3'),

N('bank-of-slaughter-la','Bank of Slaughter','Slaughter','la','bank','standing',30.71786,-91.14444,'exact','view','drive','','1905',
'Its name does the work: this was the Bank of Slaughter, in the railroad town of Slaughter, from 1905 until it closed in 1933.',
look='One story and one room wide, brick with a painted front and the word BANK standing out on a plate at the top. It kept its steel shutters and its Victor safe.',
accn='On Church Street. A private business had it in 2005, and what is there now was not checked: look from the street.',
links=[REC('05000369'),FORM('cc46e011-e1e5-4323-a63f-93b40116baa1'),HM(128279,'Bank of Slaughter marker')],brick='?',stars='2'),

N('beauregard-parish-jail-deridder','Beauregard Parish Jail (the Hanging Jail)','DeRidder','la','jail','standing',30.84629,-93.28818,'exact','open','walk','','1914',
'A jail dressed up as a Gothic castle and tied to the courthouse next door by a tunnel. On March 9, 1928, Joe Genna and Molton Brasseaux were hanged '
'here for the murder of a taxi driver, Joe Brevelle. The jail later stood empty for more than 30 years, and has been open for tours since September 2017.',
look='Gray concrete with the pebbles showing, pointed Tudor arches, red tile roofs and a tower in the middle. A steel stair winds up through three floors of cells, and a noose still hangs from the gallows on the third.',
hook='A Gothic castle of a jail, with the gallows still up on the third floor.',
accn='At 205 West First Street. Check in at the tourist office in the old post office across the street (337-463-5534). Adults $10.',
hours='Tours Monday to Friday at 10, 11, 1:30 and 3.',conf='mixed',
links=[REC('81000711'),FORM('52e5379a-dcae-4e9c-9bb2-afdd9bb10dcc'),L('Beauregard tourism: the jail','https://www.beauregardtourism.com/jail-history.html'),L('64 Parishes: DeRidder’s Gothic jail','https://64parishes.org/deridders-gothic-jail'),W('Beauregard Parish Jail')],
arch='Stevens & Nelson',builder='Falls City Construction Company',archw='The National Register form names Stevens & Nelson of New Orleans, and Wikipedia the Falls City Construction Company as contractor in 1913',brick='no',stars='4',
apart='beauregard-parish-courthouse-deridder: the jail and the courthouse stand side by side and are two buildings'),

N('iberville-parish-courthouse-1906-plaquemine','Iberville Parish Courthouse of 1906 (City Hall)','Plaquemine','la','gov','standing',30.28774,-91.23543,'exact','view','walk','','1906–1907',
'The parish’s second courthouse in town, now the city hall, with the city court upstairs. It burned in 1945 and was restored the next year.',
look='Three stories of buff brick and concrete on a heavy base, with a porch of paired columns that stands out in front. A tall cupola once rose from the roof, and it is gone.',
accn='At 23640 Railroad Avenue. It is a working city building: look from the grounds. The older courthouse of 1848 stands a few blocks north.',
links=[FORM('ca54871f-4186-40a9-b417-9adbd0f9a73d','National Register form, Plaquemine Historic District (PDF)'),CO(9223,'Iberville Parish')],
arch='Andrew J. Bryan',builder='John Arthur',archw='Courthouses.co names Andrew J. Bryan as architect and John Arthur as contractor',brick='no',bcol='buff',stars='2'),

N('desoto-parish-log-courthouse-mansfield','DeSoto Parish log courthouse','Mansfield','la','gov','standing',32.03778,-93.70865,'site','view','walk','','1843',
'A log courthouse that vanished inside a house. The parish built it in 1843, with a jail, for $900, and used it until 1854. It was swallowed up in a private home and found '
'again when that home was torn down. One account has it restored in 1980. The plate on its corner says 1989.',
look='A one-story log cabin with a hipped roof and a small porch facing east. Stephen F. Austin State University says it is the only log courthouse left in Louisiana.',
hook='It was found when the house around it was torn down.',
accn='At Madison and Polk Streets, behind the old post office. Courthouses.co calls it a museum, but no page read gives hours: count on the outside.',conf='mixed',
links=[HM(177525,'Original De Soto Court House marker'),CO(9192,'De Soto Parish'),L('Stephen F. Austin State University','https://www.sfasu.edu/heritagecenter/3673.asp')],
brick='no',stars='3',
apart='desoto-parish-courthouse-mansfield: the 1843 log building and the present courthouse stand 195 meters apart and are two buildings'),

N('first-national-bank-opera-house-leesville','First National Bank and Opera House','Leesville','la','bank','standing',31.14220,-93.26145,'exact','view','walk','','1907',
'The biggest old building in downtown Leesville: a bank and shops at street level and an opera house overhead. The parish made it '
'a courthouse annex in 2000.',
look='Three plain stories of stucco over brick, 13 windows long and 12 wide. The corner entrance is a big round arch with the word Bank and the date 1907, and another arch on Third Street says Theatre. '
'The name of the bank is spelled out in raised blocks below the roof line.',
accn='At Third and Lula Streets, across from the Vernon Parish courthouse. It is a working courthouse: look from the sidewalk.',
links=[FORM('42a76477-fb7d-4c6e-aa52-cd94bd9a416b','National Register form, downtown Leesville district (PDF)'),HM(38331,'First National Bank marker'),CO(9413,'Vernon Parish')],
brick='no',bcol='none',stone='1907',stonew='The National Register form for the downtown district says the date 1907 and “Bank” are inscribed in the corner entrance arch',stars='2'),

N('algiers-courthouse-new-orleans','Algiers Courthouse','New Orleans','la','gov','standing',29.95367,-90.05404,'exact','view','walk','','1896',
'New Orleans’ courthouse on the far side of the river. The court had met in the old Duverjé plantation house until the great Algiers fire of October 1895 burned it with much of the neighborhood. '
'This one went up on the same spot the next year.',
look='Brick arches between two towers that do not match: one has three stories, the other four and a clock. The tops are notched like a fort, and the city’s preservation center calls the '
'style Moorish.',
hook='A riverside castle with two towers, and neither one matches.',
accn='At 225 Morgan Street on Algiers Point, facing the levee. Look from the street or the levee path.',
links=[L('SAH Archipedia','https://sah-archipedia.org/node/81388'),L('Preservation Resource Center','https://prcno.org/?p=34681'),HM(117057,'Duverjé Plantation marker')],
arch='Linus Brown; Alonzo Bell',builder='John McNally',archw='SAH Archipedia names the city engineers Linus Brown and Alonzo Bell, and John McNally as builder',brick='?',stars='3'),

N('william-tell-hall-gretna','William Tell Hall','Gretna','la','lodge','standing',29.91698,-90.06462,'exact','view','walk','','c.1875',
'A wooden hall that was a courthouse for twenty-odd years. The Jefferson Parish police jury first met here on June 4, 1884, which made Gretna the parish seat, and the '
'parish kept its courthouse here until 1907. The National Register form has it as the Mechanics’ Hall of about 1875.',
look='Two stories of plain wood siding with a gable end to the street, built close to the corner like a big barn.',
accn='At 238 Newton Street, on the corner of Third. No page read says it is open: read the marker and look from the sidewalk.',
links=[HM(81058,'William Tell Hall marker'),FORM('5efb3279-5012-4900-92cd-52cf07a5b964','National Register form, Gretna Historic District (PDF)'),
L('Jefferson Historical Society','https://jeffersonhistoricalsociety.com/work/william-tell-hall-centennial-plaque/')],
name2='Mechanics’ Hall',brick='no',stars='2'),

N('livingston-parish-courthouse-1941','Livingston Parish Courthouse of 1941','Livingston','la','gov','standing',30.49930,-90.75031,'exact','view','drive','','1940–1941',
'The courthouse that came with the parish seat when it moved here in 1941. A new one opened in 2014, and this one was left '
'vacant.',
look='Two stories of stone and buff brick in the Art Deco taste, hemmed in by an addition of 1970.',
accn='On Iowa Street in the middle of town. It is closed: look from the street. It still stood on the satellite picture used here, whose date is not given.',
links=[CO(9275,'Livingston Parish'),L('US County Courthouses','https://uscountycourthouses.org/?p=15541')],
arch='William R. Burk',builder='J. K. Fraser',archw='Courthouses.co names William R. Burk as architect and J. K. Fraser as contractor',brick='no',bcol='buff',stars='1'),
]

PIN_NOTES={
'marston-house-clinton-la':'On the square roof at the National Register point, seen on the satellite picture.',
'silliman-institute-clinton-la':'On the joined school buildings, seen on the satellite picture.',
'st-andrews-episcopal-church-clinton-la':'On the church roof in the trees, seen on the satellite picture.',
'brame-bennett-house-clinton-la':'On the house on the west side of the highway, seen on the satellite picture.',
'boatner-house-clinton-la':'On the house on the east side of the highway, seen on the satellite picture.',
'wall-house-clinton-la':'On the house at the National Register point, seen on the satellite picture.',
'woodside-clinton-la':'On the house with several joined roofs, seen on the satellite picture.',
'clinton-high-school-1903-la':'On the light-roofed schoolhouse, seen on the satellite picture.',
'clinton-high-school-1938-la':'On the broken roof of the school, plain on the satellite picture.',
'hope-terrace-clinton-la':'On the house at the end of the looped drive, seen on the satellite picture.',
'heyman-stewart-house-clinton-la':'On the house at the National Register point, seen on the satellite picture.',
'clinton-confederate-cemetery-la':'Among the grave plots, which show on the satellite picture.',
'carroll-house-clinton-la':'On the small house at the street address, seen on the satellite picture.',
'avondale-plantation-home-clinton-la':'On the house by the pond, seen on the satellite picture.',
'holly-grove-clinton-la':'On the house at the point in the National Register form, seen on the satellite picture.',
'fairview-plantation-ethel-la':'On the house at the street address, seen on the satellite picture.',
'lane-plantation-house-ethel-la':'On the house at the point in the National Register form, seen on the satellite picture.',
'centenary-college-jackson-la':'On the long dormitory, plain on the satellite picture.',
'jackson-historic-district-la':'In the middle of the old streets, between Charter Street and the churches.',
'milbank-jackson-la':'On the house at the street address, seen on the satellite picture.',
'bank-of-jackson-town-hall-la':'On the corner building at the street address, seen on the satellite picture.',
'taylor-house-woodlawn-jackson-la':'On the house with its two small outbuildings, seen on the satellite picture at the point in the National Register form.',
'asphodel-plantation-jackson-la':'On the house in its clearing, seen on the satellite picture.',
'linwood-plantation-jackson-la':'On the house at the National Register point, seen on the satellite picture.',
'glencoe-plantation-jackson-la':'On the many-gabled roof with a pool and a pond to the south, which matches the sketch map in the National Register form. The coordinates printed in the form fall some miles off and are marked not verified.',
'wildwood-plantation-jackson-la':'The National Register point. Only a corner of a roof shows through the trees on the satellite picture.',
'oakland-plantation-gurley-la':'On the group of joined roofs at the street address, seen on the satellite picture.',
'hickory-hill-plantation-jackson-la':'On the house at the street address, seen on the satellite picture.',
'richland-plantation-norwood-la':'On the large house north of the highway, seen on the satellite picture and on the government map.',
'bank-of-slaughter-la':'On the narrow building at the National Register point, seen on the satellite picture.',
'beauregard-parish-jail-deridder':'On the red tile roof west of the courthouse, seen on the satellite picture.',
'iberville-parish-courthouse-1906-plaquemine':'On the tile-edged roof at the street address, seen on the satellite picture.',
'desoto-parish-log-courthouse-mansfield':'From the marker’s position and the street corner. The cabin could not be told apart from the trees on the satellite picture.',
'first-national-bank-opera-house-leesville':'On the long building across Third Street from the courthouse, seen on the satellite picture.',
'algiers-courthouse-new-orleans':'On the building with a tower at each front corner, seen on the satellite picture.',
'william-tell-hall-gretna':'On the long gabled building at the corner, seen on the satellite picture.',
'livingston-parish-courthouse-1941':'On the large building north of the lawn, seen on the satellite picture.',
}
