# December 27, 2026: Smith County, Mississippi (batch ms_fvda), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH map layer and record pages, with their photographs),
# the National Register nomination of the Taylorsville Signal Office and Watkins General Store, historical marker pages (HMdb),
# Wikipedia, the Smith County page of MSGenWeb, TopoZone, and aerial pictures (USDA 2025; Esri, 2010 and 2022) for what still stands.
# Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def HRI(n): return L('State historic resources inventory record (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
BATCH={'key':'ms_fvda','label':'Smith County, Mississippi','added':'2026-12-27 16:26'}

PLACES=[
N('smith-county-courthouse-raleigh-ms','Smith County Courthouse','Raleigh','ms','gov','standing',32.03416,-89.52316,'site','view','walk','','1912–1913',
'The courthouse in the middle of Raleigh was designed by the Weathers-Foley company of Memphis and built by the Little-Cleckler Construction Company. The state inventory dates it to 1912; '
'the historical marker in front says 1913. It replaced a courthouse of 1892 that burned in 1912, one of several fires that took the county\'s records.',
look='Red brick with white columned porches on two sides, red brick chimneys and a white cupola under a dark dome. The first dome was lost after a roof leak; a new one was dedicated in 2005. '
'Memorial walls stand on the front lawn. Whether the inside keeps old woodwork was not checked.',
accn='Main Street (Highway 35) at Court House Square. A working county building: look from the street or the lawn. Opening hours were not checked.',
links=[HRI('26088'),L('Historical marker (HMdb)','https://www.hmdb.org/m.asp?m=173379'),L('Smith County history (MSGenWeb)','https://msgw.org/smith/'),L('Wikipedia: Raleigh, on the dome','https://en.wikipedia.org/wiki/Raleigh,_Mississippi')],
brick='yes',bcol='red',stars=3,arch='Weathers-Foley & Company',builder='Little-Cleckler Construction Company',
archw='The state inventory record: "Designed by Weathers-Foley & Company and built in 1912 by the Little-Cleckler Construction Company"'),

N('watkins-museum-taylorsville','Watkins Museum (Taylorsville Signal office and Watkins General Store)','Taylorsville','ms','shop','standing',31.82859,-89.42770,'site','open','walk','','1901–1903',
'A small wooden general store that was also a newspaper office. Virgil Watkins started The Taylorsville Signal in January 1901 and moved it into this building two years later; his father took over as editor in 1905, '
'and after his death in 1930 his daughters ran the paper from the store into the 1960s. The historical marker dates the building to 1901, the National Register nomination to about 1903. '
'The town saved it and made it a museum in the early 1970s. The nomination (1986) calls it the only commercial building left from Taylorsville\'s first years.',
look='A one-story frame building under a tin roof, with a full-width porch on cypress posts, double doors of beaded boards and four-over-four windows. The nomination describes pine floors, '
'the store\'s shelves, counters and display cases on the east side, and the newspaper\'s printing press with its shelves of type and gear on the west. It was moved about 10 feet south in 1973. '
'The town water tower next door is dated 1939 in the state inventory.',
accn='326 Eureka Street. The state inventory and the marker call it a museum; its days and hours were not found, so ask at the town hall before making the trip. The outside can be seen from the street.',
links=[L('National Register nomination (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/26117.pdf'),HRI('26117'),L('Historical marker (HMdb)','https://www.hmdb.org/m.asp?m=126796')],
brick='no',hours='?',stars=3),

N('piney-grove-methodist-church-smith','Piney Grove Methodist Church (1881)','Polkville','ms','worship','standing',32.21577,-89.66765,'site','view','drive','','1881',
'A plain country church of weathered boards in a clearing in the woods north of Polkville, with its cemetery beside it. The state inventory dates it to 1881 and calls it a simple vernacular church. '
'It was included in a 1976 photographic study of folk building in the Mississippi Piney Woods.',
look='In state photographs of November 2006: unpainted horizontal boards gone dark brown, a steep front gable over a single door, two doors at the back with a shutter above them, wooden shutters along the sides, '
'a metal roof, and the whole building raised off the ground on blocks. Aerial pictures from 2025 show it still standing. Whether it is still unpainted, and what is inside, were not checked.',
accn='Church and cemetery ground in the country: look from the road or the drive and ask before going further. Services, owner and parking were not checked.',
links=[HRI('26086')],
brick='no',stars=4),

N('dukes-farmstead-smith-county','S. J. Dukes farmstead (log dogtrot house)','Mize','ms','farm','standing',32.04869,-89.67210,'site','view','drive','','1899',
'A log farmhouse of the dogtrot kind, two sides joined under one roof with an open passage between them, at the meeting of dirt roads among pine plantations. The state inventory dates the farmstead to 1899.',
look='In state photographs of November 2012: squared logs with neatly notched corners, some walls covered with boards, a board-ceiled open passage running right through the house, a long porch and a rear wing. '
'Some windows were boarded over. Aerial pictures from September 2025 show the roof still in place. Trees may hide it from the road. About a mile northwest, the Dukes Cemetery has an arched iron gate with its name.',
accn='Private farm property where County Roads 125 and 549 meet Dukes Road, by the state inventory: look only from the public road. Do not go up to the house without the owner\'s permission. The owner was not checked.',
links=[HRI('26083'),L('State inventory: Dukes Cemetery (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=2145887795&view=facts&y=900')],
brick='?',stars=3),

N('polkville-school-ms','Old Polkville School','Polkville','ms','school','standing',32.19194,-89.69352,'site','view','walk','','',
'The former school of Polkville, listed in the state inventory as the Polkville Community Center. No source read gives the year it was built.',
look='In state photographs of November 2006: a long one-story red brick building with groups of tall many-paned windows and a brick chimney; inside, an auditorium stage with a red curtain lettered "P", '
'plaster walls, dark wood trim and a beaded-board ceiling. Aerial pictures show it standing. The inside today was not checked.',
accn='The community center grounds in Polkville: look from the road or the parking area. Opening times were not checked.',
links=[HRI('26084'),L('Wikipedia: Polkville','https://en.wikipedia.org/wiki/Polkville,_Mississippi')],
brick='yes',bcol='red',stars=2),

N('smith-lookout-tower-raleigh','Smith lookout tower','Raleigh','ms','tower','standing',31.99208,-89.51882,'site','view','drive','','',
'A steel fire lookout tower south of Raleigh, named on federal maps as the Smith Lookout Tower. No source read gives the year it went up or who built it.',
look='A tall open steel frame with a small cab on top, inside a fenced yard beside a school bus lot. It and its shadow show clearly on aerial pictures from 2010 and 2022.',
accn='Look from the road. The yard is fenced: do not go in or climb. The owner was not checked.',
links=[L('TopoZone: Smith Lookout Tower','https://www.topozone.com/?p=553737')],
brick='no',stars=2),

N('raleigh-community-house-ms','Raleigh Community House','Raleigh','ms','civic','standing',32.03672,-89.52211,'site','view','walk','','about 1936',
'A community house of about 1936, by the date in the state inventory. Nothing else about who built it or how it was used was found.',
look='No ground photograph or description was found. Aerial pictures show a building with a dark gabled roof beside the highway junction at the north end of a large parking lot, standing in 2010 and in 2025.',
accn='Look from the street. Owner, use and opening times were not checked.',
links=[HRI('26093')],
brick='?',stars=2),

N('mcnair-house-mize','McNair House','Mize','ms','house','standing',31.83801,-89.60572,'site','view','drive','','1875',
'A farmhouse southwest of Mize that the state inventory lists as the McNair House and dates to 1875. No description or history of it was found.',
look='No ground photograph was found. Aerial pictures show a house with a metal roof of several gables in a clearing by the road, at the spot the state gives. That it is the house of 1875 was not checked any further.',
accn='A private house: look from the road only and do not use the drive. The owner was not checked.',
links=[HRI('33735')],
brick='?',stars=2),

N('gasque-chapel-methodist-church','Gasque Chapel Methodist Church','Raleigh','ms','worship','standing',32.17928,-89.52955,'site','view','drive','','1912',
'A country chapel beside its cemetery in the north of the county, dated 1912 in the state inventory.',
look='No ground photograph was found. Aerial pictures show a church with several steep gables next to the rows of the cemetery. How much is left of the 1912 work was not checked.',
accn='Church ground in the country: look from the road, and ask before going further. Services and owner were not checked.',
links=[HRI('26100')],
brick='?',stars=2),

N('pineville-methodist-church-smith','Pineville Methodist Church','Raleigh','ms','worship','standing',32.14317,-89.40354,'site','view','drive','','1900',
'A small church at the Pineville community in the northeast of the county, dated 1900 in the state inventory.',
look='No ground photograph was found. A winter aerial picture shows a small gabled church with what looks like a little tower at the west end, among big trees that hide it in summer. How much is left of the 1900 work was not checked.',
accn='Church ground in the country: look from the road, and ask before going further. Services and owner were not checked.',
links=[HRI('26101')],
brick='?',stars=2),
]

PIN_NOTES={
'smith-county-courthouse-raleigh-ms':'On the courthouse roof, seen from the air.',
'watkins-museum-taylorsville':'On the small metal-roofed building east of the water tower, matched to its size in the National Register nomination.',
'piney-grove-methodist-church-smith':'On the church in the clearing, seen from the air.',
'dukes-farmstead-smith-county':'On the house roof among the trees, seen on a 2025 aerial picture.',
'polkville-school-ms':'On the school building, seen from the air.',
'smith-lookout-tower-raleigh':'On the tower base, seen from the air.',
'raleigh-community-house-ms':'On the roof at the state inventory point, seen from the air.',
'mcnair-house-mize':'On the house at the state inventory point, seen from the air. The state says its points for country places are approximate.',
'gasque-chapel-methodist-church':'On the chapel beside the cemetery, seen from the air.',
'pineville-methodist-church-smith':'On the church among the trees, seen from the air.',
}
