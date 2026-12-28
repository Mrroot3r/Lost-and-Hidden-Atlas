#!/usr/bin/env python3
# Bradley County, Arkansas (Warren, Hermitage, Mount Olive), batch ar_tnxl, December 28, 2026.
# Sources: National Register records and forms, the Arkansas Register of Historic Places, the Encyclopedia of Arkansas,
# Preserve Arkansas, the Catholic Diocese of Little Rock and a county history page. Pins were looked at on 2025 aerial pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(ref,t='National Register record'): return L(t,'https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref)
def FORM(g,t): return L('National Register form, '+t+' (PDF)','https://npgallery.nps.gov/GetAsset/'+g)
DISTRICT=NR('16000433','National Register record: Warren Commercial Historic District')

BATCH={'key':'ar_tnxl','label':'Arkansas: Bradley County','added':'2026-12-28 04:15'}

PLACES=[
N('downtown-warren-arkansas','Downtown Warren','Warren','ar','town','standing',33.61320,-92.06430,'area','public','walk','','c.1890–1940s',
'The county seat grew round its courthouse square after the railroad came in 1880 and the lumber mills followed. The business district was '
'listed on the National Register in 2016 as mostly one and two-storey brick buildings on brick streets. Its oldest dated building is the '
'county clerk\'s office of 1890, beside the 1903 courthouse. Fires have taken parts of it: the Southern Hotel in 1964, four buildings on '
'North Main Street in 1980, and in December 2015 one corner store was badly damaged.',
look='Start at the courthouse square and walk south on Main Street. The nomination picks out the 1931 Art Deco Municipal Building on North '
'Myrtle Street, the stucco Pastime Theatre of about 1925 on West Cedar Street, the Mission-style Esso filling station of about 1935 at 300 '
'South Main Street, and the First State Bank, which has its own pin. What stands today was not checked on the ground.',
accn='City streets downtown, open to anyone. The buildings along them are private or city-owned: look from the sidewalk. Park along the street.',
links=[W('Warren Commercial Historic District (Warren, Arkansas)'),FORM('20489c11-5ecc-4a66-8244-7895df711087','the district')],
brick='some',bcol='mixed',stars='3'),

N('first-state-bank-warren-arkansas','Warren Bank of 1927 (First State Bank)','Warren','ar','bank','standing',33.61404,-92.06450,'exact','view','walk','','1927',
'Built in 1927 for the Warren Bank. The town\'s historic district nomination calls it the best example of Neo-Classical Revival architecture '
'downtown. It was the First State Bank when the district was listed in 2016.',
look='A narrow, tall front of buff brick and white trim: an eagle on top of a parapet shaped like battlements, the date 1927 under it, two '
'columns between two pilasters, garlands and rosettes, and a pediment over the door with the word BANK.',
accn='104 South Main Street, beside the courthouse square. Look from the street.',
links=[DISTRICT,FORM('20489c11-5ecc-4a66-8244-7895df711087','the district')],
brick='no',bcol='buff',stone='1927',stonew='a 2014 picture on Wikimedia Commons',stars='3'),

N('warren-brick-streets','Warren brick streets','Warren','ar','curio','standing',33.61390,-92.06370,'area','public','walk','','c.1927',
'Downtown Warren still had dirt streets in a 1924 photograph. The city had them paved with brick about 1927, and just under a mile of that '
'paving is listed on the National Register, on parts of Cedar, Myrtle, Chestnut, First, Walnut, Elm and Cypress streets.',
look='Red to reddish-black bricks, 4 by 8.5 inches, laid across the street, and at the crossings turned at 45 degrees into a big X. The '
'listing form says the streets are still remarkably smooth and that Main Street, where it crosses them, is paved over with asphalt.',
accn='City streets round the courthouse square; the listing form names the City of Warren as owner. Open to anyone. Watch for traffic.',
links=[W('Warren Brick Streets'),FORM('5eb3060c-6905-41d6-ac15-b9f20aa5566b','Warren Brick Streets'),NR('06001277')],
brick='yes',bcol='red',stars='3'),

N('blankinship-motor-company-warren','Blankinship Motor Company Building','Warren','ar','shop','standing',33.61370,-92.06320,'exact','view','walk','','1940',
'A car dealership that held its grand opening on 27 September 1940. The Little Rock architect H. Ray Burks designed it in a simple Art '
'Moderne style. Fords and Mercurys were sold here until 1965, and parts and repairs until 1982. Gas pumps once stood facing Cypress Street.',
look='A two-storey showroom of buff brick with bands of concrete, rows of metal casement windows and a canopy lined with squares of pressed '
'tin. Behind it is a plainer repair shop of red brick under a barrel-shaped roof.',
accn='120 East Cypress Street, at Myrtle Street, by the courthouse square. Look from the street.',
links=[W('Blankinship Motor Company Building'),FORM('0a47258b-8855-44fd-892b-f0c57492f21d','Blankinship Motor Company Building'),NR('01001190')],
arch='H. Ray Burks',archw='the National Register record and form',brick='some',bcol='mixed',stars='2'),

N('warren-post-office-1936','Old Warren Post Office','Warren','ar','post','standing',33.61258,-92.06454,'exact','view','walk','','1935–1936',
'Begun late in 1935 and finished in 1936, it was the town\'s post office until 1998. The city bought it in 2002 to use for city offices.',
look='A square one-storey building of red brick in the Colonial Revival style: brick corner quoins, a half-round fanlight with a spider-web '
'pattern over the door, tall windows of eight panes over eight, and a cornerstone at the southeast corner.',
accn='236 South Main Street, at Church Street. Look from the street.',
links=[W('Warren Post Office'),FORM('ec61f986-c772-42cb-8377-856b68d54479','Warren Post Office'),NR('03001460')],
arch='Louis A. Simon',builder='James I. Barnes',archw='the National Register form',brick='yes',bcol='red',stars='2'),

N('warren-ouachita-valley-station','Warren and Ouachita Valley Railway Station','Warren','ar','rail','standing',33.61524,-92.06804,'exact','view','walk','','1909–1911',
'The Warren and Ouachita Valley was a short line begun by two lumber companies to tie Warren to the main railroad at Banks. It built this '
'depot in 1909. A fire wrecked much of it in 1911 and it was rebuilt on the same spot before the year ended, at a cost of just under 6,000 '
'dollars. The railroad gave it to the city in 2014, and state grants from 2016 to 2019 paid to restore the outside and fit up the freight '
'warehouse as a community room.',
look='A two-storey wood depot with a hipped roof and dormers, the upper floor shingled, arched fanlights below, and a long freight warehouse '
'with its roof reaching out over the loading docks.',
accn='325 West Cedar Street. City property: look from outside. Ask the city about getting in.',
links=[W('Warren station (Arkansas)'),L('Preserve Arkansas: Warren & Ouachita Railway Station','https://preservearkansas.org/warren-ouachita-railway-station/'),FORM('43a7309d-7589-4fc4-a3cb-f31634bbd5c1','the station'),NR('77000244')],
brick='no',stars='3'),

N('bailey-house-warren','Bailey House','Warren','ar','house','standing',33.61603,-92.06215,'exact','view','walk','','c.1900',
'James M. Bailey, a druggist who had served in the Confederate army, built it a block from the courthouse. The 1975 nomination calls it late '
'nineteenth century in one place and about the turn of the century in another; the Register gives 1900. The grounds once filled a city block, '
'with stables. The owner in 1975 said the foundation is of bricks from an old county jail. A rear wing was replaced in 1973.',
look='A tall frame house of two and a half storeys with an eight-sided cupola over a two-storey corner porch, turned posts, spindlework, lacy '
'bargeboards, sunburst carvings in the gables and coloured glass over the doors.',
accn='302 North Chestnut Street. A private home: look from the street.',
links=[W('Bailey House (Warren, Arkansas)'),FORM('db006bda-0172-48c4-952b-abe41246b437','Bailey House'),NR('75000375')],
brick='?',stars='4'),

N('davis-adams-house-warren','Davis-Adams House','Warren','ar','house','standing',33.61992,-92.06347,'exact','view','walk','','c.1860',
'A two-storey house built about 1860 on hand-hewn log sills. Its two-tier porch got Victorian trim in the 1890s. The first owner on record, a '
'doctor, bought it in 1888, and the doctor\'s daughter lived there all her life. It was empty and run down when it was listed in 1999; a 2014 '
'picture shows it painted and cared for.',
look='White weatherboards, a two-storey front porch with turned posts, spindle railings and sawn brackets, a half-round window in the gable '
'and large outside chimneys.',
accn='509 North Myrtle Street. A private home: look from the street.',
links=[W('Davis-Adams House'),FORM('1a223f6e-f3c5-452c-8d2b-47a5dda099ae','Davis-Adams House'),NR('99000224')],
brick='some',bcol='red',stars='3'),

N('martin-house-bradley-county-museum','Dr. John Wilson Martin House','Warren','ar','house','standing',33.61668,-92.06669,'exact','open','walk','','1860s',
'Called the oldest house still standing in Warren. John Wilson Martin was one of the town\'s first doctors and rode long days on horseback to '
'patients, including wounded soldiers in the Civil War. Family tradition says the house was begun about 1860 to 1862 and finished after the '
'war. It became the Bradley County Historical Museum.',
look='A two-storey wood house in a plain Greek Revival style with porches on both floors across the front, double doors with glass round them, '
'and a long wing at the back where the cooking was done. There is a brick chimney and a brick foundation, and when '
'the house was listed in 1990 an old brick outbuilding known as the kitchen still stood behind it.',
accn='200 Ash Street. A county history page says tours of the museum are booked ahead by telephone. Whether it still opens was not checked.',
name2='Bradley County Historical Museum',hours='?',
links=[W('Dr. John Wilson Martin House'),L('Encyclopedia of Arkansas: John Wilson Martin House','https://encyclopediaofarkansas.net/entries/john-wilson-martin-house-448/'),L('Bradley County history pages: Bradley County Historical Museum','https://www.argenweb.net/bradley/places/bradley_museum.html'),NR('90001948')],
brick='some',stars='3'),

N('ederington-house-warren','Ederington House','Warren','ar','house','standing',33.61006,-92.06471,'exact','view','walk','','1926–1927',
'Built for Louis and Nettie Ederington, whose family had run one of the town\'s first stores since 1869 and grown into timber and banking. H. '
'Ray Burks designed it, one of the few houses known to be Burks\'s work. The frame house that stood here was moved to a lot behind.',
look='A big house of red brick with a red tile roof, half-timbered gables, cast stone trim, an arched porch and a carriage porch, behind a '
'concrete fence with iron gates and a large bronze letter E on the gate posts.',
accn='326 South Main Street, at Central Avenue. A private home: look from the street.',
links=[W('Ederington House'),FORM('b16bac78-83bd-4e91-a8cf-b24dcd24420d','Ederington House'),NR('84000660')],
arch='H. Ray Burks',archw='the National Register form',brick='yes',bcol='red',stars='3'),

N('wilson-martin-house-warren','Wilson-Martin House','Warren','ar','house','standing',33.61848,-92.06573,'exact','view','walk','','1916',
'Built in 1916 as the home of John Rufus Wilson. Two rooms were added over the porches about 1930. The Martin family owned it from 1931 to '
'1961.',
look='A two-storey brick veneer house with Georgian touches: brick quoins at the corners, bands of upright bricks round the walls, a small '
'gabled entry, and the old concrete fence with brick posts and two iron gates.',
accn='511 Bond Street. A private home: look from the street.',
links=[W('Wilson-Martin House'),FORM('be29963c-0673-4d4b-93d1-4fc3f621134b','Wilson-Martin House'),NR('06000827')],
brick='no',bcol='buff',stars='2',
apart='martin-house-bradley-county-museum: another house, on Bond Street, built in 1916 by a different family'),

N('st-lukes-catholic-church-warren','St. Luke\'s Catholic Church, the old church on Pine Street','Warren','ar','worship','standing',33.61768,-92.07294,'exact','view','walk','','1907',
'Built in 1907 as an Episcopal church by officers of the Southern Lumber Company who had come from Minnesota. The congregation faded in the '
'1920s and the building stood empty from the late 1930s until the Catholic church bought it in 1948.',
look='A small Gothic church of concrete blocks cast to look like cut stone, with a wood bell tower under a pointed roof, pointed-arch windows '
'and a porch on columns whose gable is filled with stained glass.',
accn='508 West Pine Street. Look from the street. The diocese now lists St. Luke\'s parish at 200 North Bradley Street, so do not expect this '
'old church to be open.',
links=[W("St. Luke's Catholic Church (Warren, Arkansas)"),L('Catholic Diocese of Little Rock: St. Luke Church, Warren','https://www.dolr.org/parishes/st-luke-church-warren'),FORM('e6dd2def-a6fc-4823-bc06-3a932521b4ff',"St. Luke's Catholic Church"),NR('98000581')],
brick='no',bcol='none',stars='2'),

N('adams-leslie-house-bradley-county','Adams-Leslie House','Warren','ar','house','standing',33.52067,-92.09482,'exact','view','drive','','1903–1904',
'A country house built from lumber of a Warren mill for Julius Henry Adams and his son-in-law William James Leslie. The nomination says a local '
'carpenter, Thomas L. Brown, built it, and in 1979 called it the last historic house left in the Sand Tuck and Hickory Springs neighbourhood.',
look='A two-storey frame house with a porch that rounds the corner, turned posts and brackets, carved boards in the gables, and shingles cut '
'like fish scales and diamonds.',
accn='Beside US 63 between Warren and Hermitage. A private home: look from the road.',
links=[W('Adams-Leslie House'),FORM('599ba6f9-a61a-45de-9b02-13af8834ddbf','Adams-Leslie House'),NR('79000433')],
builder='Thomas L. Brown',archw='the National Register form',brick='no',stars='2'),

N('hermitage-city-hall-and-jail','Hermitage City Hall and Jail','Hermitage','ar','jail','standing',33.449067,-92.173277,'exact','view','walk','','c.1945',
'One small building for a small town: city hall in the front, jail in the back. It was built about 1945 and used until a new city hall opened '
'about 2000.',
look='A little building of large yellow bricks with a false front, a door under a tiny porch roof and iron bars on the rear windows.',
accn='112 South Oak Street, Hermitage. Look from the street.',
links=[W('Hermitage City Hall and Jail'),FORM('92120daa-54e1-4878-84e8-d268f3c5bb90','Hermitage City Hall and Jail'),NR('07000956')],
brick='no',bcol='buff',stars='2'),

N('mt-olive-rosenwald-school-bradley','Mt. Olive Rosenwald School','Mount Olive (near Hermitage)','ar','school','standing',33.428377,-92.059460,'exact','view','drive','','1927',
'A school for Black children built in 1927 with help from the Julius Rosenwald Fund, one of five in Bradley County that the fund helped build. '
'It had two classrooms, a small library and an auditorium, and classes were still held in 1949. It was later a community centre.',
look='A one-storey white wood building shaped like a T, with a recessed porch under a front gable and an eight-sided vent. A 2016 picture '
'shows the paint peeling and many windows changed.',
accn='On the west side of Bradley County Road 45 at Mount Olive, across from the church. Look from the road.',
links=[W('Mt. Olive Rosenwald School'),FORM('803a2274-87f6-4523-83ce-3ff96326b870','Mt. Olive Rosenwald School'),NR('03001454')],
brick='no',bcol='none',stars='3'),

N('mt-olive-ame-church-bradley','Mt. Olive A.M.E. Church and cemetery','Mount Olive (near Hermitage)','ar','worship','standing',33.428757,-92.058880,'exact','view','drive','','c.1880',
'Freed people founded the community of Mount Olive after the Civil War, and their church was organised by the 1880s. The core of this building '
'probably dates from about then. It has been much enlarged, its windows replaced and its tower partly taken down after a storm. Regular '
'services have stopped, but funerals and community events were still held here in 2016. Listed on the Arkansas Register that year.',
look='A plain country church beside its cemetery, which was in use by the 1880s and has graves from 1891 on.',
accn='On the east side of Bradley County Road 45 at Mount Olive. Look from the road and be quiet in the cemetery.',
links=[L('Arkansas Register of Historic Places: Mt. Olive A.M.E. Church','https://www.arkansasheritage.com/arkansas-register/mt-olive-ame-church')],
brick='no',stars='2'),
]

