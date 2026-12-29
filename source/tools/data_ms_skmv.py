# December 27, 2026: Perry County, Mississippi (batch ms_skmv), claimed by name with tools/choose.py --county.
# Ground: New Augusta, Richton, Runnelstown, Beaumont and the Leaf River. Sources opened: the state's Historic
# Resources Inventory records and photographs, two Register forms, SAH Archipedia, the Historical Marker Database,
# the state transportation department's inspection report for the highway bridge, and local news.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
MD='https://www.apps.mdah.ms.gov/Public/prop.aspx?view=facts&id='
BATCH={'key':'ms_skmv','label':'Mississippi: Perry County','added':'2026-12-27 16:29'}

PLACES=[
N('perry-county-courthouse-new-augusta','Perry County Courthouse','New Augusta','ms','gov','standing',31.20401,-89.03529,'exact','view','drive','','1904',
'In 1903 Perry County moved its seat from Augusta, on the Leaf River, to New Augusta, beside the new railroad depot, and put up this courthouse. W. S. Hull designed it and the Hattiesburg architect Robert E. Lee supervised the building. '
'It was the courthouse for the county\'s first district, with another at Hattiesburg, until Forrest County was cut off in 1908. A fire in February 1990 damaged it badly: the state inventory says it was gutted, and SAH Archipedia says the roof and the upstairs courtroom were damaged. It was rebuilt within the old walls and reopened in 1992; a photograph on the restoring architects\' page shows the brick shell standing without its roof.',
look='Red brick, with a tall pedimented portico of white columns raised on a brick arcade. The two-story annex set back on the south side was added in the 1990s repairs. A county war memorial of 1987 stands on the lawn. Interior not checked.',
accn='A working county building on Main Avenue between 1st and 2nd Streets. Go in on county business in office hours; otherwise look from the lawn and street. Parking not checked.',
links=[L('State inventory record',MD+'24999'),L('The restoring architects, with photographs','https://www.ar-architects.com/perry-county-courthouse'),L('SAH Archipedia','https://sah-archipedia.org/buildings/MS-02-PW24'),L('Photograph with the memorial (HMdb)','https://www.hmdb.org/m.asp?m=191237')],
arch='W. S. Hull; Albert and Lewis',archw='SAH Archipedia: "1904, W. S. Hull; 1992 repairs and annex, Albert and Lewis". The state inventory names both.',
brick='yes',bcol='red',stars=3),

N('old-perry-county-jail-new-augusta','Old Perry County Jail','New Augusta','ms','jail','standing',31.20407,-89.03583,'exact','view','drive','','1904',
'The county\'s two-story brick jail, built in 1904 behind the new courthouse and made a Mississippi Landmark with it in 1986. The Perry County Historical and Genealogical Society later ran its museum here. Local reporting says the museum was badly damaged in Hurricane Katrina; it reopened in April 2026 in another building, at Runnelstown.',
look='Look for the two-story brick block behind the courthouse, partly hidden by trees. A roof shows there in aerial pictures up to 2024. Its condition today, and what survives inside, were not checked.',
accn='County property behind the courthouse, on 1st Avenue between 1st and 2nd Streets. No page read says it opens to visitors now: look from the street. Parking not checked.',
links=[L('State inventory record',MD+'25000'),L('SAH Archipedia on the courthouse and jail','https://sah-archipedia.org/buildings/MS-02-PW24'),L('Mississippi Free Press on the county museum','https://www.mississippifreepress.org/museum-reopening-restores-perry-county-history/')],
conf='mixed',brick='yes',stars=3),

N('enon-lodge-masonic-hall-new-augusta','Masonic Hall, Enon Lodge No. 199','New Augusta','ms','lodge','standing',31.20283,-89.03513,'exact','view','drive','','1921',
'A two-story brick block of 1921 with stores below and the lodge room upstairs. Enon Lodge was chartered in 1856 at the Enon settlement, moved to Old Augusta in 1868, and followed the county seat to New Augusta some time after 1904.',
look='A plain two-story commercial front on Main Street near Second Street. No picture of it was found, so its present front, and whether the lodge still meets upstairs, were not checked.',
accn='Private. Look from the street. Parking not checked.',
links=[L('State inventory record',MD+'34732'),L('Perry County lodges (MSGenWeb)','https://www.msgw.org/perry/public_html/mason.html')],
conf='mixed',brick='?',stars=2),

N('mahned-bridge-new-augusta','Mahned Bridge','New Augusta','ms','bridge','standing',31.22680,-89.08747,'exact','ask','drive','','1903',
'A one-lane iron bridge over the Leaf River, made in 1903 by the Chicago Bridge and Iron Company and one of the first to cross the river in south Mississippi. It has two spans of different patterns, a camelback truss of 218 feet and a Pratt truss of 117 feet. '
'Vandals burned the approach deck around 1980 and the bridge has been out of use since. It went on the National Register in 1997 as one of the few camelback trusses left in the state.',
look='The two pin-connected iron trusses on concrete-filled iron piers, standing over the river. Wikipedia says the plank deck has been taken off.',
accn='The Register form gives the Perry County Board of Supervisors as owner and says the road to the bridge had been closed; whether it is still closed was not checked. Ask the county before going down Mahned Road. Do not go out on the bridge. It can also be seen from a boat on the river. It is a remote spot: go by day and not alone.',
links=[W('Mahned Bridge'),L('National Register form','https://www.apps.mdah.ms.gov/nom/prop/25004.pdf'),L('State inventory record',MD+'25004')],
brick='no',hook='An iron bridge left standing in the river woods since about 1980.',stars=4),

N('bogue-homo-creek-bridge-richton','Bogue Homo Creek Bridge','Richton','ms','bridge','standing',31.35798,-89.02594,'exact','view','drive','','1942',
'A steel through truss of 1942 that still carries Highway 42 over Bogue Homo Creek, west of Richton. The truss span is 150 feet in a bridge 902 feet long. The state\'s 2023 inspection report shows that trucks too tall for it have struck it, and several of its posts and the lower bars of both entrance frames have been replaced with bolted pieces. The report spells the creek Bogue Homa.',
look='Riveted steel overhead as you drive through: seven bays, with the peak at the middle. Inspectors rated it fair in 2024.',
accn='A state highway with traffic. See it by driving through; do not walk on it, and stop only where it is safe and legal. No parking was checked.',
links=[L('Inspection report (PDF)','https://transportationplanroom01.blob.core.windows.net/uploads/6e037fd8-1ce3-457a-8100-5cc57f3139aa-Perry_SR_42_Br_76.2.pdf'),L('BridgeLookup','https://bridgelookup.com/bridge/278291'),L('State inventory record',MD+'25016')],
brick='no',stars=2),

N('runnelstown-school-runnelstown','Runnelstown School: the 1929 building and the gymnasium','Runnelstown','ms','school','standing',31.37627,-89.11278,'site','view','drive','','1929–1940',
'The old white high school of Runnelstown: a one-story brick building of 1929 and a brick gymnasium of 1940, on a campus that is still a school. The cornerstone names T. D. Mixon as architect and L. E. and W. F. Breland as contractors. The gymnasium was made a Mississippi Landmark in 2005.',
look='The gymnasium front has GYMNASIUM in white letters over three doors, under a stepped parapet with ribbed brickwork on both sides. State photographs of 2005 show the 1929 building with an arched brick entrance, wood floors, old auditorium seats and the cornerstone; whether those are all still there was not checked.',
accn='An active school campus at 9214 Old Highway 42 East. Look from the road; do not walk onto the grounds during school use without asking at the office. Parking not checked. The county museum is in a former library building behind Runnelstown Elementary; local reporting in April 2026 gave Tuesdays and Thursdays, 10 to 2, free.',
links=[L('State inventory record, 1929 building',MD+'34447'),L('State inventory record, gymnasium',MD+'42005'),L('Mississippi Free Press on the county museum','https://www.mississippifreepress.org/museum-reopening-restores-perry-county-history/')],
arch='T. D. Mixon',builder='L. E. & W. F. Breland',archw='The cornerstone, in a state inventory photograph of 2005.',
stone='RUNNELSTOWN HIGH SCHOOL ERECTED 1929 A.D.',stonew='A state inventory photograph of the cornerstone, 2005. The stone goes on to name the school officials, the architect and the contractors.',
brick='yes',bcol='red',stars=3),

N('front-street-richton','Front Street, Richton','Richton','ms','town','standing',31.34780,-88.93572,'area','public','drive','','c. 1910',
'Richton grew up as a lumber town on the railroad and was incorporated in 1905; a 1925 state history calls it a flourishing lumber and market town. Its row of old storefronts still stands on South Front Street. The state inventory dates the public library\'s building at 210 Front Street to about 1910.',
look='One- and two-story brick and stuccoed storefronts with porches and awnings, including the bank. At Front Street and Dogwood Avenue a marker tells of the Emery Home, a maternity home for unwed mothers run in Richton from 1931 to 1963; whether its house stands was not checked.',
accn='Public street; the buildings are private businesses. Parking on the street side; rules not checked.',
links=[L('State inventory record, library',MD+'2145882866'),L('Richton (Mississippi Rails)','https://msrailroads.com/Towns/Richton.htm'),L('Perry County in a 1925 state history','http://msgw.org/history/perry.htm'),L('Front Street in a marker photograph (HMdb)','https://www.hmdb.org/m.asp?m=276529')],
brick='some',bcol='red',stars=2),

N('old-first-presbyterian-church-richton','Old First Presbyterian Church','Richton','ms','worship','standing',31.34830,-88.93928,'exact','view','drive','','c. 1919',
'A one-story church on Cedar Avenue that the state inventory dates to about 1919 and lists as the former First Presbyterian Church.',
look='No ground picture was found, so its windows, front and present use were not checked. The building shows on current aerial pictures.',
accn='Owner not checked. Look from the street. Parking not checked.',
links=[L('State inventory record',MD+'25012')],
conf='mixed',brick='?',stars=2),

N('cedar-avenue-queen-anne-house-richton','Queen Anne house at 406 Cedar Avenue','Richton','ms','house','standing',31.34792,-88.94005,'exact','view','drive','','c. 1905',
'A one-story Queen Anne cottage from about 1905, the years when Richton was booming with lumber. The state surveyed and photographed it in 2025 and found its wood siding and windows still original.',
look='A porch wrapping the front, turned posts in two patterns and three kinds of turned railing, original wood siding and a front door with sidelights and a patterned transom. The brick front walk has bricks stamped with their makers\' names, among them LONDON FIRE, RIVERSIDE, LAUREL and STANDARD.',
accn='A private home. Look from the street and do not step onto the yard or walk. Parking not checked.',
links=[L('State inventory record and photographs',MD+'2145913977')],
brick='some',bcol='red',stars=2),

N('beaumont-methodist-church','Beaumont United Methodist Church','Beaumont','ms','worship','standing',31.16786,-88.91873,'exact','view','drive','','1914–1915',
'A frame church with a center front tower, built in 1914 and 1915 in a simple Gothic style. In the 1990s it was covered in vinyl siding and its steeple was altered.',
look='The center tower and the shape of the old church under the newer siding. Windows and interior not checked.',
accn='A church at Mary Avenue and 4th Street. Look from the street; service times not checked.',
links=[L('State inventory record',MD+'24994')],
conf='mixed',brick='no',hours='?',stars=2),
]
PIN_NOTES={
'perry-county-courthouse-new-augusta':'The state inventory point, on the courthouse in the aerial picture.',
'old-perry-county-jail-new-augusta':'The state inventory point, behind the courthouse.',
'enon-lodge-masonic-hall-new-augusta':'The state inventory point, on a two-story building in the aerial picture.',
'mahned-bridge-new-augusta':'On the bridge, which shows clearly over the river in the aerial picture.',
'bogue-homo-creek-bridge-richton':'On the highway bridge; the truss shows in the aerial picture.',
'runnelstown-school-runnelstown':'Between the 1929 building and the gymnasium, from the state inventory points.',
'front-street-richton':'On the row of storefronts on South Front Street, by the public library.',
'old-first-presbyterian-church-richton':'The state inventory point, on a church-shaped roof in the aerial picture.',
'cedar-avenue-queen-anne-house-richton':'The state inventory point, on the house.',
'beaumont-methodist-church':'The state inventory point, on the church.',
}
