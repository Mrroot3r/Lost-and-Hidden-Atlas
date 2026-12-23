# Old lights, and river towers built like lighthouses, in states with no coast: read from the Lighthouse Directory, National Register and Landmark
# forms, city landmark pages and the pages named with each place.
from data_b import N
from data_ma import W

CL1 = ['City of St. Louis: Intake Water Tower No. 1','https://stlouis-mo.gov/government/departments/planning/cultural-resources/city-landmarks/Intake-Water-Tower-1.cfm']
CL2 = ['City of St. Louis: Intake Water Tower No. 2','https://www.stlouis-mo.gov/government/departments/planning/cultural-resources/city-landmarks/Intake-Water-Tower-2.cfm']
LDMO = ['The Lighthouse Directory: Missouri','https://ibiblio.org/lighthouse/mo.htm']

BATCH={'key':'light_inland','label':'Lighthouses, the inland states','added':'2026-12-23 03:52'}

PLACES=[
N('mayor-andrew-broaddus-louisville','Mayor Andrew Broaddus (Life-Saving Station No. 10)','Louisville','ky','light','standing',38.25926,-85.75514,'exact','view','drive','','1929',
  'The only floating life-saving station left in the country. The first station on an inland river opened here on November 4, 1881 to catch boats before the Falls of the Ohio did, and three days later it had its first rescue, the stranded new steamboat Baton Rouge. The log for the next day tells of "a man and two ladies of a rather cozy virtue" drifting toward the Falls. In 1914 the crew took 215 people off the steamer Queen City. The present boat, the third, was built at Dubuque, Iowa in 1929 and served until October 1, 1972.',
  look='A steel-hulled houseboat of two decks, 98 feet by 38, with a square lookout tower on the roof. The lookout stood his watch with no chair allowed, and had to punch a time clock to prove he was awake. The two wells for the rescue boats have been decked over.',
  hook='No chairs were allowed in the lookout.',
  accn='Moored at the foot of Fourth Street, 401 West River Road, beside the steamboat Belle of Louisville, which uses it as wharf and offices. Look from the wharf; whether visitors may go aboard was not stated.',
  links=[W('Mayor Andrew Broaddus'), ['National Historic Landmark form','https://npgallery.nps.gov/NRHP/GetAsset/NHLS/89001446_text'], ['Belle of Louisville: Mayor Andrew Broaddus','https://www.belleoflouisville.org/mayor-andrew-broaddus/'], ['Belle of Louisville: the Life-Saving Service on the Ohio','https://www.belleoflouisville.org/the-life-saving-service-on-the-ohio-a-short-history/']],
  brick='no'),

N('cincinnati-water-intake-pier-fort-thomas','Cincinnati Water Intake Pier','Fort Thomas','ky','water','standing',39.06881,-84.43636,'exact','view','drive','','1898–1907',
  'What looks like a castle in the Ohio River is where Cincinnati has drunk from since 1907. It stands on the Kentucky side because the river ran deepest there. The water goes to the Ohio bank through a brick-lined tunnel about 1,400 feet long under the river, dug by hand with the help of mules. Two red flashes every six seconds mark it for boats, so the Lighthouse Directory counts it as a working lighthouse.',
  look='A round stone tower 100 feet tall with a pointed roof like a dunce cap, on a stone pier in the river. A 320-foot iron truss bridge joins it to the Kentucky shore.',
  hook='A castle in the river, and Cincinnati drinks from it.',
  accn='Beside Mary Ingles Highway (Route 8), and also seen from the Ohio side. It belongs to Greater Cincinnati Water Works, is still in use, and is closed.',
  links=[['The Lighthouse Directory: Kentucky','https://www.ibiblio.org/lighthouse/ky.htm'], ['LINK nky: the history behind Fort Thomas','https://linknky.com/uncategorized/2017/08/08/the-history-behind-fort-thomas-active/'], ['Bridges & Tunnels: the intake bridge','https://bridgestunnels.com/location/cincinnati-municipal-water-intake-bridge/'], ['American Society of Civil Engineers: Old River Station','https://www.asce.org/about-civil-engineering/history-and-heritage/historic-landmarks/old-river-station'], ['WVXU: the castle along the Ohio River','https://www.wvxu.org/podcast/oki-wanna-know/2023-06-14/what-castle-along-ohio-river']],
  brick='no'),

N('chain-of-rocks-intake-tower-1-st-louis','Chain of Rocks Intake Tower No. 1','St. Louis','mo','water','standing',38.75847,-90.17684,'exact','view','walk','','1894',
  'A stone castle in the middle of the Mississippi, built in 1894 to draw water for St. Louis. It has been compared to the towers on the Rhine near Bingen. Men were posted in it at times, and lamps burned in it when boats still ran between the two towers. It has been dark since.',
  look='An oval stone tower about 50 feet tall, with a round turret under a green conical roof, rising straight out of the river.',
  hook='A Rhine castle in the Mississippi.',
  accn='Seen from the Old Chain of Rocks Bridge, a bridge for walkers and cyclists. The tower is closed. It is a City Landmark.',
  links=[CL1, LDMO, ['About St. Louis: the water intake towers','https://aboutstlouis.com/local/buildings/water-intake-towers-on-the-mississippi-river']],
  brick='no', arch='William S. Eames', archw='The City of St. Louis page names William Eames as architect',
  apart='chain-of-rocks-intake-tower-2-st-louis: two separate intake towers about 220 m apart in the river'),

N('chain-of-rocks-intake-tower-2-st-louis','Chain of Rocks Intake Tower No. 2','St. Louis','mo','water','standing',38.75914,-90.17446,'exact','view','walk','','1915',
  'The second of the two water towers in the river, drawn like a Roman villa rather than a castle. Workmen lived in it round the clock until the late 1920s to work the gates that let the water in. It is empty now and kept as a standby. The city\'s page for it says 1915, and its page for the first tower says 1913. The state line runs close by, and the Lighthouse Directory puts this tower in Illinois.',
  look='A broad pale tower with rounded ends, standing in the Mississippi about 220 m from the first one and nearer the bridge. The pages read do not say what it is built of.',
  hook='Men once lived in this house in the river.',
  accn='Seen from the Old Chain of Rocks Bridge, a bridge for walkers and cyclists. The tower is closed. It is a City Landmark.',
  links=[CL2, CL1, ['About St. Louis: the water intake towers','https://aboutstlouis.com/local/buildings/water-intake-towers-on-the-mississippi-river']], brick='?', conf='mixed', arch='Roth & Study', archw='The City of St. Louis page names Roth and Study as architects'),

N('omohundro-intake-tower-nashville','Omohundro Water Intake Tower','Nashville','tn','water','standing',36.16457,-86.72008,'exact','view','drive','','1892',
  'A little round house in the Cumberland River that took in Nashville\'s drinking water for its big pumping station downstream. The National Register form says it was completed in 1892; the Lighthouse Directory and the roadside marker say 1889. It was dropped from use in 1986, has been restored lately, and flashes red to warn boats.',
  look='About 75 feet from foot to peak: by the Register form, a tall round limestone base, a one-story brick room on top with four windows, and a pointed slate roof. The Lighthouse Directory calls it a brick tower with a wooden room, once painted white. The only door was reached by a metal ladder.',
  hook='A round house in the river with a ladder for a front step.',
  accn='In the river about 50 feet off the south bank, 1,700 feet upstream of the Omohundro pumping station. The best view is from Shelby Park, across the river. The tower is closed; it belongs to Metro Water Services.',
  links=[['National Register form','https://npgallery.nps.gov/GetAsset/96e47797-c595-46ec-97f1-1e2efef62845'], ['National Register record: Omohundro Water Filtration Complex','https://npgallery.nps.gov/AssetDetail/NRIS/87000380'], ['The Lighthouse Directory: Tennessee','https://ibiblio.org/lighthouse/tn.htm'], ['Historical Marker Database: Omohundro','https://www.hmdb.org/m.asp?m=221484']],
  brick='?', conf='mixed'),

N('singing-towers-clinton-ia','The Singing Towers','Clinton','ia','curio','standing',41.84248,-90.18374,'site','public','walk','','about 1935',
  'Three little lighthouses on the Mississippi levee that were never lighthouses. The Works Progress Administration built them about 1935 as ornaments for the riverfront, and music was played from their tops. River charts mark them, with care, as "unlit lighthouses".',
  look='Three small eight-sided masonry towers in a row, white with blue bands and blue metal lanterns.',
  hook='Three lighthouses that sang and never shone.',
  accn='On the levee along Riverview Drive, opposite 4th and 5th Avenues South. They belong to the City of Clinton. The pin is on the northernmost of the three.',
  links=[['Lighthouse Digest: the Clinton towers','https://www.foghornpublishing.com/Digest/database/uniquelighthouse.cfm?value=3978'], ['SAH Archipedia: Riverview Park','https://archipediavm.upress.virginia.edu/buildings/IA-01-ME081'], ['The Lighthouse Directory: Iowa','https://ibiblio.org/lighthouse/ia.htm']],
  brick='?', builder='Works Progress Administration', archw='Lighthouse Digest and the Lighthouse Directory say the WPA built them'),
]

PIN_NOTES={
 'mayor-andrew-broaddus-louisville':'Set on the pale-roofed boat moored beside the Belle of Louisville on the aerial; OpenStreetMap agrees.',
 'cincinnati-water-intake-pier-fort-thomas':'Set on the round tower at the river end of its bridge on the aerial.',
 'chain-of-rocks-intake-tower-1-st-louis':'Set on the tower with the conical roof on the aerial; OpenStreetMap agrees.',
 'chain-of-rocks-intake-tower-2-st-louis':'Set on the second tower in the river on the aerial.',
 'omohundro-intake-tower-nashville':'Set on the red-roofed round tower just off the south bank on the aerial.',
 'singing-towers-clinton-ia':'Set on the northern tower and its shadow on the levee on the aerial; the other two were not made out.',
}
