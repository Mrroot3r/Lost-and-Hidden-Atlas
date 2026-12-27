#!/usr/bin/env python3
# Forrest County, Mississippi (Hattiesburg, Brooklyn and Fruitland Park), batch ms_qxud, December 27, 2026. Sources: the
# Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs), its
# National Register forms (the Hub City Historic District and single forms), the City of Hattiesburg, the museums' own pages,
# VisitHBURG, Great American Stations, Affordable Housing Finance and Wikipedia. Every pin was looked at on an aerial picture.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def NR(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
HUB=L('National Register form, Hub City Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/227.pdf')

BATCH={'key':'ms_qxud','label':'Mississippi: Forrest County','added':'2026-12-27 05:36'}

PLACES=[
N('eaton-school-ruin-hattiesburg','Eaton School ruin','Hattiesburg','ms','school','ruins',31.32371,-89.28063,'exact','view','walk','','1905',
'The shell of a two-story Romanesque Revival school for white children, opened in 1905 and named for George Eaton, who gave the '
'land. The National Register form says it was probably designed by Robert E. Lee of Hattiesburg. It stopped being a public school by '
'the late 1980s. A new roof was begun in 2009; winter rain got in and part of the second floor fell, and by 2015 part of the roof '
'framing and a second-story wall had come down too.',
look='Walls with rows of round-headed windows, braced by cables to concrete weights, standing open to the sky. A flat-roofed brick '
'addition of 1949 and an auditorium of 1957 are joined to the west side. Wikipedia said in September 2026 that only the outer walls '
'of the old building could be seen.',
accn='1105 McInnis Avenue. Look from the street. The walls are unsound: do not go in or climb the braces.',
links=[MD(6577,'State inventory record and photographs'),NR(6577),L('Wikipedia','https://en.wikipedia.org/wiki/Eaton_Elementary_School_(Hattiesburg,_Mississippi)')],
brick='no',bcol='maybe',stars='4'),

N('hattiesburg-depot-southern-railway','Hattiesburg railroad depot','Hattiesburg','ms','rail','standing',31.32711,-89.28651,'exact','open','walk','','1910',
'The big passenger depot of the "Hub City", built in 1910 for the New Orleans and Northeastern Railroad, part of the Southern '
'Railway, to designs by Frank P. Milburn. Trains have used it ever since. The city bought it in 2000 and finished restoring it in '
'2007, and Amtrak\'s Crescent stops here.',
look='Red brick with big round-arched windows under a red tile roof with dormers, and a very long platform canopy, said to run 924 '
'feet. Inside, the waiting room is two stories high with pilasters topped by Corinthian capitals.',
accn='308 Newman Street. A working station and city event space; the hours the building is unlocked were not found.',
links=[MD(6598),W('Hattiesburg station'),L('Great American Stations: Hattiesburg','https://www.greatamericanstations.com/stations/HBG'),L('VisitHBURG','https://www.visithburg.org/directory/hattiesburg-train-depot/'),HUB],
arch='Frank P. Milburn',archw='State inventory: designed by architect Frank Pierce Milburn',
brick='yes',bcol='red',stars='3',hours='?'),

N('old-hattiesburg-high-school','Old Hattiesburg High School','Hattiesburg','ms','school','standing',31.32949,-89.29549,'exact','view','walk','','1911; 1921',
'A rear wing of 1911 and a tall front building of 1921 in the Jacobethan (Tudor) style, by Robert E. Lee. It was the high school '
'until 1959, then district offices and later an antiques mall, and stood empty from 2001. An arson fire on May 29, 2007 brought the '
'roof down and the upper front wall had to be taken down. The front was rebuilt, and in late 2020 the school opened as Preservation '
'Crossing, apartments for seniors.',
look='Red brick with pale cast stone bands, steep gables, battlements and towers, with porches once marked "Girls" and "Boys".',
accn='846 Main Street. Private apartments: look from the street.',
links=[MD(6353),NR(6353),L('Hattiesburg Memory: the fire of 2007','https://hattiesburgmemory.org/wiki/Old_Hattiesburg_High_School_Building'),L('Affordable Housing Finance: the apartments','https://www.housingfinance.com/developments/beloved-high-school-finds-new-purpose-as-senior-housing_o')],
arch='Robert E. Lee',archw='National Register form: designed by architect Robert E. Lee of Hattiesburg',
brick='yes',bcol='red',stars='3'),

N('forrest-county-courthouse','Forrest County Courthouse','Hattiesburg','ms','gov','standing',31.32729,-89.29139,'exact','view','walk','','1905; 1922',
'The county courthouse, built in 1905 to designs by W. S. Hull and remodeled in 1922 under his nephew Emmett J. Hull. From Freedom '
'Day, January 22, 1964, and on through that spring, a picket line of peaceful demonstrators marched in front of it for the right of '
'Black residents to register to vote.',
look='Three stories of red brick with stone trim and a tall balconied portico with Ionic columns. A Confederate monument stands '
'beside it.',
accn='630 Main Street. A working courthouse; look from the grounds and sidewalk. Its office hours were not checked.',
links=[MD(6299),HUB],
arch='W. S. Hull; Emmett J. Hull',archw='State inventory: built to the design of W.S. Hull, remodeled 1922 under Emmett J. Hull',
brick='yes',bcol='red',stars='3'),

N('old-federal-building-hattiesburg','Old Post Office and Federal Courthouse','Hattiesburg','ms','gov','standing',31.32601,-89.29121,'exact','view','walk','','1910–1911',
'A small marble post office built in 1910–11 under James Knox Taylor, the Treasury\'s supervising architect. The post office moved '
'out in 1934, and from 1939 to about 1980 it was the federal courthouse. It was sold to Forrest County about 1986.',
look='White marble walls on a granite base under a red clay tile roof, a row of tall engaged columns, bronze lamp standards at the '
'steps and, over the door, the words "United States Court House". The porch floor is inlaid stone.',
accn='200 West Pine Street, at Forrest Street. Look from the sidewalk; what is inside now was not checked.',
links=[MD(6319),NR(6319),HUB],
arch='James Knox Taylor',archw='State inventory: designed and built under the direction of James Knox Taylor, Supervising Architect of the Treasury',
brick='no',stars='3'),

N('hattiesburg-post-office-1934','1934 Art Deco Post Office','Hattiesburg','ms','post','standing',31.32668,-89.29120,'exact','view','walk','','1933–1934',
'The post office that replaced the marble one next door, built in 1933–34 to designs by Juan G. Landry and Rathbone DeBuys. The state '
'inventory calls it one of the finest Art Deco public buildings in Mississippi.',
look='One story of pale limestone and granite, with heavy fluted piers around three tall doorways, carved low-relief ornament along '
'the roof edge and "United States Post Office" cut across the front.',
accn='115 West Pine Street, on a raised terrace above the sidewalk. Post office hours were not found on a Postal Service page.',
links=[MD(6313),HUB],
arch='Juan G. Landry; Rathbone DeBuys',builder='Matthew-Raven Co.',archw='State inventory names the architects; the Hub City district form names the builder, Matthew-Raven Co. of Chicago',
brick='no',stars='3'),

N('hattiesburg-city-hall-1923','Hattiesburg City Hall','Hattiesburg','ms','gov','standing',31.32561,-89.29099,'exact','view','walk','','1922–1923',
'City Hall, designed by Robert E. Lee and built by C. O. Eure. The city moved in on January 19, 1923. Mayor T. E. Batson, who pushed '
'for it, and Eure both died in 1922 before it was finished. It first held the police, fire department and jail too, and was enlarged '
'in 1981.',
look='A brick classical building with a tall columned portico and pediments at the corner of Forrest and Front streets.',
accn='200 Forrest Street. A working city hall; look from the sidewalk. Its office hours were not checked.',
links=[MD(6321),L('City of Hattiesburg: City Hall, 100 years','https://www.hattiesburgms.com/?p=28582'),HUB],
arch='Robert E. Lee',builder='C. O. Eure',archw='State inventory names the architect; the city\'s history page says C.O. Eure won the bid to build it',
brick='some',bcol='mixed',stars='2'),

N('hattiesburg-cultural-center-old-library','Old Hattiesburg Public Library (Cultural Center)','Hattiesburg','ms','library','standing',31.32851,-89.29260,'exact','open','walk','','1930',
'The town\'s public library, completed in 1930. It is now the Hattiesburg Cultural Center, home of the Hattiesburg Arts Association '
'and of the Hattiesburg Area Historical Society\'s museum.',
look='An Italian Renaissance building of two stories of brick under a red tile roof, with round-arched windows upstairs.',
accn='723 North Main Street. Free parking behind; the rear door is step-free. The historical society museum asks visitors to call '
'ahead (601-545-4944) to be sure a volunteer is there, and closes over the winter holidays.',
links=[L('Hattiesburg Area Historical Society: museum hours','https://hahsmuseum.org/'),L('VisitHBURG','https://www.visithburg.org/directory/hattiesburg-cultural-center/'),MD(6293),HUB],
brick='yes',bcol='red',stars='2',hours='Museum: Mon, Tue, Thu 2–4:30, or by appointment'),

N('main-street-methodist-hattiesburg','Main Street United Methodist Church','Hattiesburg','ms','worship','standing',31.32792,-89.29251,'exact','view','walk','','1907–1910',
'A Gothic Revival church by the architect R. H. Hunt, completed in 1910.',
look='Brick on a stone base with pointed arches, big traceried windows, battlements and a three-story corner tower with a pointed roof.',
accn='712 Main Street. A church: look from the street unless you are attending. Service times were not checked.',
links=[MD(6296),HUB],
arch='R. H. Hunt',archw='State inventory: designed by architect R.H. Hunt',
brick='some',bcol='mixed',stars='2'),

N('old-first-presbyterian-hattiesburg','Old First Presbyterian Church','Hattiesburg','ms','worship','standing',31.32903,-89.29470,'exact','view','walk','','1929–1930',
'The church First Presbyterian built about 1929–31 and left in 1990 for a new one west of town. True Light Baptist Church has it now; '
'in 1964 that congregation, then on Dewey Street, was one of the places where Freedom Schools met.',
look='Dark red brick with a tall pointed-arch front, stained glass, and square corner towers.',
accn='840 Main Street. A church: look from the street unless you are attending.',
links=[MD(37868),HUB],
brick='yes',bcol='red',stars='2'),

N('east-sixth-street-uso','East Sixth Street USO (African American Military History Museum)','Hattiesburg','ms','civic','standing',31.33421,-89.29270,'exact','open','walk','','1942',
'A club built for Black soldiers from Camp Shelby in the days of the segregated army. It opened on March 22, 1942 and served them '
'until 1946. It is now the African American Military History Museum. A tornado damaged it in February 2013, and it reopened a year '
'later.',
look='A plain T-shaped wooden building with a gabled roof; a tank stands in the grounds. Inside are the old auditorium and stage with '
'the museum\'s displays.',
accn='305 East Sixth Street, with parking beside it.',
links=[L('African American Military History Museum','https://hattiesburguso.com/'),NR(6568),MD(6568),L('Wikipedia','https://en.wikipedia.org/wiki/African_American_Military_History_Museum')],
brick='no',stars='3',hours='Wed–Fri 10–4, Sat 12–4'),

N('eureka-school-hattiesburg','Historic Eureka School','Hattiesburg','ms','school','standing',31.33469,-89.29110,'exact','view','walk','','1921',
'Built in 1921 for Black children, on the site of the city\'s first school for them, and enlarged and remodeled in 1958. Its own page '
'says it was then one of only two brick high schools for Black students in Mississippi. It has been restored and is being made into a '
'museum of local Black history and the civil rights movement.',
look='Two stories of tan brick and stucco with a gabled center bay, an arched upper window and a small columned porch.',
accn='412 East Sixth Street. Look from the street. Group tours of the Sixth Street museums are booked by phone, 601-450-1942.',
links=[L('Historic Eureka School','https://hattiesburgeureka.com/'),MD(6541),L('Wikipedia','https://en.wikipedia.org/wiki/Eureka_School_(Hattiesburg,_Mississippi)')],
brick='no',bcol='buff',stars='2'),

N('kress-building-hattiesburg','S. H. Kress Building','Hattiesburg','ms','shop','standing',31.32640,-89.29012,'exact','view','walk','','c.1931',
'A Kress five-and-ten store of about 1931, designed by the company\'s own architect, Edward F. Sibbert.',
look='Three stories of tan brick and glazed terra cotta in the Art Deco style: many-colored panels along the top, decorated panels '
'between the windows, and "KRESS" in terra cotta near the parapet on two sides.',
accn='500 Main Street. Look from the sidewalk.',
links=[MD(6309),HUB],
arch='Edward F. Sibbert',archw='Hub City district form: architect Edward F. Sibbert, Kress Company',
brick='no',bcol='buff',stars='3'),

N('forrest-hotel-hattiesburg','Forrest Hotel building','Hattiesburg','ms','hotel','standing',31.32621,-89.29089,'exact','view','walk','','1928–1929',
'A nine-story hotel of 1928–29.',
look='Tan brick banded with terra cotta over a two-story stone base, urns on the balcony rail, and large eagles with spread wings at '
'the corners of the top floor. Look up.',
accn='215 Forrest Street. Look from the street; what it is used for now was not checked.',
links=[MD(6318),HUB],
brick='no',bcol='buff',stars='3'),

N('lucas-administration-building-usm','Aubrey K. Lucas Administration Building','Hattiesburg','ms','school','standing',31.32662,-89.33271,'exact','view','walk','','1928–1929',
'The domed administration building that is the symbol of the University of Southern Mississippi, built in 1928–29.',
look='An eight-sided red brick building with four white columned porches and a tall copper-brown dome topped by a lantern.',
accn='On the University of Southern Mississippi campus off Hardy Street. Look from the grounds; visitor parking rules were not checked.',
links=[MD(8039),W('University of Southern Mississippi')],
brick='yes',bcol='red',stars='3'),

N('mississippi-central-freight-depot-hattiesburg','Mississippi Central freight depot ruin','Hattiesburg','ms','rail','ruins',31.33004,-89.29167,'exact','view','walk','','c.1910',
'The roofless brick shell of the Mississippi Central Railroad\'s freight depot of about 1910.',
look='A long, narrow one-story brick building with no roof, tall windows with curved arched heads, boarded or blank, and a damaged '
'parapet.',
accn='202–206 East Second Street. Look from the street; the walls are unsupported, so do not go in. Who owns it was not checked.',
links=[MD(6578),HUB],
brick='yes',bcol='red',stars='3'),

N('old-us-49-bridge-black-creek','Old Highway 49 bridge over Black Creek','Brooklyn','ms','bridge','standing',31.05370,-89.19118,'exact','view','drive','','c.1930',
'A steel truss of about 1930 that carried the old U.S. 49 over Black Creek. It still stands in the creek between the newer highway '
'bridge and the railroad.',
look='A rusty steel truss span over the dark water, just east of the present road.',
accn='At Brooklyn, beside the old highway. Look from the bank or from the creek. Whether the old bridge can be walked onto, and where '
'to stop, were not checked: do not stop on the highway bridge and do not climb out on the steel.',
links=[MD(34584)],
brick='no',stars='3'),

N('brooklyn-consolidated-school','Brooklyn Consolidated School','Brooklyn','ms','school','standing',31.05700,-89.18501,'exact','view','drive','','1925',
'A one-story brick consolidated school of 1925 by Robert E. Lee, built when country schools were moving out of two-story frame '
'buildings. It is now part of the South Forrest school campus.',
look='Two square towers with low pointed roofs on brackets shelter the two front doors, with a gabled parapet between them, in a '
'Spanish or Mediterranean manner.',
accn='8 Burborne Street. A school campus: look from the road, and do not walk the grounds in school hours.',
links=[MD(6280)],
arch='Robert E. Lee',archw='State inventory record, which speaks of this among architect Robert E. Lee\'s buildings',
brick='no',bcol='buff',stars='2'),

N('bay-springs-rosenwald-school','Bay Springs Rosenwald School','Eatonville','ms','school','standing',31.41600,-89.31320,'exact','view','drive','','1925',
'A one-room-deep wooden school of 1925 for Black children, built from plan number 20 of the Rosenwald Fund, which helped pay for '
'schools across the South. The state calls it a rare survivor of the rural Rosenwald schools. It has been a Mississippi Landmark '
'since 2012.',
look='A small white one-story frame building raised on piers, with a metal roof and a long bank of tall windows at one end.',
accn='In the country near Eatonville, north of Hattiesburg. Its owner and visiting arrangements were not checked: look from the road '
'and do not go onto the grounds without permission.',
links=[MD(100446,'State inventory record and photographs')],
brick='no',stars='3'),

N('new-york-hotel-fruitland-park','The New York, old Fruitland Park hotel','Fruitland Park','ms','hotel','standing',30.91591,-89.16801,'exact','view','drive','','1914',
'A shingled hotel of 1914 for Fruitland Park, a colony laid out to sell cut-over pine land to farmers from the North; the developer, '
'F. B. Mills, came from New York state. The National Register form calls it the best-kept building left from that venture.',
look='A wooden building covered in brown shingles, with a hipped roof, a big dormer of four windows and a deep front porch.',
accn='Fruitland Park Road, near Wiggins. A private house: look from the road.',
links=[NR(6292),MD(6292)],
brick='no',stars='3'),
]

