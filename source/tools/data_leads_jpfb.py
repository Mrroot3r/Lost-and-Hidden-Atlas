# December 5, 2026: a leads session (PROMPTS.md job 3), twelve leads from tools/leadq.py. Four stood up as places:
# the drowned site of Fort Nez Perces at Wallula, Washington, seen from its marker; the 1907 statue of John Christian
# Bullitt on the north plaza of Philadelphia City Hall; the 1913 Hotel Rueger (The Commonwealth) in Richmond; and the
# ruins of Cliff Dale, George Zabriskie's 1911 summer house on the Palisades at Alpine, New Jersey.
from data_b import N
from data_ma import W

BATCH={'key':'leads_jpfb','label':'Leads: Wallula, Philadelphia, Richmond, Alpine','added':'2026-12-05 14:50'}

HMDB_FNP=['HMdb: Fort Nez Percés / Fort Walla Walla marker','https://www.hmdb.org/m.asp?m=129498']
HMDB_FWW=['HMdb: Fort Walla Walla state marker (missing)','https://www.hmdb.org/m.asp?m=34559']
PHILART=['Philadelphia Public Art: John Christian Bullitt','https://www.philart.net/art/John_Christian_Bullitt/200.html']
HHA=['Historic Hotels of America: The Commonwealth, history','https://www.historichotels.org/us/hotels-resorts/the-commonwealth/history']
SCOUT=['Scouting NY: The Ruins of Cliffdale Manor','https://www.scoutingny.com/abandoned-on-the-palisades-the-ruins-of-cliffdale-manor/']
SCENES=['Scenes from the Trail: Zabriskie Ruins, March 25, 2017','https://scenesfromthetrail.com/2017/03/25/zabriskie-ruins-palisades-interstate-park']
ATLASOB=['Atlas Obscura: Cliff Dale Manor Ruins','https://www.atlasobscura.com/places/cliff-dale-manor-ruins']
PIPC=['Palisades Interstate Park Commission: Cliffdale','https://njpalisades.org/cliffdale/']

