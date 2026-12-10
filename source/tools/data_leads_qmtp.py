# December 10, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Four places added: the Blennerhassett Museum of Regional History (the Starr Grocery building), Parkersburg, West Virginia;
# the Soldiers' Monument on Lynn Common, Massachusetts; the Stevenson Dam, bridge and powerhouse, Monroe and Oxford,
# Connecticut; the West Point Historic District, Virginia.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_qmtp','label':'Leads settled: a Parkersburg museum, Lynn\'s Civil War monument, the Stevenson Dam and old West Point','added':'2026-12-10 22:54'}

PLACES=[
N('blennerhassett-museum-parkersburg','Blennerhassett Museum of Regional History (Starr Grocery building)','Parkersburg','wv','civic','standing',39.26491,-81.56508,'exact','open','walk','','1902',
  "Built in 1902 as the Starr Grocery Company's building, with a matching six-bay section added in the 1920s, the 2023 nomination of the Downtown Parkersburg Historic District says. Starr's closed in the 1940s and the building went to the Guthrie-Morris-Campbell Company of Charleston; the Blennerhassett Historical Park Commission bought it in 1983 and opened it as a history centre in 1988. It is now the museum of Blennerhassett Island Historical State Park, where tickets for the sternwheeler to the island are sold.",
  look="An Italianate commercial building on a corner, with an angled front corner trimmed with stone quoins, corbelled brickwork at the cornice and a line of quoins marking where the first building ended before the 1920s addition (2023 nomination). The storefront has been remodelled and the upper windows replaced. The museum of regional history is inside; what is shown was not checked.",
  hook='A 1902 grocery warehouse that now sells the tickets to Blennerhassett Island.',
  accn="West Virginia State Parks, 137 Juliana Street at Second Street. Museum admission $4, children $2 (2025 schedule); package tickets with the sternwheeler, mansion and wagon ride are sold here. The state park's page says there is parking for the island beside the museum, under the Route 50 ramps. Hours from the park's 2025 schedule; the park says to call ahead, 304-420-4800.",
  links=[L('Downtown Parkersburg Historic District nomination (2023)','https://wvculture.org/wp-content/uploads/2023/11/WV_WoodCo_DowntownParkersburgHistoricDistrict_Form.pdf'),L('West Virginia State Parks: Blennerhassett Island, 2025 schedule and rates','https://wvstateparks.com/wp-content/uploads/2025/03/Island-Schedule-2025.pdf'),L('West Virginia State Parks: Blennerhassett Island, additional information','https://wvstateparks.com/parks/blennerhassett-island-historical-state-park/additional-information/')],
  brick='?',hours='Tue to Sun 11 a.m. to 5 p.m. Nov to Apr; 9 to 5 May to Sept 1; 10 to 5 Sept and Oct; Mondays by appointment; closed Thanksgiving and Dec 22 to Jan 1'),

N('soldiers-monument-lynn-common','Soldiers\' Monument, Lynn Common','Lynn','nshore','curio','standing',42.46414,-70.95250,'site','public','walk','','1873',
  "Lynn's Civil War monument, dedicated on September 17, 1873, the anniversary of Antietam, for the 283 men of the city who died in the war. The sculptor and designer John A. Jackson chose three classical female figures in place of the usual standing soldier, and the statues were cast at the Royal Foundry in Munich; the Massachusetts Civil War Monuments Project notes that some in Lynn would have preferred figures more of the time. It stands on Lynn Common, a long, narrow common that dates from 1637 and was given its present shape in the 1820s (SAH Archipedia).",
  look="The central figure stands for the city of Lynn, holding a laurel wreath and a shield with the city seal; Justice faces north and War faces south. The one inscription reads 'To the Memory of Her Sons Slain in Defense of the Nation.' Around it on the Common: a cast-iron fence of about 1870, the fountain of 1893 and the bandstand (SAH Archipedia).",
  hook='A Civil War monument with no soldier on it: three Greek-style women cast in Munich.',
  accn="City land: Lynn Common, at North Common and Franklin Streets. Open ground, any time; street parking round the Common.",
  links=[L('Massachusetts Civil War Monuments Project: Lynn','https://macivilwarmonuments.com/2018/11/10/lynn/'),L('SAH Archipedia: Lynn Common Historic District','https://sah-archipedia.org/buildings/MA-01-LY1')],
  brick='no',bcol='none',arch='John A. Jackson',archw='Massachusetts Civil War Monuments Project: John A. Jackson, sculptor and designer; statues cast by the Royal Foundry in Munich.'),

N('stevenson-dam-powerhouse','Stevenson Dam, Bridge and Powerhouse','Monroe','ctsw','industry','standing',41.38272,-73.17151,'exact','view','drive','','1917–1919',
  "The Rocky River Power Company, forerunner of Connecticut Light and Power, began this dam across the Housatonic in 1917 and finished it in 1919, the first high dam on the river; its pond became Lake Zoar. About 800 men worked on it day and night from a work camp, Camp Crisfield, with its own church and hospital. The road bridge on top is part of the dam itself and carries Route 34 between Oxford and Monroe, which Wikipedia calls unique among dams of the time in the eastern United States. The powerhouse stands on the Monroe side because of the bedrock; it began making power in 1919 with three units, a fourth was added in 1936, and FirstLight Power runs it today.",
  look="The concrete dam with the road across its crest, and below it on the Monroe side the powerhouse, 160 by 80 feet and 131 feet high, with massive pilasters on its walls (Wikipedia). Listed on the National Register in 2000 with the dam, bridge and powerhouse as its three parts; recorded by the Historic American Engineering Record (CT-183). The powerhouse is a working plant and is not open.",
  hook='A highway that runs across the top of a 1919 dam.',
  accn="Owned and run by FirstLight Power. Route 34 crosses the dam on the bridge, so the dam is seen from the road; it is a busy two-lane highway, and walking room on the bridge was not checked. The paved lot beside the powerhouse and substation, at the Monroe end of the bridge, belongs to the plant grounds as far as the aerial shows, and no source read says visitors may park there; where to park nearby was not checked. The powerhouse and the plant grounds are not open.",
  links=[W('Stevenson Dam Hydroelectric Plant'),L('National Register record 00001073','https://npgallery.nps.gov/AssetDetail/NRIS/00001073')],
  brick='?',arch='Birkinbine Engineering Office; Charles T. Main; J. A. P. Crisfield Co.',builder='C. W. Blakeslee Co.',archw='Wikipedia, from the Register nomination: designed by Birkinbine Engineering Office, Charles T. Main Associates of Boston and J.A.P. Crisfield Co., built by C. W. Blakeslee Co., a local contractor.'),

N('west-point-historic-district-va','West Point Historic District','West Point','va','town','standing',37.53169,-76.79635,'area','public','walk','','1850s–1930s',
  "West Point grew on the point where the Pamunkey and Mattaponi rivers join to form the York, chosen as the end of the Richmond and York River Railroad, finished in 1861. Union forces wrecked the railroad and the young town in the Civil War; the line was rebuilt by 1869 and West Point became a busy port and resort in the late 1800s, Virginia's Department of Historic Resources says. Laid out in a grid of half-acre lots, the district holds 75 contributing buildings, mostly late 19th- and early 20th-century houses, with a small commercial street along Main Street; little has been built since the mid-1900s.",
  look="Named in the Register listing: the William Mitchell and Anderson-Mayo houses (both about 1850), the Ware House (about 1870), St. John's Episcopal Church (1882), Mt. Nebo Baptist Church (1887), West Point United Methodist Church (1889), the O'Connor Hotel and annex (about 1895), the Treat-Medlin House (1898), the Citizens and Exchange Bank and the Gouldman House (1923), First Baptist Church (1926), the post office (1931) and the Beverly Allen School of the 1930s, named for the town's first African American teacher. Mt. Nebo, the second church on its site, is brick Gothic Revival with a square entrance tower and pointed stained-glass windows (DHR).",
  hook='A railroad-end river town that stopped growing in the mid-1900s, and so kept its Victorian streets.',
  accn="Town streets: walk Main Street and the lettered and numbered streets round it. Most buildings are private houses, seen from the street; the department asks visitors to respect the owners' privacy. Street parking on Main Street.",
  links=[W('West Point Historic District (West Point, Virginia)'),L('Virginia Department of Historic Resources: West Point Historic District','https://www.dhr.virginia.gov/historic-registers/325-0002/')],
  brick='?'),
]

PIN_NOTES={
 'blennerhassett-museum-parkersburg':'ArcGIS address point for 137 Juliana Street; on the aerial it falls at the corner of the dark-roofed building beside the Route 50 ramps.',
 'soldiers-monument-lynn-common':'The coordinates the Massachusetts Civil War Monuments Project gives for the monument, at North Common and Franklin Streets; on the aerial they fall on the green at the east end of Lynn Common, but the monument itself could not be picked out, so the pin marks the site.',
 'stevenson-dam-powerhouse':'OpenStreetMap\'s Stevenson Powerhouse building, below the dam on the Monroe side; the aerial shows the powerhouse at the pin, with the curved dam and the Route 34 bridge running north from it.',
 'west-point-historic-district-va':'Address point for 700 Main Street, the commercial block in the middle of the district; the pin marks the area, not one building.',
}
