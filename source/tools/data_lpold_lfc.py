# The last names on Wikipedia's lists of the oldest buildings of New Jersey and Maryland that the Atlas did not have.
# Read from the National Register forms, the Maryland Historical Trust's inventory files and the pages of whoever shows each place.
from data_b import N
from data_ma import W

DC=['National Register form: Lower Deer Creek Valley Historic District','https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001143.pdf']

BATCH={'key':'lpold_lfc','label':'Oldest buildings, New Jersey and Maryland, the last ones','added':'2026-12-23 05:20'}

PLACES=[
N('bayly-house-cambridge-md','Bayly House','Cambridge','md','house','standing',38.57281,-76.07569,'exact','view','drive','','c. 1784; partly rebuilt 1849',
  'The oldest wood found here is not in the house but in the small cabin behind it. The house was long put in the 1740s and called the oldest in Cambridge, and a local account says it was brought from Oxford and later moved across High Street. Tree rings tell a more tangled story: the attic timbers were cut between 1782 and 1784, the first-floor framing in 1849, and the cabin has reused studs from the winter of 1736 to 1737. In October 1857 Lizzie Amby, held in slavery by Dr. Alexander Hamilton Bayly of this house, escaped with her husband Nat and fourteen others.',
  look='The house on High Street, with signs about its history. The cabin stands in the back yard: a one-story frame building with a gabled roof, moved to this spot in the mid-1800s, by a University of Maryland study. Archaeologists found a doll\'s head, a toy tea set and broken teacups under its floor. Whether enslaved people lived in it had not been proved in the sources read. Interior not checked.',
  accn='A private home at 207 High Street, not open. The Harriet Tubman Byway says it is to be viewed only from the sidewalk. Do not go into the yard to see the cabin.',
  links=[['Harriet Tubman Byway: High Street District and Bayly Cabin','https://harriettubmanbyway.org/?p=3220'],['Oxford Tree-Ring Laboratory: Maryland','https://www.dendrochronology.com/bymd.html'],['Visit Dorchester: The Bayly Historic Site','https://visitdorchester.org/listing/the-bayly-historic-site'],['University of Maryland: study of the cabin','https://arch.umd.edu/bayly-architectural-investigations']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('cox-davis-barnes-house-churchville','Cox-Davis-Barnes House','Churchville','md','house','standing',39.58614,-76.23271,'exact','view','drive','','c. 1760, or 1814–1835',
  'A miller\'s house set so far into its hill that the front has a full extra floor and the back has none. William Cox applied to put a mill on the stream just to the west in 1760, and the National Register form thinks he probably began the house then; the stream is still called Mill Brook. The state\'s own file puts it between 1814 and 1835, though it says the look of the house suggests something earlier. Cox also led the Deer Creek Friends\' committee for people they had freed from slavery, set up in 1779 after reports of freed people being enslaved again.',
  look='By the Register form, a small rubblestone house of two stories and three bays under a gabled roof, with a two-story porch across the front, and a separate stone kitchen behind it to the northeast. A brick chimney rises from each.',
  accn='A private house at 1000 Glenville Road, at the corner of Cool Branch Road. It is not open. It stands about 80 feet back from the road among trees, so leafless months should show it best. No place to park was found.',
  links=[DC,['Maryland Historical Trust: file on the house and kitchen','https://apps.mht.maryland.gov/medusa/PDF/Harford/HA-147.pdf']],
  conf='mixed', th=None, thn=None, brick='some', hours=''),

N('preacher-house-kalmia','Preacher House','Bel Air (Kalmia)','md','house','standing',39.61008,-76.28415,'exact','view','drive','','c. 1773',
  'The story here is about the mason. Older residents of Kalmia said that this stone house, and five or six others like it, were built by a free Black stonemason named Rumsey, whose first name nobody could give. The state\'s survey says "possibly" and puts the house at about 1773. Kalmia was a free Black community that grew up partly to house workers for the Deer Creek iron works and later a flint mill.',
  look='By the Register form, a two-story house of rough stone, three bays wide, with small cornerstones, flat brick arches over the windows and a chimney inside each end. The west part is a modern frame addition. A smaller stone house in the same manner stands at 2802 Forge Hill Road.',
  accn='A private home at 3031 Lochary Road, not open. It sits about 250 feet back from the road across a meadow; whether trees hide it was not confirmed. Look from the road only.',
  links=[DC,['Maryland Historical Trust: file on the Preacher House','https://apps.mht.maryland.gov/medusa/PDF/Harford/HA-46.pdf']],
  conf='mixed', th=None, thn=None, brick='some', hours=''),

N('hopkins-hall-house-darlington','Hopkins-Hall House','Darlington','md','house','standing',39.6287,-76.22876,'exact','view','drive','','c. 1730',
  'One family kept this farm for well over a century, until 1873, and the house grew by one small piece at a time. The first piece, of about 1730 by the Register form, is only two bays wide and a story and a half high under a very steep roof. When Samuel Hopkins died in 1839 the list of rooms in his estate already matched the house as it is now, but for a small modern addition.',
  look='By the Register form, a frame house in three parts, with exposed beaded beams and a large fieldstone fireplace inside. It stands by itself among trees in open fields above Hopkins Branch. Interior not checked.',
  accn='A private farmhouse at 1839 Trappe Church Road, not open. It is about 350 feet from the road across a field; look from the road, not the lane.',
  links=[DC],
  conf='', th=None, thn=None, brick='?', hours=''),

N('relief-fire-company-mount-holly','Relief Fire Company and its first firehouse','Mount Holly','njs','gov','standing',39.99247,-74.7849,'exact','view','drive','','company 1752; little firehouse c. 1798 or 1825–1850; station 1884',
  'There is a firehouse inside this firehouse. The little one is a wooden shed of about 8 by 12 feet that spent years as a toolshed in St. Andrew\'s Cemetery and came back to the company in 1970. Local lore dates it to 1752, when the company was founded as the Britannia; the Register form says about 1798, and a look at its nails and saw marks in 2022 suggested the second quarter of the 1800s. It now stands in the history room of the Relief station with an 1880 Silsby steam fire engine. The form calls the company the oldest volunteer fire company in continuous service in the country.',
  look='The old station on Pine Street, given as 1884 in a trade magazine and 1895 in another account, joined to a large modern station finished in 2023. By the Register form, the little firehouse has beaded weatherboards, a board-and-batten door and open rafter ends.',
  hook='The country\'s oldest firehouse, some say, is kept indoors in a bigger firehouse.',
  accn='A working fire station at 17 Pine Street, run by Mount Holly Fire District No. 1. No page read gives visiting hours for the history room, so ask the district first. Keep clear of the engine bays.',
  links=[['Firehouse: Relief Firehouse','https://firehouse.com/stations/in-quarters/media-gallery/55302919/regan-young-england-butera-mount-holly-nj-fire-district-no-1-relief-firehouse'],['Philadelphia Inquirer, 2022','https://www.inquirer.com/news/historic-firehouse-preservation-mount-holly-nj-20220516.html'],['National Register form: Mount Holly Historic District','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/73001084_text']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('garretson-forge-and-farm-fair-lawn','Garretson Forge and Farm','Fair Lawn','njn','house','standing',40.92388,-74.1305,'exact','open','drive','','c. 1720; main part 1760',
  'Where the forge stood was unknown when the farm was listed in 1974. It is marked on the maps made for George Washington\'s army, and old tools and forgings turned up in the dirt floors of the work sheds, but not its place. Peter Garretson bought the land in 1719, and six generations of the family lived here, until 1950. People enslaved by the family lived here too. The low kitchen wing is the older part: the Register form gives 1720 to 1725, a later survey says before 1708, and the larger part followed in 1760.',
  look='A long, low Dutch house of local sandstone, rough in the wing and neatly squared in the main part. The big gambrel roof, dormers and pillared porch are changes of about 1900. Inside are a restored open Dutch fireplace without side walls and a beehive oven. Around it are an early 1800s carriage house, a barn, a small wooden outbuilding of about 1800 and an herb garden.',
  accn='A small farm museum at 4-02 River Road, kept up by volunteers, who lead tours of the house and garden. Group visits at other times by arrangement. The hours are from the farm\'s own page. Who owns the land, and where to park, were not found.',
  links=[['Garretson Forge and Farm','https://garretsonfarm.org/'],['The farm\'s history page','https://garretsonfarm.org/history.php'],W('Garretson Forge and Farm'),['National Register form: Peter Garretson House','https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001153.pdf']],
  conf='mixed', th=None, thn=None, brick='?', hours='Second and fourth Sundays, March to November, 1 to 4 p.m.'),
N('spermaceti-cove-lifeboat-station-1849-highlands','Spermaceti Cove lifeboat station of 1849','Highlands','njc','landmark','standing',40.3966,-73.9861,'exact','open','drive','','1848–1849',
  'Eight boathouses were set along the New Jersey beaches in 1848, from Sandy Hook to Little Egg Harbor, so that volunteers could reach shipwrecks with the gear already on the sand. This is the only one of the eight left, by the state\'s marker beside it. A bigger station took over its work at Spermaceti Cove in 1872, and a third, of 1894, still stands out on Sandy Hook. This one was moved here in 1954, up onto the hill of the Twin Lights.',
  look='A small plain gabled building at the north end of the lighthouse, by the parking lot, with a state marker. It is used as a museum exhibit; what is inside was not checked.',
  hook='The last of the first eight lifeboat stations on the Jersey shore, now on top of a hill.',
  accn='On the grounds of the Navesink Twin Lights, a state historic site on Lighthouse Road, with its own parking lot. The U.S. Life-Saving Service Heritage Association says it is open to the public and to check with the site for hours. Hours not checked: the state\'s page would not show them.',
  links=[['U.S. Life-Saving Service Heritage Association','https://uslife-savingservice.org/station-buildings/spermaceti-cove-station-house/'],['State marker at the building','https://www.hmdb.org/m.asp?m=22620']],
  conf='', th=[40.3962,-73.98599], thn='Twin Lights parking lot', brick='?', hours='?'),
]

PIN_NOTES={
'spermaceti-cove-lifeboat-station-1849-highlands':'From OpenStreetMap, which names the building, and the marker\'s position; the pin is on the small roof between the road and the north tower on the aerial.',
'bayly-house-cambridge-md':'From the street address, moved a few yards onto the roof at the sidewalk; the next house up the street is number 209.',
'cox-davis-barnes-house-churchville':'From the street address, moved onto the long roof beside Glenville Road, which trees hide on the newest aerial and a clearer older one shows; the smaller roof to the northeast fits the stone kitchen the state file describes.',
'preacher-house-kalmia':'From the street address; the pin is on the east end of the long roof, because the forms say the frame addition is on the west.',
'hopkins-hall-house-darlington':'From the street address; the aerial shows one farmhouse in trees amid open fields, in several joined parts.',
'relief-fire-company-mount-holly':'From the street address and the map, set on the roof of the old station at the sidewalk; the large flat roofs behind it are the new station.',
'garretson-forge-and-farm-fair-lawn':'The street address falls on the roof of the long house beside River Road, with the garden and outbuildings behind it.',
}
