# December 23, 2026: places from the leads queue (a scheduled leads session). Each began as a lead in an earlier note;
# the lead itself is a tip only. Every fact below comes from the sources linked on each place: the National Register
# record and form (Krenz-Kerley Trading Post), Courthouses.co (Salisbury's old federal building), the Canadian Register of
# Historic Places (Auberge Grand-Mere and the three Regina buildings), and the Municipal District of Peace's pages, a
# Tourisme Alberta listing and a 2012 visit write-up (St. Augustine's Mission). Pins are address points, an OpenStreetMap
# building and register points, each looked at on the aerial.
# Red brick: 'no' where a source names walls of another material (limestone at Tuba City, marble at Salisbury) or the
# Commons photograph shows a white-sided church with no brick (St. Augustine's); the Commons photographs show buff brick on the Canada Life building's side wall behind its white terra-cotta front
# ('no', buff) and red brick upper storeys over a stone ground floor at the Northern Crown Bank ('some'); the rest are '?'.
from data_b import N

BATCH={'key':'leads_edsm','label':'Leads settled, December 23','added':'2026-12-23 14:57'}

REC='https://npgallery.nps.gov/AssetDetail/NRIS/'
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]

PLACES=[
N('krenz-kerley-trading-post-tuba-city','Krenz-Kerley Trading Post','Tuba City','az','bank','standing',36.13144,-111.23954,'exact','view','drive','','1915',
  "A one-storey trading post of local limestone built in 1915 by the trader Fred D. Krenz, who sold the business in 1916; in the early 1920s John Kerley used it for the Tuba Trading Post's business, and it became known as Kerley's Trading Post. The Office of Indian Affairs bought it in 1925 and made it a commissary and warehouse, and after the Second World War a laundry; it was later an apartment, a library, a shooting range and, in 1990, a set for the film \"Dark Wind\". In March 1991 a fire gutted the inside and burned the roof, windows and doors, but left the stone walls standing. A non-profit group, Tuba City Cultural Projects, restored it to its old look with a state grant, and it was listed on the National Register in 1998.",
  look="Semi-cut, irregularly coursed limestone walls on a rectangular plan, with a flat arch of contrasting sandstone over the main west door; it faces Main Street from about 70 feet back. The interior was rebuilt after the 1991 fire. Present use and whether it opens to visitors not checked.",
  hook="A trader's stone store that became a laundry, a library and a film set, and survived a fire.",
  accn="On the east side of Main Street in the centre of Tuba City, on Navajo Nation land (the Register form gives the owner as the Navajo Nation); look from the street. The Tuba Trading Post is a short walk away. Present use not checked.",
  links=[['National Register record',REC+'98001040'],['National Register form','https://npgallery.nps.gov/GetAsset/52039654-e361-406a-92bf-a6012698587e']],
  conf=None,brick='no',bcol='none',hours='',builder='Frederick D. Krenz',archw='National Register record (architect "Krenz, Frederick D.") and form (built by Fred D. Krenz in 1915, "also its builder")',
  apart='tuba-trading-post: a different trading post with its own Register listing (96001362), up the street; this one is the Krenz building of 1915 (98001040)'),
N('old-federal-building-salisbury-nc','Old Post Office and Courthouse (Rowan County Administration Building)','Salisbury','nc','gov','standing',35.66837,-80.47062,'site','view','drive','','1909–1911',
  "Built from 1909 to 1911 as the federal post office and courthouse for Salisbury, a three-storey building of white Italian marble and concrete. Rowan County bought it in 1979 for $70,000 and turned it into county offices in 1995 and 1996; it is now the J. Newton Cohen Sr. Rowan County Administration Building, and the county commissioners meet in the old courtroom.",
  look="Five arches with recessed entrances along the ground floor, and four Corinthian columns rising through the second and third storeys, on landscaped grounds near the county courthouses. The commissioners' chamber is the old second-floor courtroom; the rest of the interior not checked.",
  hook="A marble federal courthouse that the county bought for $70,000.",
  accn="At 130 West Innes Street, at North Church Street, in downtown Salisbury; county offices. Look from the street; the offices' hours not checked. Street parking downtown.",
  links=[['Courthouses.co: Rowan County','https://courthouses.co/us-states/n/north-carolina/rowan-county/']],
  conf=None,brick='no',bcol='none',hours='',builder='George W. Ashley & Company',archw='Courthouses.co: contractor George W. Ashley & Company of Baltimore; it gives the architect as "James K. Knox, of Washington, DC"'),
N('st-augustines-mission-peace-river','St. Augustine\'s Roman Catholic Mission Church','Peace River','ab','worship','standing',56.15516,-117.44539,'site','ask','drive','','1894 or 1896',
  "A small church of the St. Augustine Mission, which the Oblates of Mary Immaculate founded in 1888 beside the Shaftesbury Trail, south-west of the town of Peace River, to evangelise and teach. The mission's school opened in 1891 and was run by the Sisters of Providence from 1898 to 1950. The church, its cemetery and barn were made Provincial Historic Resources in 1977; the church is called the only early building of any consequence left along the trail. The priests' house of 1918 was moved over the ice to Peace River in 1958. Since 1968 the land, River Lots 21 to 23, has been the Peace River Correctional Centre. The church's date is not confirmed: the municipal district gives 1896, a 2012 visit account 1894.",
  look="The church, its old cemetery beside it and a barn of 1936. A visitor in 2012 found a tiny church with a carefully designed and decorated interior; not checked since.",
  hook="A pioneer mission church inside the grounds of a jail.",
  accn="On River Lot 22 by the Shaftesbury Trail (Highway 684), inside the grounds of the provincial Peace River Correctional Centre: the Municipal District of Peace says permission is needed to enter the site, so ask the centre first.",
  links=[['Municipal District of Peace: Shaftesbury and Bricks Hill sites of historical interest','https://mdpeace.com/sites/20/files/2024-04/Shaftesbury-and-Bricks-Hill-Sites-of-Historical-Interest.pdf'],['Municipal District of Peace: St. Augustine Mission','https://www.mdpeace.com/index-pages/directory-listings/st-augustine-mission'],['Tourisme Alberta: St. Augustine\'s Roman Catholic Mission Church','https://tourismealberta.ca/en/attrait/st-augustines-roman-catholic-mission-church/'],['Tour of the Peace (Part II), 2012','https://albertashistoricplaces.com/2012/06/12/tour-of-the-peace-part-ii/']],
  conf='mixed',brick='no',bcol='none',hours=''),
N('auberge-grand-mere-shawinigan','Auberge Grand-Mère','Shawinigan','qc','hotel','standing',46.6204,-72.6809,'area','view','drive','','1897',
  "Built in 1897 by the Laurentide Pulp Company as a boarding house for its senior, mostly English-speaking staff, part of a company district laid out for its managers at Grand-Mère. Edward Maxwell of Montreal designed it; David Jerome Spence enlarged and altered it from 1912 to the mid-1920s. It became a company hotel for workers and, around 1920, opened to outside guests as a resort. The register calls it one of the oldest company-built hotels in Quebec. Shawinigan cited it as a historic monument in 2008.",
  look="An L-shaped building of two and three storeys facing the river, with gambrel and gable roofs, many dormers, clapboard, rubble stone, shingle and brick, paired and diamond-shaped windows, porches and a covered gallery, set back on a lot with mature trees. Present use and whether it takes guests not checked; interior not checked.",
  hook="A paper company's 1897 boarding house for its managers, later a resort hotel.",
  accn="At 10, 6e Avenue in the Grand-Mère sector of Shawinigan, where the Grand-Mère river meets the Saint-Maurice; look from the street. The pin marks the area, not the building.",
  links=[HP('Auberge Grand-Mère',13260)],
  conf=None,brick='?',hours='',arch='Edward Maxwell; David Jerome Spence',archw='Canadian Register: built to plans by Edward Maxwell; the changes of 1912 to the mid-1920s by David Jerome Spence'),
N('canada-life-assurance-building-regina','Canada Life Assurance Building','Regina','sk','civic','standing',50.45014,-104.61267,'exact','view','walk','','1912–1914',
  "A six-storey office building faced in white terra cotta, built from 1912 to 1914 for the Canada Life Assurance Company, which kept its Saskatchewan headquarters here until 1947; it was then the second tallest building in Regina. The Saskatchewan Government Insurance Office, the first government-owned insurance company in Canada, moved its head office in in 1946, bought the building in 1947 and stayed until 1979. It is a Provincial Heritage Property.",
  look="An ornate white terra-cotta front in the Gothic Revival style with Chicago School touches; the register calls it the most substantial example of the style in Saskatchewan, and a near twin of the same architects' buildings in Calgary and Thunder Bay. An office building today; interior not checked.",
  hook="Regina's white terra-cotta insurance tower of 1914.",
  accn="At 2201 11th Avenue, downtown Regina; an office building. Look from the street.",
  links=[HP('Canada Life Assurance Building',1336)],
  conf=None,brick='no',bcol='buff',hours='',arch='Brown and Vallance',builder='R.J. Lecky and Co. Ltd.',archw='Canadian Register: architect Brown and Vallance, builder R.J. Lecky and Co. Ltd.'),
N('northern-crown-bank-regina','Northern Crown Bank','Regina','sk','bank','standing',50.45000,-104.61075,'exact','view','walk','','1906',
  "A five-storey brick and stone bank and office building of 1906, which the register calls the oldest commercial building in Regina's central business district; it helped make Scarth Street the city's financial block, and was one of Regina's largest buildings when new. It was built for the Winnipeg-based Northern Crown Bank and had Saskatchewan's first passenger elevator, since removed. It is a Provincial Heritage Property.",
  look="Classical Revival, by the Winnipeg architects Blair and Northwood; the stone pediment carries an unusual carving of a prairie farm family. Inside, ornate tile and wood floors and a decorative staircase are named by the register. Used today for a restaurant, offices and homes; interior not checked.",
  hook="A bank pediment carved with a prairie farm family.",
  accn="At 1819 Scarth Street, downtown Regina. Look from the street; the restaurant's hours not checked.",
  links=[HP('Northern Crown Bank',1342)],
  conf=None,brick='some',bcol='red',hours='',arch='Blair and Northwood',builder='R. Watson',archw='Canadian Register: architect Blair and Northwood, builder R. Watson'),
N('regina-armoury','Regina Armoury','Regina','sk','fort','standing',50.45284,-104.63194,'site','view','drive','','1928',
  "A drill hall of 1928, built under the federal program of the years between the wars that paid local regiments to build drill halls, with much local involvement. It stands beside the Regina Exhibition Grounds and is a Recognized Federal Heritage Building.",
  look="A big, fortress-like building with a crenellated roofline, office bays on each side of the centre block and the large drill hall behind, in a restrained Tudor Revival manner. Carved shields in high relief round the main entrance show the national, provincial and city coats of arms. Interior not checked.",
  hook="A crenellated drill hall of 1928 by the exhibition grounds.",
  accn="At 1600 Elphinstone, Regina, by the exhibition grounds; a military building. Look from the street.",
  links=[HP('Regina Armoury',9583)],
  conf=None,brick='?',hours='',arch='Storey and Van Egmond',archw='Canadian Register: architect Storey and Van Egmond'),
]

PIN_NOTES={
 'krenz-kerley-trading-post-tuba-city':'The Register list point fell on Main Street; the pin was moved onto the small stone building set back on the east side of the street.',
 'old-federal-building-salisbury-nc':'The pin is the address point for 130 West Innes Street, checked on the aerial.',
 'st-augustines-mission-peace-river':'The pin is the church as mapped in OpenStreetMap, near the register point, checked on the aerial.',
 'auberge-grand-mere-shawinigan':'The pin is the register point at the mouth of the Grand-Mère river; the building itself could not be told apart on the aerial, so the pin marks the area.',
 'canada-life-assurance-building-regina':'The pin is the address point for 2201 11th Avenue, checked on the aerial.',
 'northern-crown-bank-regina':'The pin is the address point for 1819 Scarth Street, checked on the aerial.',
 'regina-armoury':'The address point fell in the parking lot; the pin was moved onto the large drill-hall building beside it, which looks to be the armoury on the aerial.',
}