PIN_NOTES={
'downtown-warren-arkansas':'Pin on Main Street in the middle of the business district.',
'first-state-bank-warren-arkansas':'Pin on the building at 104 South Main Street, seen on a 2025 aerial picture.',
'warren-brick-streets':'Pin on one of the brick streets, Cypress Street by the courthouse square. The paving runs for several blocks around.',
'blankinship-motor-company-warren':'Pin on the building at the corner of Cypress and Myrtle streets, seen on a 2025 aerial picture.',
'warren-post-office-1936':'Pin on the building at 236 South Main Street, seen on a 2025 aerial picture.',
'warren-ouachita-valley-station':'Pin on the depot at 325 West Cedar Street, seen on a 2025 aerial picture.',
'bailey-house-warren':'Pin on the house at 302 North Chestnut Street, seen on a 2025 aerial picture.',
'davis-adams-house-warren':'Pin on the house at 509 North Myrtle Street, seen on a 2025 aerial picture.',
'martin-house-bradley-county-museum':'Pin on the house on the north side of West Ash Street, matched to its porches and rear wing on aerial pictures.',
'ederington-house-warren':'Pin on the house with the red tile roof at 326 South Main Street, seen on a 2025 aerial picture.',
'wilson-martin-house-warren':'Pin on the house at 511 Bond Street, seen on aerial pictures.',
'st-lukes-catholic-church-warren':'Pin on the church at 508 West Pine Street, seen on a 2025 aerial picture.',
'adams-leslie-house-bradley-county':'Pin on the house beside US 63, seen on a 2025 aerial picture.',
'hermitage-city-hall-and-jail':'Pin on the small building at 112 South Oak Street, seen on a 2025 aerial picture.',
'mt-olive-rosenwald-school-bradley':'Pin on the building west of County Road 45, seen on a 2025 aerial picture.',
'mt-olive-ame-church-bradley':'Pin on the church east of County Road 45, seen on a 2025 aerial picture.',
}
