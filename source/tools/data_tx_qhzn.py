#!/usr/bin/env python3
# Irion County, Texas (Barnhart, Mertzon, Sherwood), and old Texas jails and courthouses elsewhere that waited as leads, batch
# tx_qhzn, December 27, 2026. Sources: the Texas Historical Commission's atlas records and National Register forms, the
# Historical Marker Database, SAH Archipedia, Texas Escapes, Texas Highways, Courthouses.co, Waymarking, the pages of the
# museums and county historical commissions named, and Wikipedia. Every pin was read off Esri or USGS aerial pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def THC(n,t='Texas Historical Commission record'): return L(t,'https://atlas.thc.texas.gov/Details/%d'%n)
def HM(n): return L('Historical Marker Database','https://www.hmdb.org/m.asp?m=%d'%n)
def SAH(n): return L('SAH Archipedia','https://sah-archipedia.org/node/%d'%n)
def TE(s,t='Texas Escapes'): return L(t,'https://texasescapes.com/'+s)
def WM(s): return L('Waymarking page with pictures','https://www.waymarking.com/waymarks/'+s)
def CO(n): return L('Courthouses.co','https://courthouses.co/?p=%d'%n)
HWY=L('Texas Highways on county jail museums','https://texashighways.com/culture/county-jail-museums-offer-a-glimpse-into-texas-punitive-past/')

BATCH={'key':'tx_qhzn','label':'Texas: Irion County and old jails','added':'2026-12-27 02:26'}

