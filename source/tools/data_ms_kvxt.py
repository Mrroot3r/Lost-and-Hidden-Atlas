#!/usr/bin/env python3
# Amite County, Mississippi (Liberty, Gloster, Smithdale and the country round them), batch ms_kvxt, December 27, 2026.
# Sources: the Mississippi Department of Archives and History's historic resources inventory (record pages and survey
# photographs) and its National Register forms, the Historical Marker Database and Wikipedia's article on the Amite
# Female Seminary. Every pin was looked at on a USDA aerial of July 2025.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def PROP(n,t='National Register form (PDF)'): return L(t,'https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)

BATCH={'key':'ms_kvxt','label':'Mississippi: Amite County','added':'2026-12-27 11:16'}

HOME=('A private home. See it only from the public road, and do not enter the drive or yard without the owner\'s permission. '
      'How much shows from the road was not checked.')

PLACES=[
# ---- Liberty ----
N('amite-female-seminary-liberty','Amite Female Seminary (the Little Red School House)','Liberty','ms','school','standing',31.15967,-90.80642,'exact','open','walk','','1853',
'The one building left of a girls\' academy that Rev. Milton S. Shirk opened in 1853 under the Mississippi Baptist '
'Association. Union troops burned the rest of the campus in 1863. This brick music building survived, served as a town '
'school and then as the public library from 1968 to 1975, and is now a museum.',
look='A small two-story brick building with a double porch on the front under a pediment, and a stepped parapet across the '
'blank back wall. A latticed gazebo stands beside it. Repairs finished in 1979 replaced the original door, window sashes and '
'porch stair. Interior not checked.',
accn='On the north side of town. The historical marker calls it the Little Red School House. Museum days and hours were not '
'found.',hours='?',
links=[MD(2763),PROP(2763),W('Amite Female Seminary'),L('Historical marker (Historical Marker Database)','https://www.hmdb.org/m.asp?m=92629')],
brick='yes',bcol='red',stars='3'),

N('liberty-presbyterian-church-ms','Liberty Presbyterian Church','Liberty','ms','worship','standing',31.15887,-90.80911,'exact','view','walk','','c. 1850–1858',
'A small Greek Revival church of painted brick, the oldest church building in Liberty. The National Register form dates it '
'to about 1850; the state inventory says 1858, remodeled in 1929.',
look='At North Church and Broad Streets: a hipped roof, walls divided into tall recessed panels, and a pedimented doorway '
'between paired pilasters. When it was listed in the 1980s it kept its plain box pews, its pulpit and a gallery for enslaved '
'worshippers, reached by an enclosed winding stair. Interior not checked since.',
accn='A church. See it from the sidewalk. Service times not checked.',
links=[MD(2764),PROP(2764)],
brick='no',bcol='painted',stars='3'),

N('amite-county-confederate-monument-liberty','Liberty Confederate Monument','Liberty','ms','curio','standing',31.15867,-90.80908,'exact','view','walk','','1866–1871',
'The first Confederate monument put up in Mississippi. Its cornerstone was laid in 1866 and it was dedicated on April 26, '
'1871, on land given by the Liberty Lodge of Masons. A. J. Lewis of Brookhaven designed and built it.',
look='More than 21 feet tall: a brick foundation, a base of Kentucky granite and a tapering shaft of Italian marble topped by '
'an urn, with a wreath reading "Rest In Peace". The four sides of the shaft carry the names of 279 Amite County soldiers who '
'died in or because of the war.',
accn='It stands just south of the Presbyterian church. See it from the street.',
links=[MD(2767),L('Historical marker (Historical Marker Database)','https://www.hmdb.org/m.asp?m=92629')],
brick='no',stars='2',arch='A. J. Lewis',archw='The state inventory record: designed and built by A. J. Lewis of Brookhaven',
stone='Sacred to the Memory of the Soldiers from Amite County Who Lost Their Lives in the Confederate Army. Erected by the Citizens of Amite County in 1871.',
stonew='The state inventory record, which quotes the words on the shaft'),

N('westbrook-cotton-gin-liberty','Westbrook Cotton Gin','Liberty','ms','industry','standing',31.1567,-90.80738,'exact','view','walk','','c. 1909',
'A two-story tin cotton gin that ginned until the 1960s and later held a machine shop. On September 25, 1961, Herbert Lee, a '
'dairy farmer who worked for Black voting rights, was shot and killed here by E. H. Hurst. A coroner\'s jury called it '
'self-defense the same day, and no charges were filed. The National Register form dates the building to about 1909; the '
'state inventory says about 1930.',
look='On Gillsburg Road: a tall gabled block of corrugated metal with low shed wings and awnings. A photograph of 2016 shows '
'cream walls and red roofing, with a historical marker by the road.',
accn='Private. See it from the street.',
links=[MD(103097),PROP(103097)],
brick='no',bcol='none',stars='3'),

N('liberty-brookhaven-creamery','Brookhaven Creamery ruin','Liberty','ms','industry','ruins',31.15818,-90.80696,'site','view','walk','','c. 1920',
'A creamery building of about 1920 on Liberty\'s main street. The state\'s survey photographed it empty in 2009. A 2025 aerial '
'shows a roofless shell beside the old car dealership, which is taken here to be the same building.',
look='Walls with no roof, among trees. In 2009 it had a red-painted front and whitewashed brick inside, with old porcelain '
'electrical fittings still on the walls.',
accn='Private or unknown owner. Look from the sidewalk and do not go inside the walls.',
links=[MD(2117044081)],
brick='no',bcol='painted',stars='2',conf='mixed'),

N('liberty-old-car-dealership','Old car dealership with a checkered brick front','Liberty','ms','shop','standing',31.15816,-90.80634,'exact','view','walk','','c. 1940',
'A red brick automobile dealership building of about 1940 on Liberty\'s main street.',
look='A checkerboard band of light and red brick runs across the front above the wide display windows and the double doors, '
'under a red gable. The photographs that show this date from 2009.',
accn='A private building. See it from the sidewalk.',
links=[MD(2117044082)],
brick='yes',bcol='red',stars='2'),

# ---- Houses north and west of Liberty ----
N('wilford-zachariah-lea-house','Wilford Zachariah Lea House','Liberty','ms','house','standing',31.18029,-90.78004,'exact','view','drive','','c. 1858',
'A two-story Greek Revival planter\'s house with a porch on both floors across the whole front, about two miles north of '
'Liberty.',
look='About 100 feet off Highway 569: six square columns on each porch, with railings crossed in long X shapes. Inside, when '
'it was listed in 1995, it had ornamented plaster cornices, ceiling medallions and glazed pocket doors. Interior not checked '
'since.',
accn=HOME,
links=[MD(2817),PROP(2817)],
brick='?',stars='3'),

N('george-f-webb-house-liberty','George F. Webb House','Liberty','ms','house','standing',31.18459,-90.82544,'exact','view','drive','','1858',
'A one-story Greek Revival plantation house of 1858 with a porch running all the way round it under a steep four-sided roof, a '
'shape that looks back to the West Indies and early Louisiana.',
look='Square columns, floor-length windows and porch rails with diagonal boards in X shapes, a pattern particular to Amite '
'County. When it was listed in 1983 its original paint and elaborate plaster cornices survived. Interior not checked since.',
accn=HOME,
links=[MD(2811),PROP(2811)],
brick='?',stars='3'),

N('decatur-butler-house-liberty','Decatur N. Butler log house','Liberty','ms','house','standing',31.19682,-90.83211,'exact','view','drive','','c. 1840',
'A story-and-a-half log house of about 1840, northwest of Liberty, that the National Register form calls one of the most '
'significant log houses in Mississippi because so little of it had been changed.',
look='West of Highway 567: a front porch, stepped brick chimneys at each end, and clapboards over most of the logs, with bare '
'logs showing under the porch. When it was listed in 1984 it had board doors and a winding boxed stair. Condition now not '
'checked; the 2025 aerial shows a house in trees.',
accn=HOME,
links=[MD(2810),PROP(2810)],
brick='?',stars='3'),

N('mcgehee-house-pecan-road-liberty','McGehee House, Pecan Road','Liberty','ms','house','standing',31.25104,-90.7986,'exact','view','drive','','c. 1850',
'A story-and-a-half Greek Revival plantation house of about 1850, north of Liberty.',
look='A seven-bay front under a deep porch with X-pattern railings, and a large pedimented dormer with its own little porch '
'on both the front and the back of the roof. When it was listed in 1983 the doors kept their painted wood graining. Interior '
'not checked since.',
accn=HOME,
links=[MD(2812),PROP(2812)],
brick='?',stars='3'),

N('winston-wilkinson-house-liberty','Winston Wilkinson House','Liberty','ms','house','standing',31.27306,-90.8505,'exact','view','drive','','c. 1848',
'A two-story brick house built about 1848 for the planter Winston Wilkinson by James Ray Wilson, a local master craftsman, '
'about six miles north of Liberty.',
look='At the corner of Highway 567 and Busy Corner Road: tall stepped parapets on the two end walls with paired chimneys, a '
'half-round attic vent under each, and a two-column front porch. Traces of the kiln that fired the bricks were reported in '
'the yard. A photograph of 2018 shows the red brick house standing, with its lawn mowed.',
accn=HOME,
links=[MD(2813),PROP(2813)],
brick='yes',bcol='red',stars='3',builder='James Ray Wilson',archw='The National Register form'),

# ---- South and west ----
N('thomas-batchelor-house-beech-grove','Thomas Batchelor House (Beech Grove)','Liberty','ms','mansion','standing',31.05131,-90.87096,'exact','view','drive','','1827',
'A raised cottage of 1827 in the Federal style, built as the house of a working plantation. It is a Mississippi Landmark and '
'on the National Register.',
look='A story-and-a-half frame house lifted on tall brick pillars, with steps up to a porch across the whole front on seven '
'slender posts. When it was listed in 1975 the main rooms had rich carved woodwork and oval plaster ceiling medallions. '
'Interior not checked since.',
accn=HOME,
links=[MD(2818),PROP(2818)],
brick='?',stars='3'),

N('berwick-baptist-church-ms','Berwick Baptist Church','Berwick','ms','worship','standing',31.10828,-90.92668,'exact','view','drive','','c. 1901',
'A white Carpenter Gothic country church built about 1901.',
look='A steep front gable, three tall pointed windows with colored glass along the side, and a small pointed window high in '
'the gable, as the survey photographed it in 2008. Interior not checked.',
accn='A church. See it from the road. Service times not checked.',
links=[MD(2827)],
brick='no',stars='2'),

N('berwick-fire-tower-ms','Berwick Fire Tower','Berwick','ms','tower','standing',31.10747,-90.938,'exact','view','drive','','c. 1950',
'A forestry lookout tower of about 1950 beside Highway 48.',
look='A tall metal lattice tower with a cab on top, standing in brush on the north side of the highway. It shows on the 2025 '
'aerial.',
accn='Owner not checked. Look from the roadside and do not climb it.',
links=[MD(38421)],
brick='no',bcol='none',stars='2'),

N('bethany-presbyterian-church-ariel','Bethany Presbyterian Church','Centreville','ms','worship','standing',31.1021,-90.98645,'exact','view','drive','','c. 1855',
'A wooden country church of about 1855 for a congregation founded in 1808, at Ariel, about four miles east of Centreville. It '
'is the third building on the spot.',
look='At Highway 48 and Perry Road: two tall double doors side by side in the gable front and two more in the back, each under '
'an eighteen-pane transom, and very tall triple-hung windows. In 2002 the original pews, plank walls and old oil lamps (wired '
'for electricity) were still there. A cemetery adjoins it.',
accn='A church. See it from the road. Service times not checked.',
links=[MD(2684),PROP(2684)],
brick='no',stars='3'),

# ---- East, toward Pike County ----
N('sherman-line-rosenwald-school','Sherman Line Rosenwald School','Magnolia','ms','school','standing',31.1338,-90.54898,'exact','view','drive','','1928',
'A wooden school of 1928 for Black children in grades one to eight, built to a standard Rosenwald Fund plan on the line '
'between Amite and Pike counties. When it was listed in 2017 it was one of only fifteen Rosenwald school buildings known to '
'survive in Mississippi. It later housed a Head Start program.',
look='Behind Sherman Missionary Baptist Church: a one-story building on brick piers with a recessed front porch and big banks '
'of windows. Inside, the beadboard walls, blackboards, folding partition and stage survived. The windows were replaced about '
'1970.',
accn='On church property. See it from outside and ask at the church before going closer.',
links=[MD(102118),PROP(102118)],
brick='some',bcol='red',stars='3'),

N('felder-richmond-house','Felder-Richmond House','Magnolia','ms','house','standing',31.1461,-90.5926,'exact','view','drive','','c. 1850',
'A two-story Greek Revival house one room deep, built about 1850 with an open "dog-trot" passage at the back. The National '
'Register form rated it among the ten most important houses in the county.',
look='A tall, narrow house with a brick chimney at each end and a one-story front porch. When it was listed in 1984 it kept '
'painted wood graining and a gray marbled mantel. Condition now not checked; on the 2025 aerial only a red roof shows among '
'trees.',
accn=HOME,
links=[MD(2708),PROP(2708)],
brick='?',stars='2'),

N('hampton-lea-house','Hampton Lea House','Magnolia','ms','house','standing',31.10516,-90.60691,'exact','view','drive','','1859',
'A two-story frame plantation house of 1859, built with a "dog-trot" passage that was closed across the front and left open at '
'the back.',
look='A front porch with a latticed water shelf at one end. When it was listed in 1984 the hall kept green mottled wall paint '
'and imitation marble baseboards, with the date 1869 stenciled over the door. Condition now not checked; the 2025 aerial shows '
'a roof among thick trees.',
accn=HOME,
links=[MD(2709),PROP(2709)],
brick='?',stars='2'),

# ---- Northeast ----
N('theodore-l-mcgehee-house','Theodore L. McGehee House','Summit','ms','house','standing',31.3106,-90.57273,'exact','view','drive','','1867',
'A one-story Greek Revival plantation house built in 1867, just after the Civil War, on Tangipahoa Road near Smithdale.',
look='A wide front porch with a railing and shuttered floor-length openings, with small outbuildings behind. Interior not '
'checked.',
accn=HOME,
links=[MD(2928),PROP(2928)],
brick='?',stars='2',builder='Theodore L. McGehee',archw='The National Register form, which names him as architect and builder'),

N('smithdale-fire-tower-ms','Smithdale Fire Tower','Smithdale','ms','tower','standing',31.31271,-90.69355,'exact','view','drive','','',
'A forestry lookout tower off Fenn Road near Smithdale. No source read gives its date.',
look='A tall metal lattice tower rising above the pine woods. It shows on the 2025 aerial.',
accn='Owner not checked. Look from the road and do not climb it.',
links=[MD(38420)],
brick='no',bcol='none',stars='2'),
]

