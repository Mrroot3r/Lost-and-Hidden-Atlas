# December 27, 2026: Stone County, Mississippi (batch ms_nydv), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) record pages, the National Register
# nomination for the McHenry house, state historical marker texts (HMdb), the Land Trust for the Mississippi Coastal
# Plain's page on Ramsey Springs, Wikipedia, free photographs on Wikimedia Commons, and dated aerial pictures for what
# still stands. Stars are this session's own judgement.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def R(n): return L('State historic resources inventory record (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(t,n): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m='+n)
CAMPUS='On the Perkinston campus of Mississippi Gulf Coast Community College, a college in use. Look from the campus walks and drives. Visitor rules and whether you can go inside were not checked.'
BATCH={'key':'ms_nydv','label':'Stone County, Mississippi','added':'2026-12-27 18:26'}

PLACES=[
N('george-mchenry-house-mchenry','George Austin McHenry House','McHenry','ms','house','standing',30.70827,-89.13838,'exact','view','drive','','1895–1901',
'Dr. George McHenry, a pharmacist turned physician, brought 54 families from the upper Midwest into these pine woods in 1889, and the town that grew up took his name. He built this house of yellow pine cut on his own homestead, and its second floor was in place by 1901. '
'McHenry boomed on lumber, with a bank, two hotels and six churches, then faded after the pine ran out. A fire on June 23, 1939 destroyed the business district. When the house was listed on the National Register in 1988 it was the oldest building left in town.',
look='A two-story white frame house with a two-story corner tower under a pointed roof with a copper weathervane, three big gables with cut bargeboards, and a porch on paired columns and arches that wraps round the front, behind a white picket fence.',
hook='The town founder\'s towered house, about all that is left of a boom town of 1,500.',
accn='A private home on McHenry Avenue at Fifth Street. Look from the street.',
links=[L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/88002223'),L('National Register nomination form (Park Service)','https://npgallery.nps.gov/GetAsset/a9fd33ff-d72f-4a7d-b210-82b018348064'),R('26123'),HM('McHenry','122361')],
brick='no',stars=3),

N('southern-oil-station-mchenry','Southern Oil filling station','McHenry','ms','shop','standing',30.70865,-89.13857,'exact','view','drive','','c.1930',
'A filling station of about 1930 with living or store space under the same roof. The state inventory calls it a rare example of how gas station design changed between the 1920s and the 1930s. The part beside the pumps was probably a grocery, and the rooms at one end were probably added later for boarders.',
look='When it was surveyed: a one-story building with a hipped roof, a canopy on a single steel post with brackets in a Y shape, several boarded windows and a porch on the added end. Its condition today was not checked; a roof showed there in July 2025.',
accn='On McHenry Avenue, just north of the McHenry House. Private property: look from the street.',
links=[R('2145906346')],
brick='no',stars=2),

N('stone-county-old-jail-wiggins','Old Stone County Jail','Wiggins','ms','jail','standing',30.85625,-89.13479,'exact','view','drive','','c.1918–1920',
'Stone County was made in 1916, and it built its first jail just south of its new courthouse. The building stopped being used as a jail late in the 1900s and was remodeled into county offices.',
look='A small two-story red brick block with a stepped parapet and stone-capped windows, as photographed in 2013.',
accn='320 East Cavers Avenue, just south of the courthouse. A county building: look from the street or the lot. Whether you can go inside was not checked.',
links=[R('2145894786'),W('Stone County Courthouse (Mississippi)')],
brick='yes',bcol='red',stars=2),

N('wiggins-depot-ms','Wiggins Depot','Wiggins','ms','rail','standing',30.86202,-89.13759,'exact','view','drive','','1910',
'The Gulf and Ship Island Railroad put up this wooden freight and passenger depot after the fire of January 21, 1910 burned the two-story one before it. Late in the 1990s the railroad then running the line meant to tear it down. The city took it, and in December 2000 moved it from its old spot east of the tracks to where it stands now.',
look='A long one-story wooden depot with wide eaves on chamfered posts, sliding freight doors braced with an X, paneled doors with small windows over them, and a raised platform.',
accn='At Hatten Avenue and First Street North. The state inventory said in 2014 that the county\'s economic development office used it. Look from outside; hours and whether you can go in were not checked.',
links=[R('26144'),HM('Gulf and Ship Island Railroad Depot','122363')],
brick='no',bcol='none',stars=2),

N('wiggins-city-hall-firehouse-museum','City Hall and Firehouse Museum','Wiggins','ms','gov','standing',30.85933,-89.13760,'exact','open','drive','','1915',
'Wiggins built this as its city hall in 1915, with offices in the front and the jail in the back. It later served the fire department, City Hall lettering was still on it in 2021, and in 2013 retired Stone County teachers opened a museum of town and county history there, the Old Firehouse Museum.',
look='Painted brick with a hipped roof, an arched front door with a brick arch and keystone, and rounded rafter ends under the eaves. Flat-roofed wings were added later; one carries the museum sign. Exhibits include logging tools and a World War II memorial.',
accn='117 First Street North. Opening days and times were not checked; the county tourism page gives the museum\'s telephone as 601-928-8089.',
hours='?',
links=[R('100757'),L('Mississippi Gulf Coast National Heritage Area: Old Firehouse Museum','https://msgulfcoastheritage.ms.gov/historic/museums/old-firehouse-museum/'),L('Explore Stone County: Museum of Wiggins','https://explorestonecounty.com/play/old-firehouse-museum/')],
brick='no',bcol='painted',stars=2),

N('pine-hill-downtown-wiggins','Pine Hill, old downtown Wiggins','Wiggins','ms','town','standing',30.85783,-89.13655,'area','public','walk','','1910–1930',
'On January 21, 1910 a fire took more than half of the Wiggins business district, 41 businesses and the depot with it. The town rebuilt in brick. From then until the 1960s the shops on both sides of Pine Avenue, running downhill east of the railroad, were the middle of town, until the new US 49 drew business away.',
look='One sloping block with a street surfaced in brick and mostly one-story shop fronts of the 1910s to 1930s: stepped and corbeled parapets, angled entries, arched windows at number 145, and the old post office at number 135. The two-story frame Straub Theatre, about 1925, is at number 203.',
hook='A small brick main street built all at once after a fire.',
accn='Pine Avenue is a public city street. The buildings are private businesses.',
links=[W('Wiggins, Mississippi'),HM('City of Wiggins','122362'),R('2145906318'),R('100756')],
brick='some',bcol='mixed',stars=3),

N('masonic-hall-wiggins-ms','Wiggins Masonic Hall','Wiggins','ms','lodge','standing',30.85859,-89.13757,'exact','view','drive','','1920',
'The two-story lodge hall of Wiggins Lodge No. 481, Free and Accepted Masons, put up in 1920 in the Mission style.',
look='When it was surveyed: a gable-front building with a showy shaped parapet, a porch on big square brick piers, and stucco heads and sills on the windows.',
accn='132 First Street South. A lodge building: look from the street.',
links=[R('26143')],
brick='?',stars=2),

N('home-school-big-level-ms','H.O.M.E. School classroom building','Big Level','ms','school','standing',30.83438,-89.04418,'exact','view','drive','','1936',
'Four country schools, Hope, Odom, Marion and Ena, joined in 1912, and the new school took their initials. In 1936 the National Youth Administration, a New Deal work program, put up this concrete block classroom building on its ten-acre campus. The school closed in 1972 when its pupils went to Wiggins, and the building was reopened in 2004 as the Big Level Community Center.',
look='A long one-story concrete block school with a stepped Art Deco surround at the entrance and ribbons of tall 9-over-9 windows. A state historical marker stands by City Bridge Road.',
accn='1350 City Bridge Road, about nine tenths of a mile south of Highway 26. Look from the road; when the community center is open was not checked.',
links=[R('26147'),HM('H.O.M.E. Consolidated School','197263')],
brick='no',bcol='none',stars=2),

N('huff-hall-perkinston','Huff Hall','Perkinston','ms','school','standing',30.78322,-89.14300,'exact','view','walk','','1912',
'The oldest building on the Perkinston campus, named for the first principal of the Harrison County Agricultural High School, which became today\'s community college. In its first year it held the offices and the staff, and boys and girls both lived in it. It was a dormitory until 1987 or 1988.',
look='Two stories of red brick and stucco with brick pilasters topped by terra cotta Corinthian capitals, open rafter ends, and front gables with mock timbering and knee braces. The windows are modern replacements.',
accn=CAMPUS,
links=[R('26131'),W('Perkinston, Mississippi')],
brick='yes',bcol='red',stars=2),

N('stone-hall-perkinston','Stone Hall','Perkinston','ms','school','standing',30.78267,-89.14361,'exact','view','walk','','1915',
'Built in 1915 as the girls\' dormitory of the agricultural high school that became today\'s community college. A dining room designed by the architect Wilfred S. Lockyer was finished in its lowest floor in 1927. Students lived here until 1987 or 1988, and the inside was remade into offices in the 1990s.',
look='Red brick and stucco in the Craftsman manner to match Huff and Jackson halls: Corinthian pilasters, open rafter ends, knee braces and finials under a gable-on-hip roof. The front door was moved up to the second floor.',
accn=CAMPUS,
links=[R('26132')],
brick='yes',bcol='red',stars=2),

N('jackson-hall-perkinston','Jackson Hall','Perkinston','ms','school','standing',30.78296,-89.14249,'exact','view','walk','','1925–1926',
'Built as a boys\' dormitory and finished in February 1926; a fire in 1927 did it little harm. Students called it Varsity Hall in the 1950s, and it took the name Jackson Hall after work in 1956. It became offices in the late 1980s.',
look='Two stories of red brick with pale terra cotta Corinthian capitals on the pilasters, open rafter ends and a front porch with JACKSON HALL on it. The porch was added in 2000 and the windows are replacements.',
accn=CAMPUS,
links=[R('26133')],
brick='yes',bcol='red',stars=2),

N('harrison-hall-perkinston','Harrison Hall','Perkinston','ms','school','standing',30.78188,-89.14282,'exact','view','walk','','1936–1937',
'A women\'s dormitory for 110, built in 1936 and 1937 with Works Progress Administration and Public Works Administration money and county bonds, and the largest building on the campus at the time. The state calls it the most intact of the older buildings there. It is a Mississippi Landmark.',
look='A long two-story brick building shaped like an E, in the Colonial Revival style: a pediment over the middle, a half-round porch on columns, and low eyebrow dormers in the hipped roof. An addition went on the back in the 2010s.',
accn=CAMPUS,
links=[R('26136')],
brick='yes',bcol='red',arch='Vinson B. Smith Jr.',archw='State historic resources inventory record',stars=2),

N('st-paul-methodist-church-bond','St. Paul United Methodist Church','Bond','ms','worship','standing',30.89849,-89.16926,'exact','view','drive','','c.1925',
'A concrete block church of about 1925 in what was a big sawmill town. By 1907 Bond had several stores and churches and one of the largest sawmills in Mississippi; the mill was taken down in 1920. A news item of 1984 suggests this was a Black congregation, and an obituary of 2014 says it had disbanded.',
look='When it was surveyed: a one-story block church with a squat bell tower over the front gable, block pilasters down the sides and a pair of wooden two-panel doors. Its condition today was not checked; a roof showed there in July 2025.',
accn='11 Center Street, Bond. Look from the street.',
links=[R('2145906345'),W('Bond, Mississippi')],
brick='no',bcol='none',stars=2),

N('new-prospect-church-bond','New Prospect Missionary Baptist Church','Bond','ms','worship','standing',30.90086,-89.16897,'exact','view','drive','','c.1925',
'A small church in the old sawmill town of Bond, dated about 1925 by the state inventory, though the survey found no record of when it was built; it is on a map of 1947. News items of the 1940s and 1950s point to a Black congregation.',
look='A one-story concrete block church on concrete piers, since covered in vinyl siding, with a metal roof and later additions.',
accn='14 Bullis Avenue, Bond. Look from the street; service times were not checked.',
links=[R('33182'),W('Bond, Mississippi')],
brick='no',bcol='none',stars=2),
]

PIN_NOTES={
 'george-mchenry-house-mchenry':'On the house roof, at the state inventory point, checked against the aerial picture.',
 'southern-oil-station-mchenry':'On the building at the state inventory point, on an aerial picture of July 2025.',
 'stone-county-old-jail-wiggins':'On the small flat-roofed block south of the courthouse, at the state inventory point.',
 'wiggins-depot-ms':'On the depot roof, at the state inventory point, checked against the aerial picture.',
 'wiggins-city-hall-firehouse-museum':'The state inventory point, on the building at First Street North.',
 'pine-hill-downtown-wiggins':'On Pine Avenue in the middle of the shop block.',
 'masonic-hall-wiggins-ms':'On the building at the state inventory point, checked against the aerial picture.',
 'home-school-big-level-ms':'On the long school building, at the state inventory point, checked against the aerial picture.',
 'huff-hall-perkinston':'On the building at the state inventory point, checked against the aerial picture.',
 'stone-hall-perkinston':'On the building at the state inventory point, checked against the aerial picture.',
 'jackson-hall-perkinston':'On the building at the state inventory point, checked against the aerial picture.',
 'harrison-hall-perkinston':'On the building at the state inventory point, checked against the aerial picture.',
 'st-paul-methodist-church-bond':'On the building at the state inventory point, on an aerial picture of July 2025.',
 'new-prospect-church-bond':'On the building at the state inventory point, on an aerial picture of July 2025.',
}
