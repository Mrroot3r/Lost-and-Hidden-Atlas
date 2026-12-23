# December 23, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Four places added: the Smith-Murphy octagon house, Davenport, Iowa; the Tabard Inn, Washington, D.C.;
# the Downtown YMCA, Erie, Pennsylvania; and the East Bloomfield village green, New York.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_wqhb','label':'Leads settled: a Davenport octagon, a Washington inn, an Erie YMCA and a village green','added':'2026-12-23 13:02'}

PLACES=[
N('smith-murphy-octagon-house-davenport','Henry H. Smith / J. H. Murphy House (the Octagon House)','Davenport','ia','house','standing',41.52600,-90.56775,'site','view','drive','','1854',
  "An eight-sided house of 1854, built for Henry H. \"Variety\" Smith, who with his wife Mary ran Smith's Philadelphia Variety Store downtown; Mary was its assistant manager and the city's first woman clerk, the Register survey says. It follows the ideas of Orson Fowler, the great promoter of octagon houses: plank-wall construction and a plan adapted from one Fowler published in 1853. The survey names Willett Carroll as architect, and Wikipedia says only that Smith is believed to have hired him. After the Smiths sold the store in 1867 the lawyer J. H. Murphy bought the house. Wikipedia calls it the only octagon house left in Davenport, and the survey the earliest surviving one in Iowa built to Fowler's rules.",
  look="A two-storey eight-sided wooden house on a stone foundation, on a raised lot behind a concrete retaining wall. The survey of 1981 says its brackets and belvedere were taken off, the walls have modern siding and the foundation is faced with concrete, so the shape is what is left of the original look. A private home; interior not seen.",
  hook='An 1854 octagon built to a phrenologist\'s idea of a healthy house.',
  accn="A private house at 512 East 6th Street on Davenport's east side; look from the street and do not go onto the lot. Street parking.",
  links=[L('National Register record 83002508','https://npgallery.nps.gov/AssetDetail/NRIS/83002508'),L('Iowa site survey form (Register nomination)','https://npgallery.nps.gov/GetAsset/1103f3ee-8065-41f4-ae14-92a18b3cd130'),W('Henry H. Smith/J.H. Murphy House')],
  brick='no',bcol='none',arch='Willett L. Carroll',archw="Named as architect on the Iowa site survey form for the Register (1981); Wikipedia says it is believed Smith hired him"),

N('tabard-inn-dc','Tabard Inn','Washington','dc','hotel','standing',38.90744,-77.04009,'site','open','walk','','1887; inn since 1922',
  "Three townhouses of the 1700 block of N Street, the first built in 1887, became the Tabard Inn. Marie Willoughby Rogers, recently widowed, opened 1739 N Street in 1922 as a guest house, added a tearoom within months, named it after the inn in Chaucer's Canterbury Tales, and spread into 1741 in 1928 and 1737 in 1937, joining the three inside, the city's landmark report says. The Navy took it over for three years in the Second World War to house WAVES officers. After Rogers died in 1970 it was threatened with demolition; Fritzi and Edward Cohen bought and reopened it in 1974, and it is called the oldest inn in the city to be continuously owned and run by women. The city made it a landmark in 2020.",
  look="Three late-Victorian townhouses on N Street, south of Dupont Circle, run together as one inn. A 1963 newspaper described a four-storey place with a maze of halls, passageways and staircases, and the city's report of 2020 calls that still accurate.",
  hook='A widow\'s 1922 tearoom that became the oldest woman-run inn in Washington.',
  accn="A working hotel and restaurant at 1739 N Street NW, south of Dupont Circle; anyone may come in to eat. The inn's own site says brunch and dinner are served daily; it gave no times. Parking not checked.",
  links=[L('D.C. Historic Preservation Office: landmark staff report, Tabard Inn (2020)','https://planning.dc.gov/sites/default/files/dc/sites/op/publication/attachments/Historic%20Landmark%20Nomination%20Staff%20Report%201737%201741%20N%20Street%20NW%20Tabard%20Inn%20Case%2020%2001.pdf'),L('D.C. landmark nomination: Tabard Inn','https://planning.dc.gov/sites/default/files/dc/sites/op/publication/attachments/Tabard%20Inn%20nomination_0.pdf'),L('Tabard Inn','https://www.tabardinn.com/')],
  brick='?',hours='Brunch and dinner daily (times not given on the inn\'s front page)'),

N('downtown-ymca-erie','Downtown YMCA','Erie','paw','civic','standing',42.12502,-80.08370,'site','open','walk','','1910–1912',
  "Erie's YMCA was founded in 1860 and in 1878 bought the Barr homestead at Tenth and Peach Streets. A public subscription paid for this tall block on the same corner, put up to replace the old building; a local history blog says it was built in 1912 for more than $200,000, while a description of the cornerstone says it carries 1860 and 1910, and the YMCA itself says it has served the area since 1910. The same blog says Johnny Weissmuller gave a swimming exhibition in its pool in 1915. It is still the downtown branch of the YMCA.",
  look="A high-rise block, as the history blog calls it, on the corner of West 10th and Peach Streets. The cornerstone is described as carrying the dates 1860 and 1910, a chi-rho, the YMCA triangle with the words spirit, mind, body, and a book marked John 17:21. The YMCA calls it a restored historic building. Interior not checked.",
  hook='Johnny Weissmuller swam here in 1915, and lost a race to a local man.',
  accn="A working YMCA, 31 West 10th Street at Peach Street, downtown, for members and program participants. Hours from the YMCA of Greater Erie's branch page, which lists the holidays it is closed. City lots and garages nearby.",
  links=[L('YMCA of Greater Erie: Downtown branch','https://www.ymcaerie.org/branch/downtown'),L("Erie history blog: Erie's YMCA (2015)",'https://eriehistory.blogspot.com/2015/11/erie-ymca.html'),L('Waymarking: the 1910 cornerstone','https://www.waymarking.com/waymarks/WM14N46_1910_YMCA_Erie_PA')],
  conf='mixed',brick='?',hours='Monday to Friday 6 a.m. to 8 p.m., Saturday 9 a.m. to 1 p.m., closed Sunday'),

N('east-bloomfield-village-green','East Bloomfield village green (East Bloomfield Historic District)','Bloomfield','wny','town','standing',42.89528,-77.43444,'site','public','walk','','1789–',
  "The town of East Bloomfield was formed in 1789 as part of the Phelps and Gorham Purchase, and its village grew along Main Street (State Route 5) round a green, the village's history says; when the railroad came in 1854 the business end moved east to East Bloomfield Station, which became the village of Holcomb in 1916, and the two were joined again as the Village of Bloomfield in 1990. The old centre round the green is a National Register historic district of 49 properties, listed in 1989. Beside the green stand the East Bloomfield Academy, built in 1837 and 1838 and a co-educational boarding school from 1839 to 1909, owned by the town historical society since 1970, and the First Congregational Church of 1837.",
  look="Walk the green and South Avenue: the Academy, restored from 1969 and rededicated in 1974, at South Avenue and Park Place; the First Congregational Church at 10 South Avenue on State Street; and the town's monument to its sons who died for the Union in 1861 to 1865, with the names of the dead and where each fell. The other houses and shops of the district were not read about one by one.",
  hook='A Phelps and Gorham village green with its academy and church of the 1830s.',
  accn="Public streets and the village green; the buildings are seen from outside. The Academy belongs to the Historical Society of the Town of East Bloomfield; its opening times were not checked. A parking lot on Park Place, beside the green.",
  links=[W('East Bloomfield Historic District'),L('Village of Bloomfield: history','https://villageofbloomfieldny.gov/history'),L('HMdb: Former Academy (Pomeroy marker)','https://www.hmdb.org/m.asp?m=204320'),L('HMdb: East Bloomfield Academy','https://www.hmdb.org/m.asp?m=125527'),L('HMdb: First Congregational Church','https://www.hmdb.org/m.asp?m=125525')],
  brick='?',th=[42.89553,-77.43360],thn='Park Place lot by the green'),
]

PIN_NOTES={
'smith-murphy-octagon-house-davenport':'From the earlier lead row, on the house roof seen on the aerial at 512 East 6th Street; Wikipedia gives 41.52611, -90.5675.',
'tabard-inn-dc':'From the earlier lead row for 1739 N Street NW; looked at on the aerial.',
'downtown-ymca-erie':'From the Waymarking cornerstone position at West 10th and Peach Streets; looked at on the aerial.',
'east-bloomfield-village-green':'Wikipedia coordinate for the historic district, on the village green by South Avenue; the parking point is the Park Place lot from OpenStreetMap.',
}