PLACES=[
# ---------------------------------------------------------------- Irion County
N('barnhart-cowboy-church','Barnhart Cowboy Church','Barnhart','tx','worship','standing',31.12873,-101.17420,'exact','view','drive','','1914–1917',
'A Union church built by cowboys. In 1914 people of several faiths in the new railroad town met outdoors to organize one church '
'for all of them. The state marker says the sanctuary was put up by cowboys from the ranches round about, under W. H. Parker and '
'his brother-in-law Henry Barker, and finished in 1917. Different denominations shared it for years.',
look='A small church with a dark green roof on a corner lot, with the state marker in front.',
accn='301 5th Street, at the corner of Draper Street. Look from the street. No service times were found.',
links=[THC(5235000258),HM(136337)],
builder='W. H. Parker; Henry Barker',
archw='The state marker: built by cowboys from area ranches under W. H. Parker and his brother-in-law Henry Barker. No architect is named.',
brick='?',stars='3'),

N('barnhart-railroad-water-tank','Barnhart railroad water tank','Barnhart','tx','rail','standing',31.12681,-101.17157,'exact','view','drive','','c.1911',
'A round water tank left from the days of steam engines, in what is left of a great livestock shipping town. Barnhart was laid '
'out when the Kansas City, Mexico and Orient Railroad came through in 1910 or 1911 and was named for the railroad\'s agent, William '
'F. Barnhart. By many accounts it was the largest inland livestock shipping point of its day. From 1924 herds reached it down a '
'fenced corridor 34 miles long from Ozona, kept by a company that charged five cents a head a night for cattle and one cent for sheep. '
'Better roads and cattle trucks ended all that, and the school closed in 1969.',
look='A rust-red tank about 25 feet across between the highway and the tracks. A few old store walls stand in the blocks to the north, '
'some of them ruins when they were photographed in 2004. The state marker for the town is at 248 North Main Street. '
'The tank\'s own date was not found. Its use for steam engines comes from two readers\' letters to Texas Escapes (2007 and 2017). The year shown is the railroad\'s.',
accn='Look from the shoulder of US 67. The rails beside it belong to a railroad and may be in use: stay off them.',
links=[TE('TexasTowns/Barnhart-Texas.htm','Texas Escapes, with letters about the tank'),TE('MikeCoxTexasTales/Barnhart-Texas.htm','Texas Escapes on the livestock trail'),THC(5235000262),HM(126169)],
conf='mixed',
brick='no',bcol='none',stars='2'),

N('mertzon-central-school','Mertzon Central School','Mertzon','tx','school','standing',31.26005,-100.82340,'exact','view','drive','','1909',
'The stone school that Mertzon built in 1909, long before the voters moved the county seat there from Sherwood in 1936. It was still '
'a working part of the town\'s school in 2016, with newer buildings joined on at both sides, and has carried a state medallion since 1962.',
look='A local stone building with a dark roof at the centre of the campus, marked with its name and date.',
accn='Juanita Avenue and Third Street. A working school for children: look from the street, and go no closer on a school day.',
links=[WM('wmV18R_1909_Mertzon_Central_School_Mertzon_TX'),THC(5235003169)],
stone='Mertzon Central School 1909',stonew='Quoted on the Waymarking page for the building.',
brick='no',bcol='none',stars='2'),

N('sherwood-cemetery-irion','Sherwood Cemetery','Sherwood','tx','burial','standing',31.29634,-100.78365,'site','public','walk','cemeteries','c.1856',
'The burying ground of Sherwood, the first seat of Irion County, about a mile north of its old stone courthouse. It is also called '
'the Sherwood Public Graveyard. The state counted 675 graves and named it a Historic Texas Cemetery in 2008.',
look='A fenced ground in open country, with a state marker. '
'The state record gives burials from 1856. The marker says the cemetery began about the 1860s.',
accn='On the county road north of Sherwood. There is a gravel pull-in at its southwest corner. The state record calls it a public graveyard, and it is still in use.',
links=[THC(7235000405),HM(143656)],
conf='mixed',
brick='no',bcol='none',stars='1'),

# ---------------------------------------------------------------- Old jails
N('milam-county-jail-cameron','Milam County Jail (Milam County Museum)','Cameron','tx','jail','standing',30.84928,-96.97571,'exact','open','walk','','1895',
'A red brick castle of a jail across the corner from the Milam County Courthouse. The county signed the contract in March 1895 with '
'the Pauly Jail Building and Manufacturing Company of St. Louis, which sent the materials too, pressed brick from St. Louis among them. The sheriff\'s '
'family had ten rooms on the ground floor and the cells were on the two floors above. A tower was fitted with a trap door for '
'hangings that was never used. It held prisoners until 1975 and is now the county museum.',
look='Three stories of red brick with stone trim and turrets, in the Romanesque Revival style. Across the street is Cameron\'s first '
'lockup, a wooden calaboose of 1892 with two cells, only 10 by 20 feet.',
accn='201 East Main Street. A museum. Its published hours disagree, so call ahead: 254-697-8963.',
links=[L('Milam County Historical Commission','https://www.milamcountyhistoricalcommission.org/markers_cameron_milam_county_jail.php'),THC(5507014048),HWY,
W('Milam County Courthouse and Jail'),L('Tiny Texas Jails on the calaboose','https://www.tinytexasjails.com/?p=592')],
hours='?',builder='Pauly Jail Building and Manufacturing Company',
archw='The Milam County Historical Commission: contract of March 1895 with the Pauly Jail Building and Manufacturing Company of St. Louis.',
brick='yes',bcol='red',apart='milam-county-courthouse-cameron-tx: the jail is a separate building across the corner',stars='3'),

N('llano-county-jail','Llano County Jail (Red Top Jail)','Llano','tx','jail','standing',30.75097,-98.67455,'exact','open','walk','','1895',
'A granite jail with a red metal roof that gave it its name. F. B. and W. S. Hull drew the plans, the Pauly company of St. Louis won '
'the work for $11,500, and it was built in eight months. The sheriff\'s family lived below and prisoners upstairs, with a gallows in the '
'tower. Llano kept using it until 1982. Volunteers repaired it between 2012 and 2014.',
look='Rough gray local granite crossed by thin courses of red granite, under a red metal roof. Inside are the old '
'cells, the gallows and prisoners\' writing on the walls, some of it dated 1918.',
accn='400 Oatman Street, at East Haynie Street. Tours by appointment with the volunteers: 512-662-9225. They ask a $10 donation; children go free.',
links=[L('Red Top Jail','https://redtopjail.org/'),SAH(84239),L('National Register form (PDF)','https://atlas.thc.texas.gov/NR/pdfs/77001459/77001459.pdf'),L('101 Highland Lakes','https://101highlandlakes.com/?p=254763')],
hours='By appointment, any day of the week',
arch='F. B. and W. S. Hull',builder='Pauly Jail Building and Manufacturing Company',
archw='SAH Archipedia and the National Register form: plans by F. B. and W. S. Hull, built by the Pauly company of St. Louis.',
brick='no',bcol='none',stars='4',starsw='a granite tower jail with its gallows and cells still inside'),

N('old-mills-county-jail-goldthwaite','Old Mills County Jail','Goldthwaite','tx','jail','standing',31.44963,-98.56915,'exact','open','walk','','1888',
'The first thing Mills County built. The county was organized in 1887 and put up this stone jail in 1888, before it had settled where '
'its seat would be. J. B. Dumas designed it and Green and Nichols of Lampasas built it. A fire damaged it in 1911 and it was repaired. '
'The county moved its prisoners out in the 1950s, and the Chamber of Commerce has its office here.',
look='A plain two-story block of limestone at the edge of the courthouse square.',
accn='US 183 at the courthouse square, Fisher and Fifth Streets. The chamber\'s office is inside: ask there about seeing more.',
links=[THC(5333003389),TE('Jails/Goldthwaite-Texas-Mills-County-Jail.htm'),WM('WMQ31K_Mills_County_Jailhouse_Goldthwaite_TX'),L('Texas Time Travel on Goldthwaite','https://texastimetravel.com/cities/goldthwaite/')],
hours='?',arch='J. B. Dumas',builder='Green and Nichols',
archw='The state marker: designed by J. B. Dumas and built by Green and Nichols of Lampasas.',
brick='no',bcol='none',apart='mills-county-courthouse-goldthwaite: the jail is a separate building beside the square',stars='2'),

N('leon-county-jails-centerville','Leon County jails','Centerville','tx','jail','standing',31.25846,-95.97787,'exact','view','walk','','1894–1918',
'Two old county jails side by side near the Leon County Courthouse. The older one is a two-story brick box that Robb and Wilson '
'contracted to build for $3,850 and finished early in 1894. The newer one was built by the Southern Structural Steel Company of San Antonio to its '
'own plans, with the sheriff\'s home below and the cells above.',
look='The newer jail is the showpiece: red brick banded with buff brick, with two battlemented towers at its corners like a toy fort. The '
'1894 jail has round-headed openings and S-shaped iron plates where tie rods hold its walls. The pin is on the towered jail; the '
'older one is just north of it. '
'The towered jail is dated 1918 by the National Register form and SAH Archipedia, and 1913 by the county itself and Texas Escapes.',
accn='By the courthouse square. Look from the street. In March 2026 the county asked for bids to restore the masonry and doors of the towered jail, so there may be fences or scaffolding.',
links=[SAH(84587),L('National Register form (PDF)','https://atlas.thc.texas.gov/NR/pdfs/77001458/77001458.pdf'),TE('Jails/Leon-County-Jails-Texas.htm'),
WM('WM16HQH_1894_Leon_County_Jail_Centerville_TX'),L('Leon County bid papers, 2026 (PDF)','https://newtools.cira.state.tx.us/upload/page/10053/IFB%202026-356%201913%20JAIL%20ELECTRICAL%20RELOCATIONS.pdf')],
conf='mixed',
arch='Southern Structural Steel Company',builder='Southern Structural Steel Company; Robb and Wilson',
archw='The National Register form: the towered jail built by the Southern Structural Steel Company of San Antonio to its own plans; the 1894 jail contracted to Robb and Wilson.',
brick='yes',bcol='red',apart='leon-county-courthouse-centerville-tx: the jails are separate buildings near the courthouse',stars='3'),

N('old-kent-county-jail-clairemont','Old Kent County Jail','Clairemont','tx','jail','standing',33.16762,-100.75293,'exact','view','walk','','c.1894',
'A red sandstone jail in a ghost town. Clairemont was the seat of Kent County until the voters chose Jayton in the 1950s, and the burned '
'courthouse stands about 500 feet away. The jail is only 18 by 24 feet, built of stone quarried nearby around a steel cage of four '
'cells. It had no plumbing. The state marker says it held mostly horse and cattle thieves, murderers and moonshiners and that nobody ever broke out. One story has a prisoner slipping away all the same and hiding in the '
'courthouse cupola.',
look='A small red stone block with its steel cage still inside. Vandals and people writing on the walls have been hard on the interior. '
'The state marker says 1894. The writer Mike Cox says 1895.',
accn='At the corner of State Highway 208 and County Road 400. A 2021 visitor\'s page says it stood open with nobody in charge. Who owns it now was not checked, so look from the road unless a sign invites you in.',
links=[THC(5263003756),HM(105240),TE('MikeCoxTexasTales/Clairmont-Jail.htm','Texas Escapes, Mike Cox on the jail'),TE('TexasGhostTowns/Clairemont-Texas/Kent-County-Jail.htm','Texas Escapes, pictures'),WM('WM14GN9_Old_Kent_County_Jail_Clairemont_TX')],
conf='mixed',
brick='no',bcol='none',apart='old-kent-county-courthouse-clairemont-tx: the jail is a separate building about 500 feet from the courthouse',stars='4',starsw='a red stone jail with its steel cage, left in a ghost town'),

N('old-kendall-county-jail-boerne','Old Kendall County Jail (Old Jail Museum)','Boerne','tx','jail','standing',29.79478,-98.73067,'exact','open','walk','','1887',
'Kendall County\'s third jail, a limestone block of 1887 designed and built by the Pauly company of St. Louis. It was used for 99 years. '
'After the last prisoners left in 1986 it held county offices and old records, until volunteers restored it and opened it as a museum in May 2021.',
look='A limestone building beside the old courthouse. The sheriff\'s family lived on the ground floor. Upstairs are four of the first steel-clad cells, with marks '
'the prisoners left. The displays cover the Newton Boys, who robbed the Boerne State Bank, a moonshine still and the wartime plan for a bomb full of bats.',
accn='208 East San Antonio Avenue. Run by volunteers. Sources give different Saturdays: every Saturday 10 to 5, or only the second and fourth, 10 to 4. Phone 830-428-6191 before a long drive.',
links=[L('Texas Highways on the museum','https://texashighways.com/travel/experience-kendall-county-history-old-jail-museum/'),W('Kendall County Courthouse and Jail (Texas)'),L('Boerne Star','https://www.boernestar.com/article/1123,rock-the-jail-set-for-may-7'),L('The Boerne Life','https://theboernelife.com/?p=10035155')],
hours='?',arch='Pauly Jail Building and Manufacturing Company',builder='Pauly Jail Building and Manufacturing Company',
archw='Texas Highways and Wikipedia: designed and built by the Pauly Jail Building and Manufacturing Company.',
brick='no',bcol='none',apart='old-kendall-county-courthouse-boerne: the jail is a separate building beside the courthouse',stars='3'),

N('mason-county-jail','Mason County Jail','Mason','tx','jail','standing',30.74748,-99.23206,'exact','view','walk','','1894',
'The county\'s third jail, built of local brown sandstone in 1894 and still a jail: Texas Highways '
'found it in use in 2023. The sheriff had his rooms downstairs and the cells were above. The town\'s walking tour names Richard '
'Grosse as the designer.',
look='Rough brown stone in a plain version of the Romanesque Revival, with a massive entry arch and a central tower.',
accn='122 Westmoreland Street, near the courthouse square. A working jail: look from the street only.',
links=[THC(5319011287),HM(118199),L('Mason walking tour','https://masontx.org/?p=55800'),HWY],
arch='Richard Grosse',archw='The town\'s walking tour page names Richard Grosse as the designer.',
brick='no',bcol='none',apart='mason-county-courthouse-mason-tx: the jail is a separate building off the square',stars='3'),

N('old-medina-county-jail-hondo','Old Medina County Jail','Hondo','tx','jail','standing',29.35090,-99.14108,'exact','view','walk','','1893',
'A little stone castle of a jail, built in 1893 for $15,000 beside the new courthouse, by the same firm and from the same quarry, soon after Hondo took the county seat from Castroville. '
'The sheriff\'s family lived downstairs and the prisoners upstairs. Additions of 1949 and 1980 were taken off about 2008 and the outside was put back as it was.',
look='Two stories of rough-faced limestone with round arches and battlements along the top.',
accn='1502 Avenue K, next to the courthouse. County offices: look from the street.',
links=[L('Waymarking page with pictures','https://waymarking.com/waymarks/wm12ZDY_Old_Medina_County_Jail_Hondo_TX'),CO(36496)],
arch='Martin, Byrne and Johnston',archw='The Waymarking page: built by the firm that was putting up the courthouse next door, which it spells Martin, Byrnes and Johnson.',
brick='no',bcol='none',apart='medina-county-courthouse-hondo: the jail is a separate building next to the courthouse',stars='3'),

# ---------------------------------------------------------------- Old courthouses and their neighbours
N('medina-county-courthouse-hondo','Medina County Courthouse','Hondo','tx','gov','standing',29.35072,-99.14135,'exact','view','walk','','1892–1893',
'The courthouse Hondo built when it became the seat of Medina County. Martin, Byrne and Johnston designed it and the stone came from '
'a ranch six or seven miles north. It once had a clock tower like the one at Goliad, taken off about 1940. Two wings by Joseph '
'Palle were added in those years with WPA money, in stone from the same ranch.',
look='Rough-faced limestone with a broken pediment, and window heads cut with shallow Eastlake ornament that SAH Archipedia calls unusual in Texas. '
'The wings are dated between 1938 and 1942, depending on the source.',
accn='1300 Avenue M. A working courthouse: see it from the square, or go in during office hours.',
links=[THC(5325003313),CO(36496),L('SAH Archipedia','https://archipediavm.upress.virginia.edu/buildings/TX-01-CJ13'),L('Texas Time Travel','https://texastimetravel.com/directory/medina-county-courthouse/')],
conf='mixed',
arch='Martin, Byrne and Johnston; Joseph Palle',archw='Courthouses.co and SAH Archipedia: Martin, Byrne and Johnston for the building of 1892 and 1893; Joseph Palle for the wings.',
brick='no',bcol='none',stars='3'),

N('old-medina-county-courthouse-castroville','Old Medina County Courthouse (Castroville City Hall)','Castroville','tx','gov','standing',29.35710,-98.87663,'exact','view','walk','','1854–1855',
'The stone courthouse of Medina County from the years when Castroville was its seat. Joseph Burger built it in 1854 and 1855, after '
'the county had made do with borrowed rooms for six years. Blasius Kiefler added to it in 1879. When the county moved to Hondo in 1892 it became a school, and later the city hall.',
look='A long limestone building with walls 18 inches thick. SAH Archipedia says the Civilian Conservation Corps gave '
'it two wings and an outside stair in 1936 and took off the old stucco. '
'SAH Archipedia calls it the second courthouse on the spot. The state marker calls it the first permanent one.',
accn='1209 Fiorella Street. The city hall: look from the street, or go in on city business.',
links=[THC(5325001724),HM(130157),L('SAH Archipedia','https://sah-archipedia.org/buildings/TX-01-CJ12'),CO(36496)],
conf='mixed',
builder='Joseph Burger; Blasius Kiefler',archw='SAH Archipedia: Joseph Burger built it; Blasius Kiefler built the addition of 1879.',
brick='no',bcol='none',stars='3'),

N('moore-county-courthouse-dumas','Moore County Courthouse','Dumas','tx','gov','standing',35.85810,-101.97266,'exact','view','walk','','1929–1931',
'An Art Deco courthouse on the high plains, planned by Berry and Hatch of Amarillo and built by C. S. Lambie and Company for $155,000. '
'Louis Dumas gave the land. The jail was on the roof until 1979. Much of the Deco '
'decoration in the district courtroom was uncovered and restored about 2008.',
look='Buff brick and pale stone, with a porch of three tall arches, a pair of carved figures of Justice and the words "Justice, Equity and '
'Peace Administered Alike to All People" over the door. '
'Sources date it 1930 or 1931. County officers moved in during the first week of August 1931.',
accn='715 South Dumas Avenue. A working courthouse: see it from the square, or go in during office hours.',
links=[SAH(84204),THC(5341003456),CO(35643),TE('TexasPanhandleTowns/Dumas-Texas-Moore-County-Courthouse.htm'),WM('WM132EX_Moore_County_Courthouse_Dumas_TX')],
conf='mixed',
arch='Berry and Hatch',builder='C. S. Lambie and Company',archw='SAH Archipedia and Courthouses.co: Berry and Hatch of Amarillo, architects; C. S. Lambie and Company, contractor.',
brick='no',bcol='buff',stars='2'),

N('wardville-log-courthouse-cleburne','Wardville log courthouse (Chisholm Trail Outdoor Museum)','Cleburne','tx','gov','standing',32.32350,-97.44700,'site','open','walk','','c.1855',
'The one-room log courthouse of Wardville, the first seat of Johnson County, often called the oldest log courthouse in Texas. '
'Wardville lost the seat in 1856 because the state constitution wanted it within five miles of the middle of the county, and the town died. In May 2007 '
'somebody set the cabin on fire. It was repaired and opened again that December.',
look='A log cabin that the museum gives as 14 feet square, among the buildings of a made-up pioneer town by Lake Pat Cleburne. The museum says it '
'stands on the site of Wardville, and the town\'s old cemetery is there too. The pin is on the group of buildings, not on the cabin itself. '
'The museum dates the courthouse from 1854. Other sources say 1855, and the state marker for Wardville describes the first courthouse as 16 feet square, not 14.',
accn='101 Chisholm Trail, off US 67 west of Cleburne. $10, children $6, two and under free. Phone 254-998-0261.',
links=[L('Chisholm Trail Outdoor Museum','https://thechisholmtrailoutdoormuseum.com/about-us'),L('Texas Parks and Wildlife magazine','https://tpwmagazine.com/travel-culture/cleburne-celebrates-the-pieces-of-its-past/'),L('County Progress on the fire','https://countyprogress.com/?p=8058'),THC(5251012674,'State marker for the site of Wardville')],
conf='mixed',
hours='Friday and Saturday 10 a.m. to 5 p.m., Sunday 1 to 5 p.m.',
builder="William O'Neal",archw="The museum's own page says William O'Neal built it.",
brick='no',bcol='none',stars='3'),

N('guinn-justice-center-cleburne','Guinn Justice Center (old Cleburne High School)','Cleburne','tx','school','standing',32.34481,-97.38936,'exact','view','walk','','1917–1918',
'Cleburne\'s big high school of the First World War years, by the Fort Worth firm Sanguinet and Staats, with H. D. McCoy as contractor. Johnson '
'County turned it into courtrooms in 2004.',
look='Four stories of red-brown and brown brick with stone and concrete trim. A statue of General Patrick Cleburne stands outside.',
accn='204 South Buffalo Street. A courts building: look from the street, or go in on court business.',
links=[CO(14288),TE('CentralTexasTownsNorth/CleburneTexas/Johnson-County-Courthouse-Cleburne-Texas.htm'),L('Johnson County historical plaques','https://www.johnsoncountytx.org/departments/museum/historical-plaques')],
arch='Sanguinet and Staats',builder='H. D. McCoy',archw='Courthouses.co, which prints the firm as "Sanguine & Staats"; contractor H. D. McCoy.',
brick='some',bcol='mixed',stars='2'),

N('murphy-building-jefferson','Murphy Building','Jefferson','tx','shop','standing',32.75620,-94.34459,'exact','view','walk','','1850s',
'A riverfront warehouse from the early 1850s. The brothers John C. and James M. Murphy, cotton merchants from '
'Tennessee, came in 1850 and put it up in the riverfront district soon after. It was the county\'s offices and courtroom from 1884 until the present '
'courthouse replaced it in 1912, and the city hall from 1915. County offices moved in again later, the sheriff\'s among them.',
look='A two-story red brick building beside the courthouse. A Diebold safe put in in 1877 is part of its story.',
accn='114 West Austin Street. County offices: look from the street.',
links=[HM(110985),CO(14412)],
brick='yes',bcol='red',apart='marion-county-courthouse-jefferson-tx: an older building beside the courthouse',stars='2'),
]

