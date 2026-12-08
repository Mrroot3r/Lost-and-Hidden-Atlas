# December 8, 2026: Tuberculosis sanatoriums of Georgia, Alabama, Mississippi, Louisiana, Arkansas and Florida, a batch of
# the themed pass on TB sanatoria. The Arkansas Tuberculosis Sanatorium at Booneville (with its Nyberg Building) was already on
# the Atlas and is not repeated. Alabama and Florida gave nothing that qualified: Florida's state TB hospitals of 1950 to 1952
# were International Style concrete buildings, now mostly pulled down, and no Alabama sanatorium building could be shown to stand
# (see the note's Leads).
# Sources opened in this session: Wikipedia's articles on Sanatorium (Mississippi), Arrendale State Prison, Greenwell Springs
# and Sunland Hospital; Boswell Regional Center's museum page; the HMdb records of the Sanatorium (Simpson County) and
# Greenwell Springs markers; the Living New Deal pages on Boswell and on the McRae sanatorium; Asylum Projects on Boswell;
# Only In Your State on the Magee museum; the Mississippi Heritage Trust's "Mississippi by Air" post; the Digital Library of
# Georgia's 1911 photograph record; the Encyclopedia of Arkansas on the McRae sanatorium; The Alexandrian and KATV on the 2020
# fire; Central City News (2012) on Greenwell Springs.
from data_b import N
from data_ma import W
BATCH={'key':'sanat_dsth_fbem','label':'Tuberculosis sanatoriums, Georgia, Mississippi, Louisiana and Arkansas','added':'2026-12-08 05:31'}
def L(t,u): return [t,u]
PLACES=[
# ---- Mississippi ----
N('mississippi-state-sanatorium-magee-ms','Mississippi State Sanatorium (Boswell Regional Center)','Magee (Sanatorium)','ms','inst','standing',31.89388,-89.77931,'site','open','drive','','1916–1976',
  "Dr. Henry Boswell, who had tuberculosis himself, pressed the legislature for a state sanatorium; it was authorized in 1916, and the people of Magee gave 200 acres and $2,000 towards it. The first patients came on February 4, 1918, with white and Black patients in separate infirmaries until the state board of health ordered its facilities desegregated in 1968. In 1930 Boswell opened a Preventorium for children at risk, which the county's heritage-trail marker calls the first institution of its kind in the South, and relief workers repaired and added to the buildings in 1934 and 1935. Wikipedia says the place treated tuberculosis until the 1950s; the centre's own page says it closed as a sanatorium in 1976, when it became the Boswell Regional Center for people with developmental disabilities. The community round it is still called Sanatorium.",
  "A landscaped campus that still holds a number of the sanatorium's buildings; Living New Deal says the Preventorium and some residences survive while most other buildings are gone, and a Mississippi Heritage Trust post (2015, with later comments) says the three-storey nurses' home went in 2009 and an old infirmary in 2018. The central building, Dexter Hall, won a heritage award for its restoration in 2014. The Mississippi State Sanatorium Museum, in one of the original buildings (a former staff house, by one account), shows a furnished patient room, a projector from the recreation hall and other relics. Which building on the campus is which was not checked.",
  'A tuberculosis town in the pines, with its own museum.',
  "Boswell Regional Center, 1049 Simpson Highway 149, Magee, a working state centre of the Department of Mental Health; telephone 601-867-5000. The centre's museum page gives no hours. An Only In Your State article gives weekdays 8 a.m. to 4:30 p.m., and a 2015 post says the museum is seen by appointment: call first. The Simpson County Heritage Trail marker stands on Boswell Boulevard south of Sanatorium Road, on the grounds.",
  [W('Sanatorium, Mississippi'),L('Boswell Regional Center: Mississippi State Sanatorium Museum','https://www.brc.ms.gov/node/44'),L('HMdb: Sanatorium marker (Simpson County Heritage Trail)','https://www.hmdb.org/m.asp?m=114432'),L('Living New Deal: Boswell Regional Center','https://livingnewdeal.org/projects/boswell-regional-center-mississippi-state-tuberculosis-sanatorium-magee-ms/'),L('Mississippi Heritage Trust: Mississippi by Air, State Sanitorium','https://misspreservation.com/2015/11/06/mississippi-by-air-state-sanitorium')],
  brick='?',hours='?',conf='mixed'),
# ---- Georgia ----
N('georgia-state-tb-sanatorium-alto-ga','Georgia State Tuberculosis Sanatorium (Lee Arrendale State Prison)','Raoul (Alto)','ga','inst','standing',34.45014,-83.59542,'site','view','drive','','1911–',
  "Georgia opened a public sanatorium for tuberculosis at Alto in 1911; the state's 1950 public health history called it the most ambitious health project it had then undertaken, and a photograph of that year shows a dark frame building with patients on its front porch. Wikipedia says the sanatorium ran until the mid-1950s, when it was handed to the prison system; it became a prison for young men, known in the 1960s and 1970s for its football team and band, and since 2005 Lee Arrendale State Prison has held only women, among them the state's women on death row. The prison's own record gives two opening years, 1926 and 1951, which do not match the sanatorium's story.",
  "Wikipedia says the older original part of the prison was built as the sanatorium in 1911. On the aerial a large dark-roofed block in the middle of the prison stands apart from the newer white-roofed buildings, but no source read says which buildings are the sanatorium's.",
  'The state TB sanatorium that became a prison.',
  "An active state prison of the Georgia Department of Corrections at 2023 Gainesville Highway, Raoul (Alto address): look from the public road only, and do not stop or photograph at the gates.",
  [W('Arrendale State Prison'),L('Digital Library of Georgia: Tuberculosis Sanatorium, 1911','https://dlg.usg.edu/record/nge_ngen_m-10693'),L('Gainesville Times: change in the works at the Alto prison','https://gainesvilletimes.com/columnists/johnny-vardeman/column-another-change-works-alto-prison-facility')],
  brick='?',conf='mixed'),
# ---- Arkansas ----
N('mcrae-memorial-sanatorium-alexander-ar','Thomas C. McRae Memorial Sanatorium (Alexander Human Development Center)','Alexander','ar','inst','ruins',34.61811,-92.44654,'site','view','drive','','1930–2011',
  "Arkansas's tuberculosis sanatorium for Black patients, the first of its kind in the state: a bill was brought in 1923, the Alexander site was chosen in 1924, and it opened with 26 beds (the Encyclopedia of Arkansas gives 1931, Living New Deal January 1, 1930). The WPA paid in 1935 for a building named for Miss Erle Chambers with an operating suite, dining room and craft rooms; a patients' building and nurses' home followed in 1938, a four-storey infirmary in 1949 and a children's building in 1959. After the state's sanatoriums were integrated it became the Alexander Human Development Center in 1968, which closed in 2011. The Alexander Police Department bought the empty campus in 2018, and on March 18, 2020 fire burned through the roof of the old tuberculosis hospital building, which firefighters had used for training in 2018 and 2019.",
  "The aerial shows the long multi-storey hospital building on the west side of Highway 111 burned out, its roof gone and its upper floors open. Which of the sanatorium's buildings it is, and what else on the campus survives, was not checked.",
  'The burned-out sanatorium for Black Arkansans.',
  "14701 Highway 111, Alexander. Owned by the city's police department since 2018 (Encyclopedia of Arkansas); a fire-damaged, closed building: look from Highway 111 only and do not go onto the property.",
  [L('Encyclopedia of Arkansas: Thomas C. McRae Memorial Sanatorium','https://encyclopediaofarkansas.net/entries/thomas-c-mcrae-memorial-sanatorium-6229/'),L('Living New Deal: McRae Sanatorium','https://livingnewdeal.org/projects/mcrae-sanatorium-alexander-ar/'),L('The Alexandrian: Historic Alexander building burns (2020)','https://thealexandrian2013.blogspot.com/2020/03/historic-alexander-building-burns.html')],
  brick='?',conf='mixed'),
# ---- Louisiana ----
N('greenwell-springs-tb-hospital-site-la','Louisiana State Tuberculosis Hospital site (Greenwell Springs Hospital)','Central (Greenwell Springs)','la','inst','marker',30.5762,-90.99403,'site','view','drive','','1923–2012',
  "Greenwell Springs was a resort of mineral springs from the 1850s, with a hotel that Confederate troops used as a hospital in 1862; a second hotel built about 1910 failed when the springs stopped and burned in 1920. The state bought the ground for a tuberculosis hospital, which the roadside marker says was established in 1923, and it later became Greenwell Springs Hospital, a mental hospital for the Florida Parishes. State budget cuts closed it in 2012; a local paper that July said the hospital building still stood and called for it to be pulled down.",
  "The Greenwell Springs marker by the road tells the resort and hospital story. The hospital ground lies about 200 m to the north-east; the recent aerial shows an open field there with paths and no hospital building, but no source read says when it was demolished.",
  'A spa that became the state TB hospital.',
  "The marker stands on the east side of Greenwell Springs Road (Highway 37) at JL Fairchild Road, in the City of Central, beside a state highway; read it from the roadside. Who owns the field where the hospital stood, and whether it is open, was not checked: look from the road.",
  [W('Greenwell Springs, Louisiana'),L('HMdb: Greenwell Springs marker','https://www.hmdb.org/m.asp?m=85681'),L('Central City News (2012): Now is time for Greenwell Springs Historic Park','https://centralcitynews.us/?p=5516')],
  brick='?',conf='mixed'),
]
PIN_NOTES={
 'mississippi-state-sanatorium-magee-ms':'Read off the aerial: the southern of two red-roofed cross-shaped buildings in the middle of the Boswell campus, about 200 m north-west of the HMdb marker point; which building it is was not confirmed, so the pin marks the campus.',
 'georgia-state-tb-sanatorium-alto-ga':'Read off the aerial: the dark-roofed older-looking block in the middle of the prison, about 200 m south-west of the Wikipedia point; no source says it is the 1911 sanatorium, so the pin marks the prison grounds.',
 'mcrae-memorial-sanatorium-alexander-ar':'Read off the aerial: the burned, roofless multi-storey building west of Highway 111, 36 m from the Living New Deal point.',
 'greenwell-springs-tb-hospital-site-la':'HMdb position of the Greenwell Springs marker by Greenwell Springs Road; the aerial shows the road and grass there, with the open former hospital ground (mapped as brownfield in OpenStreetMap) about 200 m north-east.',
}
