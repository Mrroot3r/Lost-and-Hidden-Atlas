# December 8, 2026: tuberculosis sanatoriums of Iowa, Missouri, Kansas and the Dakotas, a second batch of the themed
# sanatorium pass for the plains (the first, sanat_plns_pohu, wrote up Nebraska only).
# Sources opened in this session: Asylum Projects on the Missouri State Sanatorium, the Kansas State Tuberculosis
# Sanatorium and Custer State Hospital; Urban Review STL (2008) and KBIA (2014) on the Missouri Rehabilitation Center;
# the Lawrence County Record (2025); the Kansas Department of Corrections' history of Norton Correctional Facility;
# the Encyclopedia Dubuque on Sunnycrest Sanitorium and Sunnycrest Manor; Julien's Journal (2022) on Sunnycrest;
# the Custer County Chronicle (2021, 2025) and the Hill City Prevailer News (2022) on the Custer campus; Wikipedia's
# Sanator, South Dakota.
from data_b import N
from data_ma import W
BATCH={'key':'sanat_plns2_rwqk','label':'Tuberculosis sanatoriums, Iowa, Missouri, Kansas and South Dakota','added':'2026-12-08 06:00'}
def L(t,u): return [t,u]
AP='Asylum Projects: '
PLACES=[
# ---- Missouri ----
N('missouri-state-sanatorium-mount-vernon-mo','Missouri State Sanatorium (Missouri Rehabilitation Center)','Mount Vernon','mo','inst','standing',37.11139,-93.82113,'area','view','drive','','1907–2014',
  "Missouri's state tuberculosis sanatorium was built on Chigger Hill above Mount Vernon, a site chosen because the law asked for ground at least 1,000 feet above sea level; the town gave about 60 acres. The plan was twelve buildings, eight of them for patients, laid out in the form of a Maltese cross, and the first, Gupton Villa, took its first patient on August 17, 1907. It became the Missouri State Chest Hospital in 1971 and later the Missouri Rehabilitation Center, turning to physical rehabilitation in the 1980s; the state gave it to University of Missouri Health Care in 1996. MU Health Care closed it at the end of October 2014, and the buildings have stood empty since.",
  "Asylum Projects says all but one of the original patient buildings were pulled down, without naming the survivor. A 2008 walk round the grounds by a former patient (Urban Review STL) lists the main administration building with wings added in the 1950s, the power house of 1937, the old firehouse, water towers, the laundry and the Baker building, where Black patients lived, beside the six-storey Hearnes tower of 1970 that became the main entrance. Which of these still stand now was not checked; the buildings are closed.",
  'A hilltop sanatorium planned as a Maltese cross, empty since 2014.',
  "600 North Main Street, on the hill at the north end of town. Private property, closed since 2014; the sources read do not name the present owners, and the Lawrence County Record reported in June 2025 that a company that had used the grounds was leaving. Look from North Main Street; do not go onto the grounds or into the buildings.",
  [L(AP+'Missouri State Sanatorium','https://asylumprojects.org/index.php/Missouri_State_Sanatorium'),
   L('Urban Review STL: Former sanatorium grounds (2008)','https://www.urbanreviewstl.com/2008/04/former-sanatorium-grounds-offers-glimpse-into-missouris-history'),
   L('KBIA: Southwest Missouri rehab center to close (2014)','https://www.kbia.org/post/southwest-missouri-rehab-center-close'),
   L('Lawrence County Record: Solar Solutions, MRC property parting ways (2025)','https://lawrencecountyrecord.com/content/solar-solutions-mrc-property-parting-ways')],
  brick='?',conf='mixed'),
# ---- Kansas ----
N('kansas-state-tb-sanatorium-norton-ks','Kansas State Tuberculosis Sanatorium (Norton Correctional Facility)','Norton','ks','inst','standing',39.84441,-99.81650,'area','view','drive','','1913–',
  "Kansas built its state tuberculosis sanatorium on the bottom land of Prairie Dog Creek about four miles east of Norton, chosen for its fresh air, water, drainage and sunshine; the town's people raised $7,200 to buy the first 240 acres. Asylum Projects says the cornerstone was laid with a dedication service on June 14, 1914, and gives its words as \"In the health of the people lies the strength of the nation.\" It was built on the cottage plan, with the administration building near the middle and a dairy herd, barns and silos across the creek, and the state added about 160 acres in 1934. From 1963 it also took people with intellectual disabilities; in 1968 the tuberculosis patients went to Chanute and it became Norton State Hospital, and in 1987 Norton Correctional Facility opened in its buildings.",
  "An active state prison in the old hospital buildings, by the creek. Which buildings are from the sanatorium years, and the cornerstone itself, were not checked.",
  'A prison in a sanatorium whose cornerstone speaks of the health of the people.',
  "Norton Correctional Facility, a Kansas state prison, east of Norton near the meeting of US 36, US 383 and K-67. An active prison: look from the public road only.",
  [L(AP+'Kansas State Tuberculosis Sanatorium','https://asylumprojects.org/index.php/Kansas_State_Tuberculosis_Sanatorium'),
   L('Kansas Department of Corrections: Norton Correctional Facility history','https://www.doc.ks.gov/facilities/ncf/history')],
  brick='?',conf='mixed'),
# ---- Iowa ----
N('sunnycrest-sanatorium-dubuque-ia','Sunnycrest Sanatorium (Sunnycrest Manor)','Dubuque','ia','inst','standing',42.53258,-90.65437,'site','view','drive','','1919–',
  "Dubuque County's tuberculosis sanatorium was paid for by a $75,000 bond issue that voters approved in 1916, on 27 acres at the north end of town; building was held back until the end of the First World War at the federal government's request. Anton Zwack had the $89,000 contract, work began in May 1919 and was finished by October 1920, and it opened on August 13, 1921 (the Encyclopedia Dubuque's page on Sunnycrest Manor gives 1917 as the year it was built). Dr. Jesse Carl Painter ran it for about 25 years; nearly empty after the Second World War, it closed as a sanatorium around 1957 and its last patients went to Oakdale near Iowa City. About two and a half years later it reopened as the Dubuque County Nursing Home, was added to in 1968, and has been Sunnycrest Manor since 1976.",
  "A county nursing home in use, with a 1968 addition and a renovation finished in 2024. Julien's Journal says the sanatorium was built of concrete with mosaic tiling inside and every room open to fresh air and sunshine; how much of the 1921 building is inside today's nursing home was not confirmed. Interior not checked.",
  'A 1921 fresh-air sanatorium that is still a county home a century on.',
  "2375 Roosevelt Street, Dubuque. A working nursing home run for the county: look from outside and do not disturb the residents.",
  [L('Encyclopedia Dubuque: Sunnycrest Sanitorium','https://encyclopediadubuque.org/index.php/SUNNYCREST_SANITORIUM'),
   L('Encyclopedia Dubuque: Sunnycrest Manor','https://encyclopediadubuque.org/index.php/SUNNYCREST_MANOR'),
   L("Julien's Journal: Sunnycrest at 101 (2022)",'https://juliensjournal.com/?p=16781')],
  brick='?',builder='Anton Zwack',archw="Encyclopedia Dubuque and Julien's Journal: Anton Zwack won the $89,000 construction contract",conf='mixed'),
# ---- South Dakota ----
N('custer-state-hospital-cemetery-sd','Custer State Hospital Cemetery (South Dakota State Sanatorium)','Custer (Sanator)','sd','burial','standing',43.70364,-103.60063,'area','view','drive','cemeteries','1911–2016',
  "South Dakota's state tuberculosis sanatorium stood in the pines about five miles south of Custer: the state bought 150 acres in 1909, the Forest Service gave 800 more, and the first patients came in 1911. About 2,500 were admitted by 1936, the busiest year, with 231, and the post office of Sanator (1921 to 1962) was named for it. The sanatorium closed in 1963 and two weeks later reopened as Custer State Hospital for people with mental disabilities; Harry J. Manning is named as its architect by Asylum Projects. After the developmental center closed in 1996 the grounds held a youth correctional centre and then the STAR Academy, which closed in 2016. The state sold the campus in 2021, the hospital building and its two wings were brought down with explosives at the end of 2022, and the land was divided into home lots.",
  "The buildings are gone. What is left is the hospital's quarter-acre cemetery, which the state kept when it sold the land: 44 graves, 42 of them former residents of the institution and two the parents of a resident. Friends of the CSH Cemetery have restored it since 2022 and are raising money for a memorial and a bench.",
  'The graves the state kept when it sold its sanatorium.',
  "Off US 385 about five miles south of Custer, at the corner of Milky Way Trail and South Star Drive, reached by a gravel road through the new home lots (Custer County Chronicle, July 2025). The cemetery is state land; the lots round it are private. Whether the road is public was not checked: stay on the road and respect the homes.",
  [L(AP+'Custer State Hospital','https://asylumprojects.org/index.php/Custer_State_Hospital'),
   L('Custer County Chronicle: State hospital cemetery picnic (2025)','https://www.custercountychronicle.com/node/91680'),
   L('Custer County Chronicle: STAR Academy buyers plan to build, subdivide (2021)','https://custercountychronicle.com/content/star-academy-buyers-plan-build-subdivide'),
   L('Hill City Prevailer News: STAR buildings to be leveled (2022)','https://hillcityprevailernews.com/content/after-months-delay-star-buildings-be-leveled'),
   W('Sanator, South Dakota')],
  brick='?',conf='mixed'),
]
PIN_NOTES={
 'missouri-state-sanatorium-mount-vernon-mo':'OpenStreetMap address point for 600 North Main Street; on the aerial it falls on a cross-shaped building with pitched roofs among the large hospital buildings on the hill; which building it is was not confirmed, so area precision.',
 'kansas-state-tb-sanatorium-norton-ks':'OpenStreetMap point for Norton Correctional Facility fell on a lawn inside the prison; moved 31 m onto the nearest low building on the Kansas aerial, among the scattered campus buildings by the creek, so area precision.',
 'sunnycrest-sanatorium-dubuque-ia':'OpenStreetMap point for Sunnycrest Manor at 2375 Roosevelt Street; on the aerial it falls on the long nursing home building in the woods.',
 'custer-state-hospital-cemetery-sd':'ArcGIS geocoder point for South Star Drive beside the former STAR Academy campus; the aerial shows the old campus roads and a few buildings, and the cemetery itself could not be picked out, so area precision.',
}