PLACES=[
N('fort-nez-perces-wallula','Fort Nez Percés (Old Fort Walla Walla) site','Wallula','wa','fort','water',46.08445,-118.90960,'area','public','drive','drowned,forts','1818–1855',
  'A fur-trading post built in 1818 by the North West Company at the mouth of the Walla Walla River, named for the Nez Perce though it stood in Walla Walla country; the Hudson\'s Bay Company ran it from 1821 as Fort Walla Walla. The wooden fort burned on October 5, 1841 and was rebuilt largely of adobe; it was abandoned at the start of the war of 1855 and burned again. The site was flooded when McNary Dam was finished in 1954 and lies under Lake Wallula.',
  look='Nothing of the fort is above water. A marker put up by Walla Walla 2020 stands in a pull-out on the west side of US 12, about a quarter mile north of Columbia Way, looking over the river; the marker says the stones set in the ground there came from the forts\' foundations before the flooding. An older state highway marker for Fort Walla Walla was reported missing in 2026. The marker also points to the Wallula History Site on US 730 just past milepost 5, the nearest point to where the forts stood.',
  hook='The Gibraltar of the Columbia, now under a reservoir, and the foundation stones saved from it.',
  accn='A roadside pull-out on US 12; the marker and stones are open to anyone stopping there. The pull-out is beside a busy highway with rail tracks beyond.',
  links=[W('Fort Nez Percés'),HMDB_FNP,HMDB_FWW],conf='',brick='no',bcol='none',hours=''),

N('john-christian-bullitt-statue-philadelphia','Statue of John Christian Bullitt','Philadelphia','pae','curio','standing',39.95305,-75.163915,'exact','public','walk','','1907',
  'A bronze standing figure of John Christian Bullitt, a Philadelphia lawyer, honouring his work reforming the city government, by the sculptor John J. Boyle. It was unveiled in July 1907 on the north plaza of City Hall, at Broad Street and John F. Kennedy Boulevard.',
  look='The bronze figure on its base on the north side of City Hall, south of JFK Boulevard and west of Broad Street. Wikipedia gives the casting marks on the base: JOHN J BOYLE, SC, 1907 and ROMAN BRONZE WORKS, NEW YORK.',
  accn='On the public plaza around City Hall, owned by the City of Philadelphia; seen at any time from the sidewalk. Philadelphia Public Art lists it on the City Hall tour.',
  links=[W('John Christian Bullitt (Boyle)'),W('John Christian Bullitt'),PHILART],conf='',brick='no',bcol='none',hours='',
  arch='John J. Boyle',archw='Wikipedia and Philadelphia Public Art: the statue is the work of John J. Boyle, 1907',
  apart='philadelphia-city-hall: a statue on the plaza north of the building, not the building'),

N('hotel-rueger-richmond','Hotel Rueger (The Commonwealth)','Richmond','va','hotel','standing',37.53846,-77.43566,'site','open','walk','','1912–1913',
  'Louis Rueger, a German immigrant, opened a saloon in downtown Richmond in 1846; it was taken over by the Confederate Navy and burned in the evacuation fire of 1865, and he rebuilt it as the Lafayette Saloon, later adding a small 24-room Hotel Rueger beside it. His grandson William Rueger had the architect Charles M. Robinson design a new nine-story hotel in a Classical Revival manner, begun in 1912 and finished a year later, with a grill room in the basement. It was later the Raleigh Hotel and the Commonwealth Park Suites Hotel, and reopened as The Commonwealth; the restaurant is again called Rueger\'s.',
  look='A nine-story hotel at 901 Bank Street, facing Capitol Square, with a Classical Revival front. It is still a working hotel with a restaurant; interior not checked beyond the hotel\'s own history page.',
  hook='A saloon burned in 1865 that grew into a nine-story hotel on Capitol Square.',
  accn='A working hotel, The Commonwealth, at 901 Bank Street; the lobby and restaurant are for guests and diners. No opening times were read on the hotel\'s pages.',
  links=[HHA],conf='',brick='no',bcol='maybe',hours='?',
  arch='Charles M. Robinson',archw='Historic Hotels of America history page: William Rueger developed the building "with the help of architect Charles M. Robinson in 1912"'),

N('cliff-dale-ruins-alpine','Cliff Dale (Zabriskie estate) ruins','Alpine','njn','landmark','ruins',40.93956,-73.92354,'site','public','hike','','1911–1930s',
  'A fifteen-room stone summer house built in 1911 for George A. Zabriskie, a Pillsbury flour man from an old Bergen County family, on a 25-acre estate on top of the Palisades. John D. Rockefeller Jr. bought it in 1930 with much of the cliff-top to stop building there after the George Washington Bridge opened, and in 1933 gave the land to the Palisades Interstate Park Commission, asking that the cliff-line be returned to nature. The house was taken down to its lowest floors.',
  look='The two-story stone foundation and basement, which held a garage, with stone stairways, a curved double staircase, terraced gardens and the pool. A stone with 1911 on it is reported on the way down the hill. When the house was taken down was not found.',
  hook='One of the Palisades millionaires\' houses, left as a two-story stone shell in the woods.',
  accn='In Palisades Interstate Park (New Jersey section), owned by the Palisades Interstate Park Commission. Hikers reach it from the Long Path along the cliff-top; Atlas Obscura says the ruins are on park land and legal to visit. The parking point is a lot OpenStreetMap maps on the Long Path in the park, about 1 km south; the park\'s own page could not be opened when this was written, so hours and fees were not checked.',
  links=[PIPC,SCOUT,SCENES,ATLASOB],conf='',th=[40.93089,-73.92671],thn='Parking lot on the Long Path, Palisades Interstate Park',brick='?',hours=''),
]

PIN_NOTES={
 'fort-nez-perces-wallula':'The marker\'s position as HMdb gives it (46° 5.067\' N, 118° 54.576\' W), in the pull-out on US 12, between the highway and the railway on the aerial; the fort site itself is under the water to the west.',
 'john-christian-bullitt-statue-philadelphia':'The coordinate Philadelphia Public Art gives for the statue, north of City Hall.',
 'hotel-rueger-richmond':'Address point for 901 Bank Street from the ArcGIS geocoder (a Commons photograph, The Commonwealth hotel, Richmond, shows the pale tall front with no red brick); it falls on a tall pale building at the corner across from Capitol Square on the aerial.',
 'cliff-dale-ruins-alpine':'The OpenStreetMap ruin "Cliff Dale Manor Ruins" on the Long Path. Atlas Obscura gives a point about 1 km farther north (40.948206, -73.924105), but the bare-ground LiDAR shows a squared foundation with terraces below it at the OpenStreetMap point, so that one is kept. The parking point is a lane beside the Palisades Interstate Parkway on the aerial.',
}
