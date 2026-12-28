# December 28, 2026: a leads run. Three stone mills at Cedarburg, Wisconsin, and a mill village store in Huntsville, Alabama.
# Sources: National Register nominations, historical markers, the state inventory, the managers' own pages and Wikipedia.
# Pins looked at on aerial pictures; nothing checked on the ground.
from data_b import N
from data_ma import W          # W('Article title') makes a Wikipedia link; give it the title as it is written
def L(t,u): return [t,u]       # L('Whose page: what it is','https://...') makes any other link
BATCH={'key':'ozaukee_wi_jszm','label':'Leads: Cedarburg mills and a Huntsville store','added':'2026-12-28 18:08'}      # added is UTC, from the clock. Before publishing:  python3 tools/new_batch.py --now data_ozaukee_wi_jszm
PLACES=[
N('cedarburg-mill','Cedarburg Mill','Cedarburg','wi',
  'mill','standing',43.29667,-87.98611,'site',
  'view','drive','','1855',
  'Frederick Hilgen and William Schroeder put up this five-story stone gristmill on Cedar Creek in 1855, replacing a log or wooden mill of 1844. It cost $22,000 and could grind 120 barrels of flour a day. It was later converted to electric power and used by a feed and supply company.',
  'A five-story main block of rough-cut grey limestone with a four-story wing, arched window openings and raised monitor roofs; the walls of the lower level are 32 inches thick. The 1973 survey noted a cement-block addition at the back and a few windows closed with block. Interior not checked.',
  'A tall stone mill still standing over its creek, among the few of its kind left in southern Wisconsin in 1973.',
  'Private. A feed and supply store has worked from the mill; whether it is open now, and when, was not checked. Look from Columbia Road.',
  [W('Cedarburg Mill'),L('National Register nomination (1973)','https://npgallery.nps.gov/GetAsset/acdddb13-cbe3-4064-a13a-02a7a0f278f6'),L('Historical marker: Cedarburg Mill (HMdb)','https://www.hmdb.org/m.asp?m=37085'),L('Washington House Inn: Cedarburg Grist Mill','https://www.washingtonhouseinn.com/cedarburg-grist-mill/')],
  stars=3,brick='no',bcol='none',arch='Burchard Weber',archw="Wikipedia's article and the Washington House Inn's page: Burchard Weber designed and built it. The National Register record lists the owners, Hilgen and Schroeder."),
N('concordia-mill-hamilton','Concordia Mill','Hamilton, Town of Cedarburg','wi',
  'mill','standing',43.2848,-87.97037,'exact',
  'view','drive','','1853',
  'Edward H. Janssen built this limestone gristmill in 1853; the marker says with his brother Theodore and a Mr. Gaitsch. It stood unused for many years and was made into a distillery during the Second World War. In 1973 it was a private warehouse.',
  'Four stories of grey and buff limestone rubble with large tooled stone corner blocks, stone lintels and sills, and a gambrel roof. A later two-story cement-block wing stands at one corner. The dam is gone. Interior not checked.',
  'A roadside stone mill that the 1973 survey found in exceptionally good condition.',
  'Private. Look from Green Bay Road. What the building is used for now was not checked.',
  [W('Concordia Mill'),L('National Register nomination (1973)','https://npgallery.nps.gov/GetAsset/67f6bbe0-b01b-4ed6-8c31-cadbcf44c480'),L('Historical marker: Concordia Mill (HMdb)','https://www.hmdb.org/m.asp?m=32802')],
  stars=3,brick='no',bcol='none'),
N('hilgen-wittenberg-woolen-mill-cedarburg','Hilgen and Wittenberg Woolen Mill (Cedar Creek Settlement)','Cedarburg','wi',
  'mill','standing',43.30119,-87.98889,'site',
  'open','walk','','1864–1968',
  'Frederick Hilgen, Dietrich Wittenberg and Joseph Trottman built this woolen mill in 1864 (one account says it was completed in 1865), when the Civil War cut off cotton. Steam power came in 1896 and a third story in 1907. It closed in 1968 (the state inventory quotes 1969), was nearly torn down for a gas station, and was bought in 1972 for a winery. It is now Cedar Creek Settlement.',
  'A group of blue-grey limestone buildings by the creek, with the old office and store on the corner, warehouses, the boiler and engine houses and, across Bridge Road, the dye house. Original floors and windows were kept in the conversion. Shops, a winery and places to eat fill it now.',
  'A whole 1860s mill complex you can walk into.',
  'Privately owned shops and restaurants, open to the public, with a free lot beside the buildings. The main building is not wheelchair accessible. Hours are from the Settlement\'s own page.',
  [W('Hilgen and Wittenberg Woolen Mill'),L('National Register nomination (1978)','https://npgallery.nps.gov/GetAsset/f2467651-84fc-4830-b851-35d856e68e9d'),L('Wisconsin Historical Society: inventory record','https://wisconsinhistory.org/Records/Property/HI13280'),L('Cedar Creek Settlement: questions and hours','https://www.cedarcreeksettlement.com/faqs-contact')],
  stars=3,brick='some',bcol='mixed',hours='Shops Mon–Sat 10–5, Sun 11–5; single shops may differ.'),
N('jc-brown-store-huntsville','J. C. Brown General Merchandise','Huntsville, Alabama','al',
  'shop','standing',34.71552,-86.60937,'exact',
  'view','drive','','c. 1925',
  'J. C. Brown opened a general store here in the West Huntsville mill village; Lowe Mill\'s history page dates it to 1898, the National Register nomination to about 1882. The first store, across the road, burned in the early 1920s, and Brown moved to this side. The present building dates from about 1925 and served the village until the 1990s; the store closed in 1995.',
  'A one-story brown brick commercial block in three units with a stepped parapet. In the 2011 nomination the storefront windows were boarded. It was still standing on an aerial picture of January 2026. Interior not checked.',
  'The mill village store, where workers bought shoes, got haircuts and collected their mail at the earlier building.',
  'Private. Look from Triana Boulevard. What the building is used for now was not found.',
  [L('National Register nomination: Lowe Mill and Mill Village (2011)','https://npgallery.nps.gov/GetAsset/44024394-e6cb-4ba8-8af4-978de172dfdb'),L('Lowe Mill: history','https://lowemill.art/?p=15964')],
  stars=2,brick='no',bcol='dark'),
]
PIN_NOTES={
'cedarburg-mill':'Wikipedia\'s position. The aerial of March 2024 shows the mill building standing beside Cedar Creek there.',
'concordia-mill-hamilton':'Wikipedia\'s position, on the gambrel-roofed building beside the road on the aerial of March 2024.',
'hilgen-wittenberg-woolen-mill-cedarburg':'Wikipedia\'s position, on the main mill roof on the aerial of March 2024.',
'jc-brown-store-huntsville':'The street address point; the aerial of January 2026 shows the flat-roofed store at the corner.',
}
