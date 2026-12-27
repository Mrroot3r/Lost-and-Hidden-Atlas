#!/usr/bin/env python3
# Tunica County, Mississippi (the town of Tunica, Robinsonville and Tunica Resorts), batch ms_ahuq, December 26, 2026. Sources:
# the Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs of
# 2022), its National Register form for the Tunica Historic District, the Historical Marker Database (marker texts and
# photographs), the Tunica Convention and Visitors Bureau and the Hollywood Cafe's own page. Every pin was looked at on an
# aerial picture. The Abbay & Leatherman building was added on the owner's word the same evening; nothing read dates it.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def HM(n,t): return L('Historical marker: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
DIST=L('National Register form, Tunica Historic District (PDF)','https://www.apps.mdah.ms.gov/nom/dist/188.pdf')

BATCH={'key':'ms_ahuq','label':'Mississippi: Tunica County','added':'2026-12-26 23:20'}

PLACES=[
N('old-tunica-county-jail','Old Tunica County Jail','Tunica','ms','jail','standing',34.68900,-90.38012,'exact','view','walk','','1894',
'The county\'s old brick jail, behind the courthouse. Tunica became the county seat in 1888. The National Register form, citing a '
'1942 federal records survey, says the first jail burned in 1894 and was rebuilt in the same Romanesque Revival style for $10,299. '
'It has been a Mississippi Landmark since 1986.',
look='Two stories of red brick with a square entry tower, round brick arches, a band of staggered brickwork under the eaves and a '
'red hip roof with a pointed cap on the tower (the form says copper). State photographs of June 2022 showed the windows boarded, '
'vines over the back walls, and the barred cells and their locks still in place upstairs. Its condition since then was not checked.',
accn='Behind the Tunica County Courthouse, off School Street. Look from the street and the courthouse grounds. No page read says it '
'is open to visitors, and who to ask about going in was not checked.',
links=[MD(20011,'State inventory record and photographs'),DIST],
brick='yes',bcol='red',stars='4'),

N('tunica-county-penal-farm-building','Tunica County Penal Farm Building','Tunica','ms','jail','standing',34.69961,-90.38272,'exact','view','drive','','1934',
'The main building of the county penal farm, put up in 1934 as a Civil Works Administration project to designs by N. W. Overstreet '
'and A. H. Town of Jackson. The state inventory calls it a "modernistic" building, apparently of poured concrete. It has been a '
'Mississippi Landmark since 2004 and now stands disused.',
look='A low concrete front with stepped, fluted piers round a tall doorway, angled bays of steel windows to each side and a bronze '
'dedication plaque. State photographs of June 2022 showed broken windows, streaked and mossy walls and old furniture inside. An aerial '
'picture of August 2025 still showed the building; the state of its walls and roof since 2022 was not checked.',
accn='5200 Old Mhoon Landing Road (also given as Pritchard Road). It sits back from the road among work yards. Look from the road. '
'Who owns it and who to ask about going closer were not checked; do not go in.',
links=[MD(20020,'State inventory record and photographs'),L('Tunica County Penal Farm on the Mississippi state archives finding aid','https://finding.mdah.ms.gov/government-records/163-0')],
arch='N. W. Overstreet; A. Hays Town',archw='State inventory: designed by architects N.W. Overstreet and A.H. Town; the plaque reads N. W. Overstreet & Town, Architects',
stone='TUNICA COUNTY PENAL FARM BUILDING ERECTED 1934 THROUGH CIVIL WORKS ADMINISTRATION',stonew='Read from a state inventory photograph of the plaque, taken June 2022',
brick='no',stars='3'),

N('downtown-tunica','Downtown Tunica historic district','Tunica','ms','town','standing',34.68900,-90.38292,'site','public','walk','','c.1890–1950s',
'Tunica was laid out in 1884 beside the new railroad and won the county seat from Austin in 1888. Its stores face each other across '
'a broad median where the tracks of the Yazoo and Mississippi Valley Railroad ran until they were lifted. The National Register form '
'(2006) counts 121 contributing buildings in the district.',
look='Brick sidewalks and mostly one and two-story brick storefronts along Main Street and Edwards Avenue. Look for the two-story '
'Leo Lesser Building of 1909, Lane\'s Barber Shop building of 1918 at 1246 Edwards Avenue, the small Dulaney law office of about 1893 '
'with its gingerbread trim at 990 Harris Street, and the old Masonic hall of about 1900 at 1330 Edwards Avenue. Nearby are the '
'Gothic Episcopal Church of the Epiphany (about 1921), First Baptist Church (1926), the Methodist church (1941–42) and the old school '
'buildings at the south end of the district.',
accn='See it from the public sidewalks, with street parking on Main Street and Edwards Avenue. The buildings are private businesses, '
'churches and homes.',
links=[DIST,HM(263194,'Leo Lesser Building'),HM(263094,'Lane\'s Barber Shop')],
brick='some',bcol='mixed',stars='3'),

N('tunica-county-courthouse','Tunica County Courthouse','Tunica','ms','gov','standing',34.68885,-90.38059,'exact','open','walk','','1922–1923',
'The county\'s second courthouse in Tunica, designed by Frank P. Gates and built by the Algernon Blair Construction Company after the '
'first one burned on January 17, 1920. It is a Mississippi Landmark. A marker says all that is left of the first courthouse is the '
'concrete base of one column. The marker calls that building Greek Revival; the National Register form calls it Romanesque Revival.',
look='Two and a half stories of dark brick with pale stone trim under a steep roof of red terra cotta tile, with dormer windows and a '
'clock on the central block.',
accn='1300 School Street. A working county courthouse; its office hours were not found on any page read.',
links=[MD(20010),DIST,HM(263099,'1888 Courthouse')],
arch='Frank P. Gates',builder='Algernon Blair Construction Co.',archw='National Register form for the Tunica Historic District',
brick='no',bcol='dark',stars='3',hours='?',
trig='yes',legow='National Register form: "egg and dart cornice, triglyphs, metopes and pilasters with Ionic capitals"'),

N('planters-hotel-tunica','Planters Hotel building (1245–1251 Main Street)','Tunica','ms','hotel','standing',34.68869,-90.38350,'exact','view','walk','','c.1890',
'Leo Lesser built this block in 1890 (the state inventory says about 1898). It opened as the Drummer\'s Hotel, for travelling '
'salesmen, and became the Planter\'s Hotel. The Bank of Tunica was downstairs from 1899 until it failed in 1913, and a grocery held '
'the next storefront for decades. A marker says the upper floor has since been made into offices.',
look='A long two-story front of red brick with a stepped and toothed cornice, a row of tall arched windows with pale painted hoods '
'and cast iron columns at the storefronts.',
accn='1245–1251 Main Street, private businesses. Look from the sidewalk.',
links=[HM(263095,'1245 Main Street'),HM(263193,'1249 Main Street'),HM(263096,'1251 Main Street'),DIST,MD(20019)],
brick='yes',bcol='red',stars='3'),

N('hotel-marie-tunica','Hotel Marie','Tunica','ms','hotel','standing',34.68930,-90.38338,'exact','view','walk','','1918',
'W. R. Kirby built the Hotel Marie and named it for his wife, Marie. A marker says it burned in March 1918 and reopened that '
'December, when trains stopped in town many times a day and W. C. Handy played for dances here. It has since held a bank, '
'drugstores, the police department and offices. The state inventory dates the building to about 1910.',
look='A two-story corner block of red brick with a cut-off corner doorway, stone lintels, belt course and cornice, and small '
'square vents in the parapet.',
accn='1301 Main Street, at Fox Island Road. Look from the sidewalk. A marker put up by Tunica Main Street says it was restored as a '
'restaurant; whether one is open now was not checked.',
links=[HM(263097,'Hotel Marie'),DIST,MD(20018)],
brick='yes',bcol='red',stars='3'),

N('tate-log-house','Tate Log House','Tunica','ms','house','standing',34.68757,-90.38108,'exact','view','walk','','1840s',
'A dogtrot log house of cypress, two rooms with an open passage between, built in the 1840s on land near Robinsonville. It was a '
'plantation commissary from 1890. It was moved to OK Landing near Austin in the early 1990s and moved again in 2000, when it was '
'given to the Tunica Museum and brought into town.',
look='Squared log walls with notched corners, a steep shingle roof and a tall brick chimney. The open passage has been closed in with '
'glass doors, and there is a wooden ramp.',
accn='Magnolia Street at School Street. See it from the sidewalk and the lawn. Days it opens inside were not found on any page read.',
links=[HM(263100,'The Tate Log House'),MD(36191)],
brick='some',bcol='red',stars='3'),

N('tunica-full-service-station','Old Standard Oil service station (Tunica Full Service)','Tunica','ms','shop','standing',34.69034,-90.38197,'exact','view','walk','','1927',
'Standard Oil built this filling station in 1927 on what was then the main road of U.S. 61; the highway was moved in 1937. It stayed '
'a station for decades and closed in 2003. A marker says new owners restored it in 2009. The state inventory dates it to 1928, and '
'the National Register form calls it a Pure Oil station of about 1920.',
look='A small white-painted brick station with green window frames and doors, a green metal roof and a pump canopy.',
accn='1364 Edwards Avenue (the state inventory gives 1363), at River Road. A business on private ground; look from the street. Its '
'hours were not checked.',
links=[HM(263195,'Tunica Full Service'),DIST,MD(33166)],
brick='no',bcol='painted',stars='2'),

N('hollywood-cafe-commissary-robinsonville','Hollywood Cafe (old Harbert plantation commissary)','Robinsonville','ms','shop','standing',34.81747,-90.31560,'exact','open','drive','','c.1915',
'This was the commissary, the company store, of the B. F. Harbert plantation. The blues singer Son House, who lived on the '
'plantation, played here. The Hollywood Cafe, a restaurant that began in another commissary at Hollywood, Mississippi, moved in '
'in 1984. The state inventory dates the building to about 1915.',
look='A long, low painted brick store with the old paint wearing through to the brick, a flat front and the cafe\'s name lettered '
'high on it, with a Mississippi Blues Trail marker outside.',
accn='1585 Old Commerce Road, Robinsonville, a restaurant with its own parking lot.',
links=[L('The Hollywood Cafe','https://www.thehollywoodcafe.com/'),HM(174082,'The Hollywood Cafe'),MD(19885)],
brick='no',bcol='painted',stars='2',hours='Mon–Thu 11–8, Fri–Sat 11–9; closed Sunday'),

N('dundee-depot-gateway-to-the-blues','Old Dundee depot (Gateway to the Blues Museum)','Tunica Resorts','ms','rail','standing',34.84030,-90.27320,'exact','open','drive','','c.1895',
'The wooden depot of Dundee, at the south end of the county, built at the end of the 1800s. It had been used as a grain shed when '
'it was given to the county, moved north to U.S. 61 about 2011 and restored as the front of the Gateway to the Blues Museum, which '
'opened in 2015. The county tourism chairman called it the last original depot left in Tunica County.',
look='A small frame depot with a wide hip roof and deep eaves, joined to the newer museum building and visitor center.',
accn='13625 U.S. 61 North, with parking on site.',
links=[L('Tunica Convention and Visitors Bureau: hours','https://tunicatravel.com/connect-with-tunica/'),L('Gateway to the Blues Visitor Center on the Move (2011)','https://tunicatravel.com/blog/gateway-to-the-blues-visitor-center-on-the-move/'),W('Dundee, Mississippi')],
brick='no',stars='2',hours='Mon–Fri 8:30–5, Sat 10–5, Sun 1–5'),
N('abbay-and-leatherman-building-commerce','Abbay & Leatherman plantation building','Commerce','ms','farm','standing',34.81736,-90.36773,'exact','view','drive','','',
'A white-painted brick building that still carries the name of Abbay & Leatherman, one of the oldest and largest cotton plantations '
'in the Delta. A Mississippi Blues Trail marker beside it says the plantation goes back to 1832, when Richard Abbay bought the land, '
'and that the blues singer Robert Johnson grew up on it in the 1920s, in a tenant shack by the levee, not in this building. When '
'this building went up, and what it was first used for, were not found.',
look='A gable-front building of painted brick with the paint peeling, a small columned porch over the door, the plantation\'s name '
'on a board in the gable and a lower brick wing behind to the right.',
accn='Casino Strip Resort Boulevard (Highway 304) at Commerce, west of the casinos. A building on private plantation ground; look '
'from the road or beside the marker, and do not go round the building.',
links=[HM(174079,'Abbay & Leatherman'),MD(2145892984,'State inventory record: Abbay and Leatherman Plantation')],
brick='no',bcol='painted',stars='2'),
]