PIN_NOTES={
 'amite-female-seminary-liberty':'State inventory position, on the building on the aerial.',
 'liberty-presbyterian-church-ms':'Placed on the church roof seen on the aerial, a few yards north of the state inventory position.',
 'amite-county-confederate-monument-liberty':'State inventory position, on the monument as the aerial shows it.',
 'westbrook-cotton-gin-liberty':'Placed on the metal building on the aerial at 395 Gillsburg Road.',
 'liberty-brookhaven-creamery':'On a roofless shell seen on the aerial, a few yards from the state inventory position. That it is the creamery is a judgement from the survey photographs and the buildings beside it.',
 'liberty-old-car-dealership':'On the long gabled building on the aerial, identified from the survey photographs.',
 'wilford-zachariah-lea-house':'Placed on the main house seen on the aerial.',
 'george-f-webb-house-liberty':'State inventory position, on the house on the aerial.',
 'decatur-butler-house-liberty':'State inventory position, on a house on the aerial.',
 'mcgehee-house-pecan-road-liberty':'State inventory position, on the house on the aerial.',
 'winston-wilkinson-house-liberty':'State inventory position, on the house on the aerial.',
 'thomas-batchelor-house-beech-grove':'State inventory position, on the house on the aerial.',
 'berwick-baptist-church-ms':'State inventory position, on the church on the aerial.',
 'berwick-fire-tower-ms':'State inventory position, on the tower as the aerial shows it.',
 'bethany-presbyterian-church-ariel':'State inventory position, moved a few yards onto the church roof on the aerial.',
 'sherman-line-rosenwald-school':'State inventory position, on the school on the aerial.',
 'felder-richmond-house':'Placed on the roof seen among the trees on the aerial.',
 'hampton-lea-house':'Placed on the roof seen among the trees on the aerial.',
 'theodore-l-mcgehee-house':'State inventory position, on the house on the aerial.',
 'smithdale-fire-tower-ms':'State inventory position, on the tower as the aerial shows it.',
}
