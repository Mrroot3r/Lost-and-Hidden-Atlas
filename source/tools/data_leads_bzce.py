# December 9, 2026: leads from the queue (tools/leadq.py), a scheduled leads session. Five places that stood up:
# the Lippitt Mill at West Warwick, Rhode Island (1809-1810, under conversion to apartments); the Franklin Furnace
# district and the Mt. Pleasant Iron Works House in Franklin County, Pennsylvania; the Carillon Barracks on the Ottawa
# River in Quebec (closed since the 2019 flood); and the marker for the pottery kilns on Lot 38 in Old Salem.
# Every fact comes from the pages linked on each place, read when this was written. Pins: as each pin note says.
from data_b import N
from data_ma import W
from data_oldsalem import HM, OSFAQ, OSACC
def L(t,u): return [t,u]
BATCH={'key':'leads_bzce','label':'Leads: Lippitt Mill, Franklin Furnace, Carillon Barracks and more','added':'2026-12-09 02:58'}

PLACES=[
N('lippitt-mill-west-warwick','Lippitt Mill','West Warwick','riprov','industry','standing',41.71967,-71.52666,'site','view','drive','','1809–2010',
  'A cotton mill built in 1809 and 1810 for the Lippitt Manufacturing Company, among the oldest textile mills in Rhode Island (Wikipedia calls it the third oldest, after Slatersville and Slater Mill). It was designed as two storeys with a basement and attic and given a third storey while it was being built: a wood frame with shingled walls, a clerestory in the gable roof and a bell cupola over the Main Street door. The Knights, founders of Fruit of the Loom, bought it in 1889; from 1925 it was the Riverpoint Lace Works of the Hayes family. Wikipedia says the mill closed in 2010; the National Equity Fund gives 2012.',
  'The 1809 wooden mill on the slope down to the Pawtuxet River, with later additions to the south (a second mill of 1830, a boiler house, engine house and wheel house, and two brick towers of 1912 and 1917-1918, by the Register form of 1974). A conversion to apartments began in 2020, stopped, and was taken over by Marathon Development in 2024 at about 60 per cent complete, by the National Equity Fund; so expect a building site. Interior not checked.',
  'A wooden cotton mill from before the War of 1812.',
  'Private property under construction: see it from Main Street (Route 115) at Wakefield Street. No visitor access.',
  [W('Lippitt Mill'),L('National Register record 74000053','https://npgallery.nps.gov/AssetDetail/NRIS/74000053'),
   L('National Register nomination form (1974, PDF)','https://npgallery.nps.gov/GetAsset/2f58a4e1-add5-4dbb-822f-ba57aae8792c'),
   L('National Equity Fund: Lippitt Mill development','https://www.nationalequityfund.org/impact/developments/')],
  conf='mixed',th=None,thn=None,brick='?'),
N('franklin-furnace-st-thomas','Franklin Furnace','St. Thomas Township (Edenville)','pac','industry','ruins',39.95926,-77.82177,'area','view','drive','','1828–1882',
  'An iron furnace plantation in the hills of Franklin County. The furnace stack dates from 1828, about 30 feet square at the base and some 30 feet tall, and the furnace stopped full work in 1882. The historic district listed in 1991 takes in the stack, the manager\'s house and office, four workers\' houses and the ruins of a barn.',
  'The 1828 stone furnace stack and the small houses of the furnace hamlet along Circle Drive and Cinder Street. Where the stack stands within the hamlet and whether it can be seen from the road were not checked.',
  '',
  'The houses are private homes. Look from Circle Drive and Cinder Street, the public roads through the hamlet; nothing read says the stack is open to visitors.',
  [W('Franklin Furnace Historic District'),L('National Register record 91001136','https://npgallery.nps.gov/AssetDetail/NRIS/91001136')],
  conf='mixed',th=None,thn=None,brick='?'),
N('mt-pleasant-iron-works-house','Mt. Pleasant Iron Works House','Metal Township (near Fort Loudon)','pac','landmark','standing',39.96472,-77.89944,'area','view','drive','','c. 1800',
  'A long fieldstone house of about 1800, two storeys and nine bays wide, 43 by 25 feet, built on the Mt. Pleasant Iron Works property, which was set up in 1783. The Register names George Chambers. The furnace closed in 1834 and the forge in 1843; later in the century the Richmond Furnace opened on the same land. Also known as the Small House.',
  'The nine-bay stone house, about four miles north of Fort Loudon on Route 75. Which of the buildings at the pin is the house was not settled from the aerial. Interior not checked.',
  '',
  'A private house: look from Route 75 only.',
  [W('Mt. Pleasant Iron Works House'),L('National Register record 74001785','https://npgallery.nps.gov/AssetDetail/NRIS/74001785')],
  conf='mixed',th=None,thn=None,brick='no'),
N('carillon-barracks','Carillon Barracks','Saint-André-d\'Argenteuil (Carillon)','qc','fort','standing',45.5686,-74.3765,'area','view','drive','','1832–1837',
  'A two-storey stone building put up between 1832 and 1837 for Charles John Forbes, an officer of the British Army\'s quartermaster\'s office. It quartered troops while the Carillon Canal was dug and during the Rebellion of 1837, and was later a house and a hotel. From 1938 it held the museum of the Argenteuil historical society; it is a national historic site. Damaged by the Ottawa River floods of 2019, it has been closed since, and in 2025 the county, the municipality and the museum asked the federal government to keep it maintained.',
  'Two blocks back to back under one hipped roof, divided by a stone wall from cellar to attic: cut-stone fronts with quoins, a door with side lights and a Palladian window above it at each end, rough stone side walls, dormers and corner chimneys, on the main street with a view of the river. The Carillon Canal is next door.',
  'A British barracks of the 1830s, shut since the flood.',
  'Parks Canada says the site is closed to visitors; the Argenteuil museum\'s collection is shown at Christ Church in Saint-André-d\'Argenteuil instead. See the building from Principale Street. Parks Canada gives 44 route du Long-Sault for the site and the Canadian Register 50 Principale Street.',
  [L('Parks Canada: Carillon Barracks National Historic Site','https://parks.canada.ca/en/lhn-nhs/qc/carillon'),
   L('Canadian Register of Historic Places: Carillon Barracks','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=11123'),
   L('The Review (2025): concern for the future of the barracks','https://thereview.ca/2025/04/28/mrc-municipality-and-museum-concerned-federal-government-is-abandoning-carillon-barracks/')],
  conf='',th=None,thn=None,brick='no',apart='canal-de-carillon: the canal and its locks; this is the barracks building beside it'),
N('pottery-kilns-lot-38-salem','Pottery kilns on Lot 38','Winston-Salem (Old Salem)','nc','industry','marker',36.08988,-80.24237,'site','public','walk','','c. 1789–1821',
  'Lot 38 was first a storage lot of Salem\'s first master potter, Gottfried Aust. His former apprentice Rudolph Christ, master potter from 1789 to 1821, built the first kiln here to try new ways of firing, while the main pottery and its kiln stood across the street on Lots 48 and 49. Old Salem\'s marker says some of the town\'s most inventive pottery was fired here and that more digging on the lot is wanted.',
  'Old Salem\'s archaeology marker on South Main Street (at about 433 South Main). The marker names nothing above ground.',
  '',
  OSACC+'Old Salem\'s marker for Lot 38 stands on South Main Street, a public street of the district.',
  [HM(172145,'Pottery Kilns on Lot 38'),OSFAQ],conf='',th=None,thn=None,brick='?'),
]

PIN_NOTES={
 'lippitt-mill-west-warwick':'Address lookup for 825 Main Street; on the aerial of March 2026 the pin is on a large white-roofed building on the bank of the Pawtuxet, which fits the mill under its new roof, but the roof alone does not prove it, so the pin marks the site.',
 'franklin-furnace-st-thomas':'OpenStreetMap point for the hamlet of Franklin Furnace, on Circle Drive; the stack could not be picked out on the aerial, so the pin marks the hamlet.',
 'mt-pleasant-iron-works-house':'Wikipedia coordinate; the aerial shows a farm group beside Route 75 and the pin falls in the field east of it. Which building is the house was not settled.',
 'carillon-barracks':'Canadian Register list coordinate. On the satellite picture it falls among trees in the park beside the road, not on a building, and the barracks could not be picked out, so the pin marks the area only.',
 'pottery-kilns-lot-38-salem':'HMdb position of the Old Salem marker "Pottery Kilns on Lot 38" on South Main Street.',
}