PIN_NOTES={
'barnhart-cowboy-church':'On the dark green roof of the church at 5th and Draper Streets, read off satellite pictures.',
'barnhart-railroad-water-tank':'On the round rust-red tank between US 67 and the tracks, read off a USGS aerial.',
'mertzon-central-school':'On the dark-roofed old building between the newer white-roofed wings.',
'sherwood-cemetery-irion':'In the middle of the fenced ground; the gravel pull-in is at the southwest corner.',
'milam-county-jail-cameron':'On the roof of the jail at Main and Fannin Streets.',
'llano-county-jail':'On the red roof of the jail.',
'old-mills-county-jail-goldthwaite':'On the roof of the jail beside the courthouse square.',
'leon-county-jails-centerville':'On the towered jail; the jail of 1894 is at 31.25873, -95.97775, just north.',
'old-kent-county-jail-clairemont':'On the small square roof of the jail.',
'old-kendall-county-jail-boerne':'On the roof of the jail beside the old courthouse.',
'mason-county-jail':'On the roof of the jail.',
'old-medina-county-jail-hondo':'On the roof of the old jail next to the courthouse.',
'medina-county-courthouse-hondo':'On the middle of the courthouse roof.',
'old-medina-county-courthouse-castroville':'On the long roof of the city hall.',
'moore-county-courthouse-dumas':'On the middle of the courthouse roof.',
'wardville-log-courthouse-cleburne':'On the group of museum buildings; which roof is the log courthouse could not be told from above.',
'guinn-justice-center-cleburne':'On the roof of the old school.',
'murphy-building-jefferson':'On the roof beside the courthouse.',
}