PIN_NOTES={
'eaton-school-ruin-hattiesburg':'On the roofless walls seen on the aerial beside the flat-roofed addition.',
'hattiesburg-depot-southern-railway':'On the depot roof seen on the aerial, at the state inventory point.',
'old-hattiesburg-high-school':'On the building seen on the aerial, at the state inventory point.',
'forrest-county-courthouse':'On the courthouse roof seen on the aerial, at the state inventory point.',
'old-federal-building-hattiesburg':'On the red tile roof seen on the aerial at Pine and Forrest streets.',
'hattiesburg-post-office-1934':'On the roof seen on the aerial, at the state inventory point.',
'hattiesburg-city-hall-1923':'On the roof seen on the aerial at Forrest and Front streets.',
'hattiesburg-cultural-center-old-library':'On the red tile roof seen on the aerial, at the state inventory point.',
'main-street-methodist-hattiesburg':'On the church roof seen on the aerial.',
'old-first-presbyterian-hattiesburg':'On the church seen on the aerial, at the state inventory point.',
'east-sixth-street-uso':'On the gabled roof seen on the aerial, at the state inventory point.',
'eureka-school-hattiesburg':'On the school roof seen on the aerial, at the state inventory point.',
'kress-building-hattiesburg':'On the roof seen on the aerial, at the state inventory point.',
'forrest-hotel-hattiesburg':'On the tall building seen on the aerial, at the state inventory point.',
'lucas-administration-building-usm':'On the dome seen on the aerial.',
'mississippi-central-freight-depot-hattiesburg':'On the long roofless shell seen on the aerial.',
'old-us-49-bridge-black-creek':'On the truss seen in the creek on the aerial.',
'brooklyn-consolidated-school':'On the cross-hipped roof seen on the aerial.',
'bay-springs-rosenwald-school':'On the small building seen on the aerial, a few meters west of the state inventory point.',
'new-york-hotel-fruitland-park':'On the roof seen among the trees by Fruitland Park Road.',
}