PIN_NOTES={
'abbay-and-leatherman-building-commerce':'On the roof of the building by the marker, seen on a USDA aerial of August 2025.',
'old-tunica-county-jail':'The pin is on the red roof behind the courthouse seen on the aerial, a few meters from the state inventory point.',
'tunica-county-penal-farm-building':'On the building seen on the aerial, at the state inventory point; a USDA aerial of August 2025 shows it there.',
'downtown-tunica':'The pin is on the median between Main Street and Edwards Avenue near Harris Street, in the middle of the stores.',
'tunica-county-courthouse':'On the courthouse roof seen on the aerial, at the state inventory point.',
'planters-hotel-tunica':'On the roof of the block on the west side of Main Street south of Fox Island Road, placed by the historical marker and the aerial.',
'hotel-marie-tunica':'On the corner building at Main Street and Fox Island Road, placed by the historical marker and the aerial.',
'tate-log-house':'On the roof seen under the trees at Magnolia and School Streets, by the historical marker.',
'tunica-full-service-station':'On the station roof at Edwards Avenue and River Road, placed by the historical marker and the aerial.',
'hollywood-cafe-commissary-robinsonville':'On the long building at 1585 Old Commerce Road seen on the aerial.',
'dundee-depot-gateway-to-the-blues':'On the hip-roofed part of the visitor center seen on the aerial, at the building OpenStreetMap maps as the museum.',
}
