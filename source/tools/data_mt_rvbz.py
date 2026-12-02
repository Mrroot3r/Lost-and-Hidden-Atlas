# Montana: Yellowstone County, Billings and the Yellowstone valley, from National Register records, the Montana State Historic Preservation Office and Historic Montana.
from data_b import N
from data_ma import W

BATCH={'key':'mt_rvbz','label':'Montana: Billings and Yellowstone County','added':'2026-12-02 01:37'}

PLACES=[
N('austin-north-house-billings','The Castle (Austin North House)','Billings','mt','landmark','standing',45.78636,-108.51212,'exact','view','drive','','1902–',
  'A medieval-looking brick and sandstone house nicknamed "The Castle", built in 1902–03 for Austin North, an early Billings real estate man. The Register form says it stood on the edge of town with open land running to the rimrocks, and suggests it may have been built to attract builders to the district. Link and Haire were the architects.',
  'A three-storey turret on the south-east corner ends in a brick battlement with sandstone caps. The porch has semicircular arches with a battlement above, stepped-gable dormers face three sides, and the foundation is rusticated stone quarried from the nearby rimrocks. The form (1977) says the upper-floor openings had been altered: French doors and awnings replaced two original windows. Present condition was not checked.',
  'A brick and sandstone house with a battlemented turret, built to look like a castle.',
  'A private house when listed (the owner then was a private individual). Look from the sidewalk at 622 North 29th Street. Street parking.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/77000822'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/c06ac7e3-f1b1-42c1-ab14-86ed35c186fe']],
  conf='', th=None, thn=None, brick='yes', bcol='red', arch='Link & Haire', archw='National Register record (architects: Link & Haire)'),

N('elks-club-chamber-of-commerce-billings','Elks Club (Billings Chamber of Commerce Building)','Billings','mt','civic','standing',45.78478,-108.50602,'exact','view','drive','','1910–',
  'The home of Billings Elks Lodge 394, planned by its Exalted Ruler J. Collins West and dedicated with a three-day celebration in 1910. The Register form gives the building date as 1911 and the builders as Gagnon and Company; it is known by the later Chamber of Commerce name. Its bar and some fixtures were bought at the 1904 St. Louis Exposition and stored in Billings until the building was ready. The form names the architect as G. McAlister.',
  'An Italian Renaissance Revival building, three storeys of brick bearing wall on a sandstone foundation (from the Heffner quarry), with giant-order columns, a roof cornice and a balcony on the front, and a round stone arch over the entry. When listed in 1972 the interior still had leaded stained-glass windows, a walnut-panelled bar inlaid with ebony and mother-of-pearl, murals by E. Soderberg and brass doorknobs embossed with an elk\'s head. The dates (1910 dedication, 1911 construction) differ between the form\'s own pages. Current use and whether the fittings survive were not checked.',
  'A Renaissance Revival lodge hall that kept its St. Louis fair bar.',
  'Look from the street at 303 North 27th Street. Its present use and whether the public may enter were not checked. Street parking.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/72000739'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/51879f50-d73b-4298-9491-c27f575a5ba2']],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red', arch='G. McAlister', builder='Gagnon & Company', archw='National Register nomination form (the OCR of the architect\'s name is poor: it reads "G. McAlister"; the Park Service record lists McAlister, G.)'),

N('masonic-temple-billings','Masonic Temple (Masonic Building)','Billings','mt','civic','standing',45.78361,-108.50694,'exact','view','drive','','1910–',
  'A Renaissance Revival building of 1910 designed by the Montana firm Link and Haire for the Masons of Billings. The Register listing calls it a good example of the second Renaissance Revival style and notes that it reflects the importance of the Masonic order in the early social life of the town. It has been sold several times: in 2003 to a private buyer who ran an advertising agency there, later a university building and a bookstore, and in 2025 to a developer that plans shops, small apartments and offices.',
  'Wikipedia reports the building stayed nearly empty for five years before the 2025 sale. What survives inside and the colour of the brick were not checked.',
  'A 1910 Masonic hall by Montana\'s best-known architects of the time.',
  'Privately owned; look from the sidewalk at 2806 Third Avenue North. Plans for new uses were reported in 2025 and may have changed. Street parking.',
  [W('Masonic Building (Billings, Montana)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/86000847']],
  conf='', th=None, thn=None, brick='?', bcol='', arch='Link & Haire', archw='National Register record and Wikipedia (Link and Haire)'),

N('electric-building-billings','Electric Building (Montana Power Building)','Billings','mt','civic','standing',45.78448,-108.50667,'exact','view','drive','','1914–',
  'A five-storey office building raised for the Montana Power Company, designed by John G. Link. Historic Montana dates it to 1914; the National Register record gives 1916 as the significant year, so the dates differ. The white terra cotta front was lit at night: strings of coloured bulbs hung in 50-foot channels behind panels of translucent milk glass, so the whole face glowed and advertised the company.',
  'A strongly vertical white terra cotta front that looks ahead to Art Deco, with engaged columns, Corinthian capitals and gothic-arched cornice details. Historic Montana says inside are high ceilings, a marbled stairwell and period tile floors. Whether the glass panels and lighting still work was not checked.',
  'A power company\'s five-storey landmark whose front was built to glow at night.',
  'Privately owned, at 113-115 North Broadway. Look from the street; current tenants and any public hours were not checked. Street parking.',
  [['Historic Montana','https://historicmt.org/items/show/2159'],['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/02000105']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', arch='John G. Link', archw='Historic Montana: "preeminent Montana architect John G. Link"'),

N('montana-national-bank-billings','Montana National Bank','Billings','mt','civic','standing',45.78332,-108.50635,'exact','view','drive','','1917–',
  'A three-storey Neoclassical Revival bank at 201 North Broadway, designed for the bank by the Omaha architect George Prinz soon after the Bank of Montana was federally rechartered as Montana National Bank in 1917. The building was meant to look safe and permanent, with Ionic columns, a stepped, dentilled cornice and a balustraded parapet; its opening was marked by a week-long open house. A 1952 remodel and expansion by Orr Pickering and Associates replaced much of the ornate finish with modern materials. The bank became First National Bank in 1955 and moved out in 1976.',
  'The columns, cornice and parapet are in the classical front. What is inside and the brick colour were not checked.',
  'A 1917 bank built to look like it would never fail.',
  'Look from the sidewalk. Present use and hours were not checked. Street parking.',
  [['Historic Montana','https://historicmt.org/items/show/3430'],['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/100007494']],
  conf='', th=None, thn=None, brick='?', bcol='', arch='George Prinz', archw='Historic Montana: "Omaha architect George Prinz"; 1952 remodel by Orr Pickering and Associates'),

N('billings-communal-mausoleum','Billings Communal Mausoleum','Billings','mt','burial','standing',45.76779,-108.56113,'exact','view','drive','','1922–',
  'A community mausoleum of 1922 on the western edge of Mountview Cemetery at 1704 Central Avenue, drawn by Link and Haire. The Register nomination ties it to the national community mausoleum movement. It has 15-inch reinforced concrete walls painted white and a portico with an arched pediment on two Doric columns.',
  'A cruciform plan of 123.6 by 49.5 feet. Inside it is finished in grey Alaskan marble with a terrazzo floor, a chapel with cathedral-glass windows, and long corridors lined with five tiers of crypts with bronze fittings. The original more ornate bronze doors have been replaced by heavy plain ones. Whether visitors can go in was not checked; the draft form is from 2019 and the building is listed since 2021.',
  'A white Classical Revival tomb house with a marble interior, in a city cemetery.',
  'In Mountview Cemetery, which is a city cemetery open to visitors (hours not checked). Whether the mausoleum itself opens to the public was not found; treat it as look-from-outside. Park on cemetery roads or Central Avenue.',
  [['Draft National Register form (2019)','https://public.destinyhosted.com/bilmtdocs/2019/YHPB/20190820_829/6649_NPS-Form-10-900-NRHP-Registration-Form%20-%20DRAFT%20%287-15-2019%29.pdf'],['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/100006704']],
  conf='', th=None, thn=None, brick='no', bcol='none', arch='Link & Haire', archw='Draft National Register form: plans by Link & Haire Architects'),

N('mcmullen-hall-msu-billings','McMullen Hall (Montana State University Billings)','Billings','mt','inst','standing',45.7966,-108.5220,'exact','public','drive','','1935–',
  'The first permanent building of the Eastern Montana Normal School, built in 1935 in the Collegiate Gothic style. McIver and Cohagen drew the plans in 1930; they were put on hold when a bond issue was thrown out and were revised and issued in 1935 as a Public Works Administration project. It first held offices, classrooms, a museum and the library, and stands on the campus just south of the sandstone rimrocks.',
  'A rectangular building of 194 by 64 feet, four storeys with a central tower that rises 44 feet above the roof, of tapestry brick (brown to orange) with cast stone trim. The tower has three stages, carved figures and lotus-shaped ornaments in the second, a maroon cap and a lit glass sphere at the peak. Clocks were added to the tower in 1999. Which interior parts are open to visitors was not checked.',
  'A Collegiate Gothic college hall with a tower, built as a Depression-era public works job.',
  'On the campus of Montana State University Billings, a state university. The grounds are the university\'s; look from the campus paths. Building hours were not checked. Visitor parking was not checked.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/15000574'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/acf0deeb-60e0-46e6-a247-98ea3e3adfa1']],
  conf='', th=None, thn=None, brick='yes', bcol='red', arch='McIver and Cohagen', archw='National Register nomination form: plans by McIver & Cohagen Architects, 1930, revised 1935'),

N('erb-house-laurel','Abraham and Carrie Erb House','Laurel','mt','landmark','standing',45.67,-108.7756,'exact','view','drive','','c. 1900–',
  'A gable-front-and-wing Queen Anne house at 110 Fourth Avenue, with turned porch posts, carved brackets, a baluster frieze and cresting along the roof. Local sources say Edgar Camp built it in old Laurel; the Erbs bought it about 1907, cut it in two and moved it to their farm by the new town, setting it on a cast concrete block foundation. After Abraham died in 1916 Carrie, who helped found the Laurel library, became its director; she lived here until 1966 and the family until 2002.',
  'Railroad-supplied precut ornament, the concrete block foundation and a bunkhouse from the 1916 farm days are noted by Historic Montana. Present condition was not checked.',
  'A moved Queen Anne farmhouse, home of the woman who ran Laurel\'s library.',
  'A private house; look from Fourth Avenue. Street parking.',
  [['Historic Montana','https://historicmt.org/items/show/2172'],['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/05000564']],
  conf='', th=None, thn=None, brick='no', bcol='none', builder='Edgar Camp', archw='Historic Montana: "According to local sources, Edgar Camp built this home"'),

N('huntley-project-office-ballantine','Huntley Project Office','Ballantine','mt','civic','standing',45.95016,-108.14492,'exact','view','drive','','1918–',
  'The 1918 office of the Huntley Project, one of the first irrigation projects of the U.S. Reclamation Service, built after the 1918 Yellowstone flood put parts of the headquarters camp at Huntley under water. It stands on the corner of 2nd Street West and Cane Street, in a block that was part of the project\'s town of Ballantine, platted in 1907.',
  'A plain hipped-roof frame building of 36 by 28 feet clad in drop siding, with a poured concrete vault at the back and original wood window casings; a 1980s addition fills one back corner. Segments of the original concrete sidewalks and gate piers remain from two employee cottages that are gone. Whether the district office is open to visitors was not checked.',
  'The simple frame office of an early federal irrigation project.',
  'Used by the Huntley Project Irrigation District at 2291 2nd Street West; call before going inside. Look from the street.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/100001033'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/d43cbde3-c8be-45e6-bdd1-1f4374df7b33']],
  conf='', th=None, thn=None, brick='no', bcol='none', builder='U.S. Reclamation Service', archw='National Register nomination form'),

N('mossman-overpass-laurel','Mossman Overpass','Laurel','mt','rail','standing',45.68281,-108.71385,'exact','view','drive','','1936–',
  'A steel girder overpass of 1936 carrying a road over railroad tracks near Laurel, the largest railroad overpass the Montana Highway Department built in the 1930s. It is 271 feet long, with a 117-foot main span and two 77-foot spans, and earth ramps up to 38 feet high lead to it.',
  'The Register form says it has concrete abutments and bents and steel I-beam girders. Open Art Deco style concrete guardrails were taken off in 1988 and replaced with steel beam rails. It is a public road over active railroad tracks, so keep to the road and off the track.',
  'A big Depression-era overpass with earth ramps over active rail lines.',
  'A public road; the railroad below is active and private, so stay out of the track area. Do not stop in the traffic lanes.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/12000174'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/02252824-d113-4033-8b02-ab5288bdb84b']],
  conf='', th=None, thn=None, brick='no', bcol='none', builder='Montana Highway Department', archw='National Register nomination form (designed by the Montana Highway Department)'),

N('huntley-bridge-yellowstone',"Huntley Bridge",'Huntley','mt','landmark','standing',45.90396,-108.31864,'exact','public','drive','','1949–',
  'A six-span steel girder bridge of 1949 across the Yellowstone River at Huntley, 1,022 feet long and 34 feet wide, one of the largest steel girder bridges the Montana Highway Department built. Its spans are two of 185 feet and four of 150 feet, with 25-foot concrete approach spans at each end.',
  'The Register form says the bridge keeps all its original parts, including steel baluster guardrails and concrete end posts with recessed panels.',
  'A long plate-girder bridge over the Yellowstone with its original railings.',
  'A state highway bridge (the Montana Highway Department built it), so public road right of way. Look from the river bank or road shoulder where safe; no parking site was checked.',
  [['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/12000175'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/80da434a-5c88-45bf-9583-321a80b890bb']],
  conf='', th=None, thn=None, brick='no', bcol='none', builder='Montana Highway Department; William P. Roscoe Co.', archw='Park Service record (Montana Highway Dept.; Roscoe, William P. Co.)'),
]

PIN_NOTES={
'austin-north-house-billings':'The Register point for the house at 622 North 29th Street.',
'elks-club-chamber-of-commerce-billings':'The Register point for the building.',
'masonic-temple-billings':'The Register point for 2806 Third Avenue North.',
'electric-building-billings':'The Register point for 113-115 North Broadway.',
'montana-national-bank-billings':'The Register point for 201 North Broadway.',
'billings-communal-mausoleum':'The Register point for the mausoleum at Mountview Cemetery.',
'mcmullen-hall-msu-billings':'The Register point for the hall on the campus.',
'erb-house-laurel':'The Register point for the house at 110 Fourth Avenue.',
'huntley-project-office-ballantine':'The Register point for the office.',
'mossman-overpass-laurel':'Moved about 200 m from the point first used onto the road bridge over the railroad tracks seen on the aerial photograph; it matches the Wikipedia coordinate.',
'huntley-bridge-yellowstone':'Moved about 210 m onto the road bridge seen crossing the Yellowstone River on the aerial photograph; the first point fell on a gravel bar.',
}
