#!/usr/bin/env python3
# Sunflower County, Mississippi (Indianola, Moorhead, Ruleville, Drew, Inverness and the country between), batch ms_hltw,
# December 27, 2026. Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages
# and survey photographs), its National Register forms for the Indianola Historic District, the Heathman Plantation
# Commissary, the Ruleville Depot and the Woodburn Bridge, the B.B. King Museum's own page, the Historical Marker Database
# and ECOnews on the Drew School's listing. Every pin was looked at on a USDA aerial of June 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def DIST(n,t): return L('National Register form, '+t+' (PDF)','https://www.apps.mdah.ms.gov/nom/dist/%d.pdf'%n)
def PROP(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
INDI=DIST(207,'Indianola Historic District')

BATCH={'key':'ms_hltw','label':'Mississippi: Sunflower County','added':'2026-12-27 04:03'}

SIDEWALK='See it from the public sidewalk. It is a private or business building unless said otherwise.'

PLACES=[
# ---- Indianola ----
N('indianola-bank-front-avenue','Old Indianola Bank (the castle-front bank)','Indianola','ms','bank','standing',33.45203,-90.65155,'exact','view','walk','','c.1900',
'A two-story brick bank built about 1900 with a front like a small castle. The National Register form calls it one of the two most '
'monumental buildings downtown and suggests the battlements were meant to say that money was safe inside.',
look='At 104 Front Avenue: a crenellated tower at each end of the front, the right one a little taller, brick arches over big keystones, '
'and a large square clock bearing "Indianola Bank" hung over the door. The form says the clock is said to have come from the Whitney '
'National Bank in New Orleans in the 1940s, and a local historian told its authors it was a Tiffany clock.',
accn=SIDEWALK,
links=[INDI,MD(37038)],
brick='?',stars='4'),

N('sunflower-bank-indianola','Old Sunflower Bank with the corner tower','Indianola','ms','bank','standing',33.45168,-90.6503,'exact','view','walk','','c.1901–1903',
'A two-story brick bank building at Main Street and Court Avenue. The state inventory dates it about 1901 to 1903; one passage of the '
'National Register form gives about 1901 and another 1897.',
look='A tower on the corner with a metal pyramid roof, open at street level around the arched entries; brick arches with stone '
'keystones, a corbelled cornice, leaded-glass doors and transoms, and white marble wainscot beside the door (as described in the 2008 '
'form).',
accn=SIDEWALK,
links=[INDI,MD(2145884841)],
brick='?',stars='3'),

N('indianola-masonic-hall','Indianola Masonic hall','Indianola','ms','lodge','standing',33.45198,-90.65048,'exact','view','walk','','c.1908',
'A two-story brick business building of about 1908 on Main Street that the state inventory records as the hall of Indianola Lodge '
'No. 450 of the Masons and Indianola Chapter No. 44 of the Order of the Eastern Star. The inventory also lists a post office among its past uses.',
look='At 115 Main Street: a flat parapet, four double-hung windows on the upper floor and a recessed pair of wood doors between display '
'windows. Whether the lodge still meets there is not checked.',
accn=SIDEWALK,
links=[MD(2145884837),INDI],
brick='?',stars='2'),

N('indianola-post-office-1935','Indianola Art Moderne post office','Indianola','ms','post','standing',33.453359,-90.650871,'exact','view','walk','','1935',
'A one-story stucco post office of 1935 in the Art Moderne style. The National Register form calls it a locally rare example of the style.',
look='At 100 West Percy Street: a flat roof, a belt course below the top of the wall, tall 12-over-12 wood windows and the doors set in a '
'concrete surround.',
accn='See it from the street. Post office hours are not checked.',
links=[INDI,MD(26156)],
brick='no',bcol='maybe',stars='2'),

N('first-baptist-church-indianola','First Baptist Church of Indianola','Indianola','ms','worship','standing',33.453365,-90.650259,'exact','view','walk','','1911',
'A brick church of 1911 crowned by a wooden dome, in the Neoclassical style.',
look='At 203 West Percy Street: the central dome with a metal bell-shaped cap and small bell tower, four large concrete Ionic columns, '
'corbelled brick quoins and art-glass windows.',
accn='A working church; see it from the sidewalk. Service times are not checked.',
links=[INDI,MD(37037)],
brick='yes',bcol='red',stars='3',hours='?'),

N('first-methodist-church-indianola','First Methodist Church of Indianola','Indianola','ms','worship','standing',33.450963,-90.649296,'exact','view','walk','','1927–1928',
'A Neoclassical brick church of 1927 and 1928, raised on a basement.',
look='At 205 Second Street: a tall portico on Tuscan columns, a half-round vent in the gable, a stone tablet cut "First Methodist Church" '
'over the door, and stained-glass windows with brick and stone arches.',
accn='A working church; see it from the sidewalk. Service times are not checked.',
links=[INDI,MD(42730)],
brick='?',stars='2',hours='?',stone='First Methodist Church',stonew='The National Register form for the Indianola district, which quotes the stone tablet over the door'),

N('gilmore-ginnery-bb-king-museum','Gilmore cotton gin, now part of the B.B. King Museum','Indianola','ms','industry','standing',33.449622,-90.645688,'exact','open','walk','','1925',
'A hip-roofed brick cotton gin house built in 1925 as the Gilmore Ginnery. The state says brick gin houses became less common once '
'standard metal gin buildings came in during the 1930s. It is now part of the B.B. King Museum and Delta Interpretive Center, '
'and the Blues Trail marker there says King worked in this gin as a young man.',
look='Two stories of red brick with rows of arched windows under a metal roof. The museum\'s newer wings stand beside it.',
accn='The B.B. King Museum at 400 Second Street. The museum page gives Tuesday to Saturday, 10 a.m. to 5 p.m., closed Sunday and Monday '
'and some holidays. Admission is not checked.',
hours='Tuesday to Saturday, 10 a.m. to 5 p.m.; closed Sunday, Monday and some holidays',
links=[L('B.B. King Museum','https://bbkingmuseum.org/'),MD(40314),INDI],
brick='yes',bcol='red',stars='3'),

N('caruthers-house-indianola','Caruthers House, a Queen Anne house with a tower','Indianola','ms','house','standing',33.453467,-90.647188,'exact','view','walk','','c.1904',
'A two-story wooden Queen Anne house of about 1904.',
look='At 207 East Percy Street: a corner tower with a pyramid roof, a bracketed cornice and diamond windows on the third floor, a porch '
'on Ionic columns wrapping the front, a Palladian window in the front gable and a small five-sided dormer.',
accn='A private home. Look from the sidewalk only.',
links=[INDI,MD(26151)],
brick='no',stars='2'),

# ---- West and south of Indianola ----
N('heathman-plantation-commissary','Billups (Heathman) Plantation commissary','Indianola','ms','shop','standing',33.440356,-90.718694,'exact','view','drive','','1911',
'The two-story brick store of a cotton plantation, built in 1911 in place of an 1889 one, about four miles west of Indianola beside the '
'railroad. It served the sharecroppers who lived on the place, and also held a post office and a voting precinct. The plantation itself '
'began in 1848 with enslaved workers.',
look='A stepped brick parapet, a painted "Billups Plantation" sign across the front in a 2008 photograph, and wooden storefronts. A seed '
'house and a large bell on a metal frame stand nearby. The 2012 National Register form describes store shelves, a pressed-tin ceiling, '
'a hand-worked freight lift and old medical equipment still inside; the interior is not open and was not checked.',
accn='Listed on the National Register in 2012. Look from Heathman Road, near US 82. Owner and access not checked; do not cross onto the '
'property without permission.',
links=[PROP(26166),MD(26166),L('Wikipedia: Heathman Plantation','https://en.wikipedia.org/wiki/Heathman_Plantation')],
brick='yes',bcol='red',stars='3'),

N('woodburn-swing-bridge','Woodburn swing bridge over the Big Sunflower River','Indianola','ms','bridge','standing',33.387615,-90.705824,'exact','view','drive','','c.1916',
'A steel truss bridge of about 1916 whose middle span turned on a pier to let riverboats through. It has been out of use since about '
'1985. It is 398 feet long: a swinging span of 228 feet between two fixed trusses.',
look='Rusty steel trusses on a concrete pier in the middle of the river, seen beside the present county road bridge. The state made it a '
'Mississippi Landmark in 1987 and it was listed on the National Register in 1988.',
accn='The old bridge is closed; do not walk onto it. Look from the county road at the present bridge and pull off only where it is safe.',
links=[PROP(26164),MD(26164),W('Woodburn Bridge')],
brick='no',stars='4'),

N('woodburn-plantation-house','Woodburn Plantation house','Indianola','ms','mansion','standing',33.373571,-90.70244,'exact','view','drive','','1917–1918',
'A Neoclassical stone house of 1917 and 1918 on a cotton plantation south of Indianola. The state inventory calls it very ornate and '
'says it would be remarkable anywhere in Mississippi, especially out in the middle of the Delta.',
look='In 2011 photographs: two and a half stories of pale cut stone, a columned front, an arched side porch and brick gate posts at the drive.',
accn='A private home set back from Woodburn Road. Look from the road only; trees hide part of it.',
links=[MD(26179),MD(26178,'State record for Woodburn Plantation')],
brick='no',stars='3'),

N('woodburn-plantation-store','Woodburn Plantation store','Indianola','ms','shop','standing',33.373029,-90.702928,'exact','view','drive','','1890',
'The frame commissary of Woodburn Plantation, dated 1890 by the state. A 2012 National Register form for a neighboring plantation '
'called it a frame building in poor condition.',
look='In 2011 and 2014 photographs: a weathered wooden store with a tall false front, a porch on posts, many-paned windows and brick '
'piers under the floor, with parts of the front broken. The roof still showed on a 2025 aerial photograph; its present condition from '
'the road is not checked.',
accn='Private farm property on Woodburn Road. Look from the road only.',
links=[MD(26182),PROP(26166,'National Register form, Heathman commissary (PDF), which describes this store')],
brick='no',stars='3'),

N('kings-daughters-hospital-indianola','Old King\'s Daughters Hospital','Indianola','ms','inst','standing',33.456954,-90.649526,'exact','view','walk','','1938–1939',
'A one-story brick hospital of 1938 and 1939, in use in the state record as a rural health clinic.',
look='At 100 Baker Street East: a rounded white bay with a band of glass block, in the streamlined manner of its time, set into the brown '
'brick wings (2016 photographs).',
accn='A medical building in use. See it from the street; do not go in unless you have business there.',
links=[MD(2145889865)],
brick='no',bcol='dark',stars='2'),

# ---- Moorhead ----
N('where-the-southern-crosses-the-dog','Where the Southern crosses the Dog','Moorhead','ms','rail','traces',33.449107,-90.506899,'exact','view','walk','','1897',
'The spot where the Southern Railroad crossed the Yazoo Delta Railroad, nicknamed the Yellow Dog, from 1897. It was one of the busiest '
'rail points in the central Delta, and the line about it passed into the blues. W.C. Handy wrote "The Yellow Dog Rag" in 1914.',
look='The crossing tracks. The east-west line is still in use; the state inventory said in 2004 that only a 35-foot piece of the north-south '
'Yellow Dog track remained, and 2014 photographs show the old line made into a walkway. A state historical marker of 2005 stands by the '
'crossing.',
accn='At West Delta Avenue and Southern Avenue in Moorhead. The tracks are railroad property: look from the street and the marker, and stay off the live line.',
links=[L('HMdb: Where the Southern Crosses the Yellow Dog marker','https://www.hmdb.org/m.asp?m=77207'),MD(39451),MD(26221,'State record for the Moorhead depot')],
brick='no',stars='2'),

N('moorhead-depot','Moorhead railroad depot','Moorhead','ms','rail','standing',33.450404,-90.50688,'exact','view','walk','','c.1899',
'The Yazoo & Mississippi Valley Railroad\'s wooden depot of about 1899, the last building left from the railroad days that made '
'Moorhead. It was moved to its present place in 1990 and is a Mississippi Landmark.',
look='A one-story board depot with a hip roof, painted pale yellow over red in 2015, with plank walks and steps to the doors.',
accn='See it from the public streets beside the crossing. Whether it opens to visitors is not checked.',
links=[MD(26221)],
brick='no',stars='2'),

# ---- Ruleville ----
N('ruleville-depot','Ruleville depot','Ruleville','ms','rail','standing',33.727312,-90.552544,'exact','view','walk','','1930',
'The Illinois Central depot, built in 1930 after the railroad bought the old Yazoo Delta line. It closed in 1978, stood empty nine '
'years, served as storage and was given to the Ruleville Chamber of Commerce in 1996.',
look='A one-story frame depot with a hip roof and very wide eaves, shingled walls over a beadboard skirt, a long loading platform, '
'double freight doors and, in the 1999 form, the old wooden signal control pole.',
accn='Listed on the National Register in 1999. At East Floyce and North Front Streets, beside the city park. Hours and whether you can '
'go inside are not checked.',
links=[PROP(26249),MD(26249)],
brick='no',stars='2'),

N('old-ruleville-baptist-church','Old Ruleville Baptist Church','Ruleville','ms','worship','standing',33.729833,-90.54917,'exact','view','walk','','1927',
'A Neoclassical church building of 1927, recorded by the state as the old Ruleville Baptist Church.',
look='At 366 North Ruby Avenue. No description or photograph was found; the building is large on a 2025 aerial photograph. Its present '
'use and interior are not checked.',
accn='See it from the sidewalk.',
links=[MD(26250)],
brick='?',stars='2'),

# ---- Drew ----
N('drew-rosenwald-school','Drew Rosenwald School','Drew','ms','school','standing',33.810225,-90.524717,'exact','view','walk','','1929',
'A school for Black children built in 1929 with help from the Julius Rosenwald Fund, to a T-shaped plan by the architect James M. Spain. '
'A fund card lists a total cost of $10,200, of which $1,500 came from the fund. It was listed on the National Register on November 18, 2026.',
look='A long one-story building with wings, much enlarged from the first plan, at 130 West Shaw Avenue. Rows of tall windows were the '
'mark of Rosenwald designs; what survives of them here is not checked.',
accn='Owner and present use not checked. See it from the street.',
links=[L('ECOnews: the Drew School joins the National Register','https://www.ecoticias.com/en/drew-rosenwald-school-mississippi-national-register/54751/'),
L('Mississippi History Now: Rosenwald schools in Mississippi','https://mshistorynow.mdah.ms.gov/issue/rosenwald-schools-in-mississippi'),MD(39546)],
brick='?',stars='3',arch='James M. Spain',archw='Mississippi History Now, which names James M. Spain as architect of the 1929 T-plan Drew School'),

N('drew-methodist-church','Drew Methodist Church','Drew','ms','worship','standing',33.810054,-90.529841,'exact','view','walk','','1914',
'A church of 1914 in downtown Drew.',
look='At 101 South Church Street. No description or photograph was found; the building and its hip roofs show on a 2025 aerial photograph.',
accn='See it from the sidewalk. Service times and interior are not checked.',
links=[MD(102146)],
brick='?',stars='2',hours='?'),

# ---- Inverness ----
N('all-saints-church-inverness','All Saints Episcopal Church','Inverness','ms','worship','standing',33.356004,-90.590305,'exact','view','walk','','c.1905',
'A former schoolhouse of about 1905, remodeled in 1914 to serve as an Episcopal church and consecrated on June 21 of that year. The state '
'records the style as Gothic Revival.',
look='At the southwest corner of Fifth Street and Old Highway 49. Interior not checked.',
accn='See it from the street. Whether services are still held is not checked.',
links=[MD(26204)],
brick='?',stars='2',hours='?'),
]

PIN_NOTES={
 'indianola-bank-front-avenue':'On the building at 104 Front Avenue, from the address, checked on the aerial.',
 'sunflower-bank-indianola':'State inventory position on the corner building at Main Street and Court Avenue, checked on the aerial.',
 'indianola-masonic-hall':'State inventory position, moved a few yards onto the roof on the aerial.',
 'indianola-post-office-1935':'State inventory position, on the building on the aerial.',
 'first-baptist-church-indianola':'State inventory position, on the domed church on the aerial.',
 'first-methodist-church-indianola':'State inventory position, on the church on the aerial.',
 'gilmore-ginnery-bb-king-museum':'State inventory position, on the gin house on the aerial.',
 'caruthers-house-indianola':'State inventory position, on the house on the aerial.',
 'heathman-plantation-commissary':'State inventory position, on the store beside the railroad on the aerial.',
 'woodburn-swing-bridge':'On the old trusses, which show clearly on the aerial.',
 'woodburn-plantation-house':'State inventory position, on the house on the aerial. It is private.',
 'woodburn-plantation-store':'State inventory position, on the long store building on the aerial. It is private.',
 'kings-daughters-hospital-indianola':'State inventory position, on the building on the aerial.',
 'where-the-southern-crosses-the-dog':'On the track at the crossing, as the state inventory and the marker place it.',
 'moorhead-depot':'State inventory position, on the depot on the aerial.',
 'ruleville-depot':'State inventory position, on the depot on the aerial.',
 'old-ruleville-baptist-church':'State inventory position, on the church on the aerial.',
 'drew-rosenwald-school':'State inventory position, on the school on the aerial.',
 'drew-methodist-church':'State inventory position, on the church on the aerial.',
 'all-saints-church-inverness':'State inventory position, on the church on the aerial.',
}
