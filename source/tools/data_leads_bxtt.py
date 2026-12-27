# December 26, 2026: a scheduled leads run, six leads from the queue. Sources are linked on each entry.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_bxtt','label':'From the leads queue: a Perry porch, a Tazewell bank and a Crowsnest coal mine','added':'2026-12-27 02:00'}
NOM=L('Virginia Department of Historic Resources: Tazewell Historic District, National Register nomination (2001)','https://dhr.virginia.gov/VLR_to_transfer/PDFNoms/158-0005_Tazewell%20HD_2001_Final_Nomination.pdf')
DHR=L('Virginia Department of Historic Resources: Tazewell Historic District','https://www.dhr.virginia.gov/historic-registers/158-0005/')
PLACES=[
N('barna-roup-house-perry-bxtt','Barna C. Roup House','Perry','wny','house','standing',42.717436,-78.000961,'exact','view','drive','','1898',
  'Barna C. Roup, a Perry lawyer and the village\'s first police justice, bought the lots in 1896 and had J. Mills Platt, a Rochester architect, design this Queen Anne house. Digging began in September 1897, and the family had moved in by 1898. A doctor, W. H. Miller, bought it in 1927, finished the attic and made exam rooms at the back. The 2015 National Register form found the house in poor condition but with much of its original material. Wikipedia says a company that bought it out of foreclosure renovated it in 2016 and offered it for sale that August. How it stands today was not checked.',
  'A porch wrapping the front and one side, with a round corner under a pointed turret roof, columns set in pairs and threes, a small balcony above and painted shingles in the gables. The 2015 form lists stained glass by the front door and in the parlor.',
  'A turreted porch built to look down on Main Street.',
  'A private house at 38 Borden Avenue, just east of Main Street across Silver Creek. Look from the sidewalk and stay off the property.',
  [L('National Register of Historic Places form: Barna C. Roup House','https://npgallery.nps.gov/GetAsset/580cdf4b-12d8-4595-a6fd-153a17702e2a'),L('National Register record: Roup, Barna C., House','https://npgallery.nps.gov/AssetDetail/NRIS/15000519'),W('Barna C. Roup House')],
  brick='no',bcol='none',arch='J. Mills Platt',archw='National Register form: the Roups commissioned the architect J. Mills Platt of Rochester',stars=2),
N('bank-of-clinch-valley-tazewell-bxtt','Bank of Clinch Valley building','Tazewell','va','bank','standing',37.115775,-81.520097,'site','view','drive','','1900–1904',
  'A bank building of about 1900, remodeled in 1904. The survey behind Tazewell\'s National Register district calls it one of the most important examples of late 19th-century commercial architecture in the county. An earlier and plainer one, the Clinch Valley Bank of 1889, a narrow brick building at 211 East Main Street, is in the same district.',
  'A two-story Romanesque front of rough-cut stone over brick: arches along the first floor, round-headed windows above and a steep gable at the top. The 2001 inventory notes grillwork and a wood storefront.',
  'A stone Romanesque bank by the courthouse lawn.',
  'On West Main Street, just east of the courthouse lawn. Look from the sidewalk. What the building is used for now was not checked.',
  [NOM,DHR],
  brick='?',stars=3),
N('greenhill-mine-blairmore-bxtt','Greenhill Mine complex','Blairmore','ab','mine','ruins',49.615357,-114.445047,'area','view','drive','','1913–1957',
  'West Canadian Collieries opened the Greenhill Mine in 1913, and it became the mainstay of Blairmore. Output peaked in 1946, at 759,000 tons, and the mine closed on April 30, 1957. The province designated the complex in the late 1970s or early 1980s. The National Trust for Canada later wrote that it had badly deteriorated since, with vandals lighting fires and using the buildings for paintball in spite of the heritage plaques.',
  'On the satellite picture, long pale and red roofs among the spruce beside the highway. Wikipedia places the tipple on the side of Bluff Mountain and calls it a historic site. What can be seen from the road was not checked.',
  'The coal plant that carried Blairmore for over forty years.',
  'Just north-west of Blairmore, beside the Crowsnest Highway. The National Trust says the complex is owned by the Province of Alberta and protected by law. No page read says the public may go in, so look from outside; permission and safety were not checked.',
  [W('Greenhill mine'),L('National Trust for Canada: Crowsnest Pass mining complexes','https://nationaltrustcanada.ca/nt-endangered-places/crowsnest-pass-mining-complexes-and-colemans-historic-downtown')],
  brick='?',stars=3),
]
PIN_NOTES={
 'barna-roup-house-perry-bxtt':'On the roof of the first house on the south side of Borden Avenue east of the creek, matched from the form\'s description on the aerial picture.',
 'bank-of-clinch-valley-tazewell-bxtt':'Matched from the district\'s sketch map (building 54) to the roof just east of the courthouse lawn, at the side street.',
 'greenhill-mine-blairmore-bxtt':'On a long pale roof among the mine buildings beside the highway. Which building is which was not checked.',
}
