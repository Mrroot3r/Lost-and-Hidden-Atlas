# December 8, 2026: Tuberculosis sanatoriums of Michigan, Wisconsin and Minnesota, a batch of the themed pass on TB sanatoria.
# Sources opened in this session: Wikipedia's articles on Maybury State Park, Herman Kiefer Hospital, Lake View Sanatorium,
# Muirdale Tuberculosis Sanatorium, Ethan Allen School for Boys (Statesan), Nopeming Sanatorium, Glen Lake Sanatorium and
# Glen Lake Children's Camp; the National Register records and forms for Lake View (93000258), Muirdale (100002857),
# Statesan (88000454), Tomahawk Lake Camp (91001987) and Glen Lake Children's Camp (99000932); the Wisconsin Historical
# Society's record for Tomahawk Lake Camp; the Wisconsin Department of Corrections' McNaughton Correctional Center page;
# the Michigan DNR's Maybury page; the Friends of Maybury State Park's history pages; the HMdb record of the Maybury
# Sanatorium marker; the Detroit Development Tracker on Herman Kiefer; the Eden Prairie Historical Society on the camp.
from data_b import N
from data_ma import W
BATCH={'key':'sanat_grlk_ggew','label':'Tuberculosis sanatoriums, Michigan, Wisconsin and Minnesota','added':'2026-12-08 05:15'}
def L(t,u): return [t,u]
PLACES=[
# ---- Michigan ----
N('maybury-sanatorium-site-northville-mi','Maybury Sanatorium site (Maybury State Park)','Northville Township','mi','inst','traces',42.43259,-83.51297,'area','public','walk','','1921–1969',
  "The City of Detroit built a tuberculosis sanatorium on about 850 acres of farmland in the northwest corner of Wayne County, named for William H. Maybury, the real estate man who oversaw its building and who died of tuberculosis there in 1931. The Friends of Maybury State Park say the land held the sanatorium by 1919; the historical marker gives 1921 to 1969. At its height it had more than 40 buildings, housed nearly 850 patients and ran its own power plant, water and farm. The last patients left in August 1969, most of the buildings were pulled down, and the land became Maybury State Park in the 1970s.",
  "Most of the paved trails follow the sanatorium's old roads and paths. Twelve signs of the Maybury History Trail stand near where buildings were, and a state historical marker stands at the horseman's entrance on Beck Road. Wikipedia says three stone and brick doctors' houses still stand; the state's park page says the former sanatorium building is still on the property. Which buildings are left, and where, was not checked.",
  'A tuberculosis city in the woods, now a state park.',
  "Maybury State Park, run by the Michigan Department of Natural Resources; main entrance and parking at 49601 Eight Mile Road, with another entrance on Beck Road. The state's page says a Recreation Passport is required for vehicles in state parks; park hours were not given on the page read. The marker stands at the horseman's entrance on Beck Road about 0.3 miles south of Eight Mile Road.",
  [W('Maybury State Park'),L('Michigan DNR: Maybury State Park','https://www.michigan.gov/recsearch/parks/maybury'),L('Friends of Maybury: Maybury History Trail','https://friendsofmaybury.org/?p=2299'),L('HMdb: Maybury Sanatorium marker','https://www.hmdb.org/m.asp?m=177720')],
  brick='?',conf='mixed',hours='?'),
N('herman-kiefer-hospital-detroit-mi','Herman Kiefer Hospital','Detroit','mi','inst','standing',42.37781,-83.09083,'site','view','walk','','1911–2013',
  "The city's public health hospital for infectious diseases, tuberculosis among them, grew from a smallpox hospital opened on the site in 1886, then tent hospitals, then pavilions by George Mason that opened in 1911. Detroit voters approved a $3 million bond in the mid-1920s for a new building by Albert Kahn in a Neo-Romanesque Revival style: 424,000 square feet with 500 beds in single and double rooms instead of wards, opened in December 1928. For its first 35 years most patients had infectious diseases; later it was a polio centre, then a public health clinic. The city closed it in 2013 and sold the complex to a developer in 2018 for a mixed-use project, which the Detroit Development Tracker listed as stalled.",
  'The big Albert Kahn hospital of 1928, brick and concrete, and other buildings of the complex. Closed; interior not checked.',
  "Albert Kahn's hospital for the city's infectious diseases.",
  'Private property of the redevelopment; the buildings are closed. Look from the public streets.',
  [W('Herman Kiefer Hospital'),L('Detroit Development Tracker: Herman Kiefer','https://development-tracker.outliermedia.org/projects/herman-kiefer-hospital-development')],
  brick='?',arch='Albert Kahn',archw='Wikipedia: the 1928 building was designed by Albert Kahn (the 1911 pavilions by George Mason)'),
# ---- Wisconsin ----
N('lake-view-sanatorium-madison-wi','Lake View Sanatorium','Madison','wi','inst','standing',43.13775,-89.37450,'exact','view','walk','','1929–1960s',
  "Dane County's tuberculosis sanatorium, on a hill above Lake Mendota, was the last county sanatorium built in Wisconsin and was thought the most advanced. The county had sent its patients to the private Morningside sanatorium and to other counties, and built its own when it worked out that a patient would cost $18 a week instead of $25 to $30. The main building, 1929 to 1930, was designed by Law, Law and Potter of Madison with E. A. Stubenrauch, a Milwaukee architect who knew sanatoriums: 125 beds, an operating room, and in front of each room a \"germ trap\" vestibule where staff took off their gowns. It closed in the 1960s and the building went to the Dane County Department of Human Services.",
  "A long red brick building with concrete trim and Art Deco touches, its south front stepped back in tiers of porches facing the lake (the lower two enclosed, the upper ones once open). The Register listing also takes in the Dormitory for Help of 1934, built with Works Progress Administration money, the 1929 power house with its tall red tile smokestack, and the 1938 water tower. Interior not checked.",
  'Germ traps and tiers of sleeping porches facing the lake.',
  'County offices at 1204 Northport Drive. Look from outside; whether and when the public may go in was not checked. The wooded hill north of the building, with the water tower, is mapped as public land, Lake View Hill County Park.',
  [W('Lake View Sanatorium'),L('National Register record: Lake View Sanatorium','https://npgallery.nps.gov/AssetDetail/NRIS/93000258'),L('National Register form: Lake View Sanatorium','https://npgallery.nps.gov/GetAsset/fd5fc01e-d7c8-4cfa-a540-080ea8fb7c2b')],
  brick='yes',bcol='red',arch='Law, Law & Potter; E. A. Stubenrauch',archw='National Register record and form: Law, Law, & Potter with E. A. Stubenrauch'),
N('muirdale-tuberculosis-sanatorium-wauwatosa-wi','Muirdale Tuberculosis Sanatorium','Wauwatosa','wi','inst','standing',43.04361,-88.04444,'site','view','walk','','1914–1978',
  "Milwaukee County's tuberculosis hospital, named for the naturalist John Muir, was built in 1914 and 1915 on the county's land west of Wauwatosa, to plans by Messmer and Brothers drawn with the help of the Wisconsin Anti-Tuberculosis Association. Instead of the usual low cottages it put the hospital and administration in one three-storey central building, which Wikipedia calls the first of its kind in the country and the Wisconsin Historical Society's 2018 announcement the first such sanatorium building in the state over two storeys. The first patients came on November 15, 1915; capacity later passed 600, with a children's cottage. Treatment of tuberculosis ended about 1970, the cottages were pulled down, and after a time as Rehab West it closed in 1978; slated for demolition in 1992, it was saved and is now the Technology Innovation Center of the Milwaukee County Research Park.",
  'The red brick main building with stone trim and banding, a stone portico and Doric capitals at one entrance, and its wings. Interior not checked.',
  'The sanatorium that went up instead of out.',
  'Offices of the research park at 10437 and 10457 Innovation Drive. Look from outside; whether visitors may go in was not checked.',
  [W('Muirdale Tuberculosis Sanatorium'),L('National Register record: Muirdale Tuberculosis Sanatorium','https://npgallery.nps.gov/AssetDetail/NRIS/100002857'),L('WisPolitics: Muirdale listed in the National Register (2018)','https://www.wispolitics.com/2018/wisconsin-historical-society-the-muirdale-tuberculosis-sanatorium-listed-in-national-register-of-historic-places/')],
  brick='yes',bcol='red',arch='Robert A. Messmer and Brothers',archw='National Register record: Messmer, Robert A. and Brothers; Wikipedia: Messmer & Bros. Architects'),
N('statesan-wisconsin-state-sanatorium-wales-wi','Statesan (Wisconsin State Tuberculosis Sanatorium)','Wales','wi','inst','standing',43.02444,-88.38972,'site','view','drive','','1907–2011',
  "Wisconsin's first and largest state tuberculosis sanatorium, approved in 1905 and built on the sunny south side of Government Hill, took its first 40 patients by 1907. The first buildings were Craftsman style: a dining hall, an administration building and long cottages with full-length porches facing south, most of them of hollow clay tile covered in stucco; a chapel was added in 1913. In 1929 the state built a three-storey limestone hospital for the new surgical treatments, and the cottages were probably torn down. The sanatorium closed and in 1959 the grounds became the Ethan Allen School for Boys, a state reform school, which closed in 2011.",
  "The Register's Statesan Historic District holds eight buildings of the sanatorium: the 1929 hospital of random-laid limestone with a terra cotta balustrade and urns over its centre, ringed by the stucco Craftsman dining hall of 1907 and other support buildings. Interior not checked.",
  'A stone hospital ringed by stucco cottages on a hilltop.',
  'State land; the school closed in 2011 and plans to reuse it came to nothing (Asylum Projects). Off Boys School Road; look from the public road only.',
  [W('Ethan Allen School for Boys'),L('Asylum Projects: Wisconsin State Tuberculosis Sanatorium','https://asylumprojects.org/index.php/Wisconsin_State_Tuberculosis_Sanatorium'),L('National Register record: Statesan Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/88000454'),L('National Register form: Statesan Historic District','https://npgallery.nps.gov/GetAsset/ad147713-801a-4105-9123-8046e046869c')],
  brick='?',conf='mixed'),
N('tomahawk-lake-camp-lake-tomahawk-wi','Tomahawk Lake Camp (state tuberculosis camp)','Lake Tomahawk','wi','inst','standing',45.79995,-89.63165,'site','view','drive','','1915–1957',
  "A state camp in the northern woods where men who had finished treatment at the state sanatorium at Wales rebuilt their strength; Wikipedia gives its opening as 1915, the Register form dates its buildings 1914 to 1938, and the state prison system's page says some structures date from 1910. It closed in 1957 and the state moved its McNaughton forestry camp for prisoners onto the grounds, now the McNaughton Correctional Center.",
  "Eleven buildings of the camp stand round a grassy quadrangle beside Little Tomahawk Lake, Tudor Revival and Craftsman in style, with stucco, half-timbering and dark red brick; a large fieldstone gate of about 1927 marks the entrance. Interior not open to visitors.",
  'A tuberculosis camp that became a prison camp.',
  'An active state prison, the McNaughton Correctional Center, at 8500 Rainbow Road off County Road D. Look from the public road only; visiting is for inmates\' visitors under the prison\'s rules.',
  [L('National Register record: Tomahawk Lake Camp Historic District','https://npgallery.nps.gov/AssetDetail/NRIS/91001987'),L('Wisconsin Historical Society: Tomahawk Lake Camp Historic District','https://wisconsinhistory.org/Records/NationalRegister/NR1209'),L('Wisconsin DOC: McNaughton Correctional Center','https://doc.wi.gov/Pages/OffenderInformation/AdultInstitutions/McNaughtonCorrectionalCenter.aspx')],
  brick='some',bcol='red',conf='mixed'),
# ---- Minnesota ----
N('nopeming-sanatorium-midway-township-mn','Nopeming Sanatorium','Midway Township (near Duluth)','mn','inst','standing',46.70544,-92.27110,'site','view','drive','','1912–2002',
  "St. Louis County's tuberculosis sanatorium was the first of 13 county sanatoria opened under Minnesota's 1909 law, on May 22, 1912. A missionary suggested the name, from the Ojibwe for \"out in the woods\", so that paying patients would not feel like county charges. It began as two cottages, one for adults and one for children, and grew to about 300 beds with staff quarters and later a crematorium. It turned to nursing care from 1957, became the Nopeming Nursing Home in 1971 and closed on November 27, 2002; after a sale, a fraud case and gifts to nonprofits, tours ran from 2016 until the county stopped them in 2019 over fire code violations.",
  'The large main building stands empty and decaying. Interior not checked.',
  'Ojibwe for "out in the woods".',
  'Private property, closed to the public since 2019 (Wikipedia). Off Midway Road; look from the public road only.',
  [W('Nopeming Sanatorium')],
  brick='?'),
N('glen-lake-childrens-camp-eden-prairie-mn','Glen Lake Children\'s Camp','Eden Prairie','mn','inst','standing',44.88824,-93.46257,'site','view','drive','','1925–',
  "Hennepin County's Glen Lake Sanatorium opened in 1916; in 1925 George H. and Leonora Christian's Citizens' Aid Society built this summer camp beside it on Birch Island Lake for children with or exposed to tuberculosis, opened on June 12, 1925, to plans by Sund and Dunham. The camp closed in 1950 as antibiotics took over. When the sanatorium itself was razed in 1993 the camp was spared; Wikipedia calls it Minnesota's only known surviving camp for children with tuberculosis. The county gave it to the City of Eden Prairie in 1983 and it is leased to True Friends, which runs camps there for children and adults with disabilities.",
  "On a hilltop over the lake: the long one-storey Dining Hall and the Dormitory of 1925, wood buildings with brick fireplaces and chimneys, a garage of the period, the old camp road and a stone entrance monument. A plaque on the Dormitory records playground equipment given by the Minneapolis Elks lodge in 1926. Interior not checked.",
  'The one piece left of Glen Lake Sanatorium.',
  'A working camp at 6350 Indian Chief Road, owned by the city and run by True Friends (Eden Prairie Historical Society). Not open to drop-in visitors; look from the road. The sanatorium\'s own site to the north is now the Glen Lake Golf and Practice Center.',
  [W("Glen Lake Children's Camp"),W('Glen Lake Sanatorium'),L("National Register record: Glen Lake Children's Camp",'https://npgallery.nps.gov/AssetDetail/NRIS/99000932'),L("Eden Prairie Historical Society: Glen Lake Children's Camp",'https://edenprairiehistory.org/glen-lake-childrens-camp')],
  brick='?',arch='Sund & Dunham',archw="National Register record and form: Sund and Dunham, architects of the Dining Hall and Dormitory"),
]
PIN_NOTES={
  'maybury-sanatorium-site-northville-mi':'The HMdb position of the Maybury Sanatorium marker at the Beck Road horseman\'s entrance; the surviving buildings were not located, so the pin marks the area; the aerial shows a clearing and trail in the park woods.',
  'herman-kiefer-hospital-detroit-mi':'Wikipedia\'s coordinate for the hospital; the aerial shows it on the large many-winged building.',
  'lake-view-sanatorium-madison-wi':'Wikipedia\'s coordinate fell in the woods north of the building; moved 67 m onto the main building seen on the aerial.',
  'muirdale-tuberculosis-sanatorium-wauwatosa-wi':'Wikipedia\'s coordinate for the listing; on the main building on the aerial.',
  'statesan-wisconsin-state-sanatorium-wales-wi':'Wikipedia\'s coordinate for the Ethan Allen School, on a drive among the campus buildings; which building is the 1929 hospital could not be told from the aerial.',
  'tomahawk-lake-camp-lake-tomahawk-wi':'Geocoded address of the McNaughton Correctional Center, 8500 Rainbow Road; on a building of the camp by the lake on the aerial.',
  'nopeming-sanatorium-midway-township-mn':'OpenStreetMap building mapped as Nopeming Sanatorium; on the long main building on the aerial.',
  'glen-lake-childrens-camp-eden-prairie-mn':'Geocoded address, 6350 Indian Chief Road; on a camp building on the hill by the railway on the aerial.',
}
