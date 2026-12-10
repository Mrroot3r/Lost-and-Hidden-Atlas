# December 10, 2026: leads from the queue (tools/leadq.py), settled one by one.
# Sources read: Wikipedia; the National Register records and forms (Tabby Manse, Cypress Cemetery, Cardozo Senior
# High School, Home Farm); HMdb (Willey House, Collegiate School and Smithfield Congregational Church markers); NH State
# Parks; Lost New England; the Canadian Register and the Heritage Foundation of Newfoundland and Labrador; the New Haven
# Building Archive (Yale); the Cypress Cemetery Association; Brookline Connection.
from data_b import N
from data_ma import W
BATCH={'key':'leads_pqep','label':'Leads settled: Tabby Manse, the Willey House site, Cardozo and five more','added':'2026-12-10 02:53'}

PLACES=[
N('tabby-manse-beaufort','Tabby Manse (Thomas Fuller House)','Beaufort','sc','landmark','standing',32.43297,-80.67614,'exact','view','walk','','1786–1788',
  'A planter\'s house on Bay Street built by Thomas Fuller in about 1786, one of the few early buildings on the South Carolina coast whose outer walls are tabby, a concrete of whole oyster shells and lime burned from shells, more than two feet thick. The Rev. Mansfield French, an abolitionist minister, bought it during the Civil War; from the 1870s women of his son\'s wife\'s family ran it as a guest house, Tabby Manse, for close to a hundred years. It was listed on the National Register in 1971 and stands in the Beaufort Historic District.',
  look='A two-storey house on a high arcaded basement, its tabby walls covered with sand-coloured stucco scored to look like stone, with a two-tier portico of Tuscan columns below and Doric above and a hip roof. The Register form of 1971 found the outside unchanged apart from a frame kitchen added at the back about 1895, and inside cypress and heart-pine panelling, Adam-style mantels and a fine stair. A private home: interior not open.',
  accn='A private residence at 1211 Bay Street (the Register form and Wikipedia, which says a Beaufort family bought and restored it in 1969). Look from Bay Street, a public street on the waterfront; do not go onto the grounds.',
  links=[W('Tabby Manse'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/71000745'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/ed1aa7b4-72e5-4374-9110-289e1dab3c3e'],['Beaufort.com: The significance of Tabby Manse','https://www.beaufort.com/the-significance-of-tabby-manse/']],
  conf='mixed', brick='no', hours=''),

N('willey-house-site-crawford-notch','Willey House site and Willey Boulders','Hart\'s Location','nhw','hotel','marker',44.18195,-71.39917,'site','public','walk','','1793; burned 1899',
  'The site of the Notch House of 1793, an inn on the turnpike through Crawford Notch, where on the night of August 28, 1826 a storm sent landslides down the mountain behind it. The house was spared, split round by a ledge, but the Willey family, seven of them, and their two hired men died in the slide, probably fleeing. The disaster drew tourists for decades: by 1845 the house had become a 50-bed hotel. The buildings burned in September 1899.',
  look='A bronze marker of 1925 by the Daughters of the American Revolution, "Site of the Willey House, the Landslide 1826", and the Willey Boulders, the outcrop a sign says saved the house, behind the park\'s visitor building of the same name. Nothing of the house itself is left; the slide scars are on Mount Willey above.',
  accn='Crawford Notch State Park, run by NH State Parks, on US Route 302 (1464 US Route 302, Hart\'s Location), with parking at the Willey House area. The park page gives the Willey House building as open 9 a.m. to 5 p.m., subject to change; leashed pets are allowed everywhere except inside it. Season not checked.',
  links=[W('Willey House (New Hampshire)'),['NH State Parks: Crawford Notch State Park','https://www.nhstateparks.org/visit/state-parks/crawford-notch-state-park'],['NH State Parks: Crawford Notch History and the Willey Family Story','https://www.nhstateparks.org/getmedia/cb5e412f-8c0a-45b8-b0ff-362cea4e52e7/Crawford-Notch-History-and-the-Willey-Family-Story.pdf'],['HMdb: Site of the Willey House','https://www.hmdb.org/m.asp?m=239147'],['HMdb: Willey Boulders','https://www.hmdb.org/m.asp?m=239146'],['Lost New England: Willey House','https://lostnewengland.com/2020/03/willey-house-harts-location-new-hampshire-2/']],
  conf='', brick='?', hours='Willey House building 9 a.m. to 5 p.m.', th=[44.18271,-71.39892], thn='Willey House area parking, US Route 302'),

N('home-farm-east-whitehall','Home Farm (Mirriam-Bartholomew House)','Whitehall','wash','landmark','standing',43.53475,-73.33739,'area','view','drive','','c. 1840',
  'A farm in East Whitehall whose brick house, two storeys and five bays with a centre door and a brick kitchen wing behind, was built about 1840 in the Greek Revival style. The farm keeps 17 contributing buildings: a frame cow barn complex, a timber-frame horse and carriage barn, a creamery, a sugar house and a brick smokehouse. It was listed on the National Register in 2008.',
  look='The brick house and the farm buildings round it, seen from County Route 18. Interior not checked.',
  accn='A private farm at 591 County Route 18 (the Register record). Look from the road; the farmyard is private.',
  links=[W('Home Farm (East Whitehall, New York)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/08001147']],
  conf='', brick='?', hours=''),

N('cypress-cemetery-old-saybrook','Cypress Cemetery and the Collegiate School site','Old Saybrook','ctsw','burial','standing',41.28300,-72.35530,'site','public','walk','cemeteries','1679–',
  'The burying ground of the Saybrook Colony on Saybrook Point, still in use, with about 750 gravestones of 1679 to 1904: sandstone tablets and table tombs of the colonial carvers, then marble and granite. The oldest is the sandstone table tomb of Lady Alice Fenwick, wife of the colony\'s governor, who died in 1645; it was carved about 1679, is inscribed 1648 in error, and was moved here with her remains from Tomb Hill in 1870 when the railroad was built. Next to the cemetery on the west is the first site of the Collegiate School, founded in 1701 and moved away in 1716, which became Yale.',
  look='The old burial ground behind a cast-iron fence on College Street, entered by a Gothic metal gate on granite posts cut "Cypress Cemetery"; the Fenwick tomb is at its north end. Markers for the Yale College site stand beside the cemetery.',
  accn='A burying ground run by the Cypress Cemetery Association (its own site); the Register form gives its ownership as public, local. Pedestrian gate on College Street, with a gravel parking area at the south and west edges of the cemetery (the Register form). Hours not checked.',
  links=[['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/100003006'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/c9527d77-3032-4af1-b98e-acd0008570dd'],['Cypress Cemetery Association: About','https://cypresscemeteryosct.org/?p=2'],['HMdb: Yale College Site','https://www.hmdb.org/m.asp?m=182032'],['HMdb: Collegiate School in Old Saybrook and Yale University','https://www.hmdb.org/m.asp?m=182035']],
  conf='', brick='?', hours='?'),

N('harbour-grace-railway-station','Harbour Grace Railway Station (Gordon G. Pike Railway Heritage Museum)','Harbour Grace','nl','rail','standing',47.69573,-53.21846,'site','open','drive','stations','1881–1884; trains to 1984',
  'A one-storey wooden station on high ground in Harbour Grace, on the Harbour Grace branch, which was begun in 1883 and finished in 1884; it later passed to the Reid Newfoundland Company and saw trains until service on the branch ended in 1984. The town made it a municipal heritage site in 2006. The sources differ on its age: the Canadian Register says it was erected in 1881, while the Heritage Foundation says it was likely built around 1884, when the branch was finished.',
  look='Narrow clapboard under a hipped roof with a tall chimney, and a telegraph bay with a double window on each long side, painted in the Reid company\'s yellow ochre and red. The Heritage Foundation says the inside keeps much of its finish, with built-in benches and a small ticket window.',
  accn='A museum and park at 42 Military Road, Harbour Grace, owned by the Town (Canadian Register). The province\'s tourism listing gives a season of June 15 to August 31 and a small fee; the days and times were not read on the town\'s own page.',
  links=[['Canadian Register of Historic Places: Gordon G. Pike Railway Heritage Museum and Park','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=4184'],['Heritage Foundation of NL: Gordon G. Pike Railway Heritage Museum','https://heritagenl.ca/?p=830'],['Newfoundland and Labrador Tourism listing','https://newfoundlandlabrador.com/plan-and-book/attractions/11147979']],
  conf='mixed', brick='?', hours='?'),

N('cardozo-central-high-school-dc','Cardozo Senior High School (old Central High School)','Washington','dc','civic','standing',38.9219,-77.0284,'site','view','walk','','1914–1916',
  'Built in 1914 to 1916 for Central High School, the city\'s first high school, which moved here from Seventh and O Streets. William B. Ittner, a school architect from St. Louis, designed it in the Collegiate Gothic style on a ridge above Florida Avenue, with a stadium of granite tiers below. Central was a school for white students in a segregated system; in 1950 the board gave the building to Cardozo, a school for Black students, and renamed it. It is known as "the castle on the hill", and was fully renovated from 2011 to 2013.',
  look='A long three-storey building of dark red brick trimmed with limestone, a limestone centre pavilion with a loggia and a carved frieze facing Clifton Street, and towers at the rear; behind and below it the granite-tiered stadium and terraces. A working public school: interior not open.',
  accn='District of Columbia Public Schools, at 13th and Clifton Streets NW in Columbia Heights. Look from the streets round it.',
  links=[W('Cardozo Education Campus'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/93001015'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/2d32d2f9-d227-4ab5-be0c-7d31856759b4']],
  conf='', brick='yes', bcol='red', hours='', arch='William B. Ittner', archw='National Register form: "William Ittner designed the building in the Collegiate Gothic style"; Wikipedia names William B. Ittner'),

N('smithfield-united-church-pittsburgh','Smithfield United Church of Christ','Pittsburgh','paw','worship','standing',40.44187,-79.99702,'exact','view','walk','','1925–1926',
  'A downtown church by Henry Hornbostel, whose openwork steeple is seen from all over downtown Pittsburgh. The congregation was founded in 1782 by German immigrants on ground the Penn family granted on Smithfield Street, and this is the fifth church on the spot. The Pittsburgh History and Landmarks Foundation\'s marker gives it as built in 1925–1926; Brookline Connection says 1927.',
  look='The steeple above Smithfield Street and Strawberry Way, and the front with the Landmarks Foundation\'s plaque by the double doors. Interior not checked.',
  accn='An active church at 620 Smithfield Street, on a public street downtown. Service times were not found on a page of the church\'s own.',
  links=[['HMdb: Smithfield Congregational Church','https://www.hmdb.org/m.asp?m=273254'],['Brookline Connection: Smithfield United Church of Christ','https://brooklineconnection.com/history/Facts/SUCC.html']],
  conf='mixed', brick='?', hours='?', arch='Henry Hornbostel', archw='HMdb: the Pittsburgh History and Landmarks Foundation marker, "Built 1925-1926, Henry Hornbostel, Architect"'),

N('sacred-heart-church-new-haven','Church of the Sacred Heart','New Haven','ctsw','worship','standing',41.29822,-72.93095,'site','view','walk','','1854',
  'A Romanesque Revival church of sandstone in the Hill neighbourhood, given by the New Haven Building Archive as built in 1854 to designs by Sidney Mason Stone, the New Haven architect, though the same page files it under the era 1860 to 1910. It belongs to a five-building Sacred Heart campus with a rectory, convent, school and garage. The archive found it vacant and boarded up in 2018; a 2023 account of Stone\'s work still counts it among his buildings standing in the city.',
  look='The sandstone front and the long sides with their narrow round-arched windows. Vacant when last described; interior not open.',
  accn='198 Columbus Avenue, on a public street. Who owns it now and its present state were not checked: look from the street.',
  links=[['New Haven Building Archive (Yale): Church of the Sacred Heart','https://nhba.yale.edu/building?id=224'],['At the Heart of the Matter: New Haven\'s forgotten architect, Sidney Mason Stone','https://attheartofthematter.blogspot.com/2023/07/new-havens-forgotten-architect-sidney.html']],
  conf='mixed', brick='no', hours='', arch='Sidney Mason Stone', archw='New Haven Building Archive (Yale): "Architect Sidney Mason Stone"; the 2023 At the Heart of the Matter article lists the church among his works'),
]

PIN_NOTES={
 'tabby-manse-beaufort':'ArcGIS address point for 1211 Bay Street, the address in the Register form.',
 'willey-house-site-crawford-notch':'HMdb position of the 1925 "Site of the Willey House" marker; the Willey Boulders marker is a few metres away. On the Esri aerial the point is on the park buildings west of US 302; the parking point is the lot across the road from them.',
 'home-farm-east-whitehall':'ArcGIS address point for 591 County Route 18, the address in the Register record; the Register list point falls on a wooded road. On the aerial the point is on a small building in an open field ringed by woods, with no farm cluster plainly shown, so the pin marks the area only.',
 'cypress-cemetery-old-saybrook':'Between the ArcGIS point for 100 College Street and the HMdb position of the Yale College Site marker beside the cemetery; on the 2023 Connecticut aerial the pin is on the drive among the rows of stones.',
 'harbour-grace-railway-station':'ArcGIS street-address point for 42 Military Road. On the aerial it is beside the old rail line where it meets the roads; the building is small and not clearly picked out.',
 'cardozo-central-high-school-dc':'Wikipedia coordinate for the school at 13th and Clifton Streets NW.',
 'smithfield-united-church-pittsburgh':'ArcGIS address point for 620 Smithfield Street.',
 'sacred-heart-church-new-haven':'ArcGIS street-address point for 198 Columbus Avenue fell on a parking lot; moved 36 m east onto the large grey-roofed building beside it on the 2023 Connecticut aerial, taken to be the church. Not confirmed with a picture of the building.',
}
