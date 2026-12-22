# December 22, 2026: leads job (PROMPTS.md job 3), sixteen leads from tools/leadq.py, settled one by one.
# What came of each lead is in tools/lead_bwms.py. Every fact below comes from a source opened in this session:
# Wikipedia read as raw text, National Register records and forms (tools/form.py), the state's copy of a nomination,
# the managing bodies' own pages, and the other pages named in each place's links.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
NR='https://npgallery.nps.gov/AssetDetail/NRIS/%s'

BATCH={'key':'leads_bbjo','label':'Leads: Brunckow\'s Cabin, a Seward telegraph office, Jasper, and a Heinz settlement house','added':'2026-12-22 17:56'}

PLACES=[
N('brunckows-cabin-az','Brunckow\'s Cabin','Cochise County, Arizona','az','industry','ruins',31.63857,-110.15753,'area','public','walk','','1858–1880s',
  'Frederick Brunckow, a German-trained mining engineer, opened his San Pedro Silver Mine here about eight miles south-west of where Tombstone would stand, and in 1858 built a store and a small adobe cabin with a tin roof and a fireplace. In July 1860 he and two of his men were murdered and the store looted; the soldiers from Fort Buchanan buried them at the cabin. In 1874 the first US Marshal of Arizona Territory, Milton Duffield, was shot dead at the door in a quarrel over the claim, and in 1877 Ed Schieffelin camped here while prospecting the outcrops that led him to Tombstone. Wikipedia calls it the bloodiest cabin in Arizona history: at least twenty-one people died here between 1860 and 1890, and many are buried on the spot.',
  'Wikipedia says little is left beyond foundations and short stretches of adobe wall, and a few unmarked graves; theft, vandalism and erosion have done much damage. Not checked on the ground. Leave the graves and the walls as you find them.',
  'The bloodiest cabin in Arizona.',
  'On the San Pedro Riparian National Conservation Area (the federal public-land map puts the pin there), managed by the Bureau of Land Management, whose page says day use throughout the area is free and needs no permit; overnight camping needs one. OpenStreetMap puts the cabin about 0.9 km (just over half a mile) east of Charleston Road, with the conservation area\'s land between; no BLM page read names a trail or parking for it, so pull well off the road where it is safe and walk in. Desert heat and no water: carry your own.',
  [W('Brunckow\'s Cabin'),L('BLM: San Pedro Riparian National Conservation Area','https://www.blm.gov/visit/san-pedro'),L('OpenStreetMap: Brunckow\'s Cabin','https://www.openstreetmap.org/search?query=Brunckow%27s%20Cabin')],
  conf='mixed',th=None,thn=None,brick='no',bcol='none'),
N('government-cable-office-seward','Government Cable Office','Seward','ak','gov','standing',60.10165,-149.43703,'site','view','drive','','1905',
  'Built in 1905 by the US Army Signal Corps as Seward\'s office on the Washington–Alaska Military Cable and Telegraph System, when submarine cable was run on from Valdez that summer. The first message over it went to the president of the Alaska Central Railway in Chicago, and the Seward Daily Gateway began printing the previous day\'s news from the States. Soldiers ran it: the public sent and received messages in the front room, the operator worked in the middle of the ground floor, and the staff lived upstairs. Service ended when an earthquake cut the line in 1934 and it was not replaced, radio having taken over. The government kept the building until 1961; it was listed on the National Register in 1980.',
  'A two-storey building at 218 Sixth Avenue (address from the Register record). An early photograph in the Wikipedia article shows a clapboarded wooden building with a porch and a steep front gable. Wikipedia says it has been a private house and rented apartments since 1961. Interior not open; how it looks today not checked.',
  '',
  'A private home on a town street: look from the pavement only. Street parking; no lot was looked for.',
  [W('Government Cable Office'),L('National Register record (Park Service)',NR%'80004574')],
  th=None,thn=None,brick='?',arch='US Army Signal Corps',archw='National Register record: architect "US Army Signal Corps"; Wikipedia: constructed in 1905 by the U.S. Army Signal Corps'),
N('jasper-commercial-district-ar','Jasper courthouse square','Jasper, Arkansas','ar','town','standing',36.00806,-93.18694,'site','public','walk','','1873–1955',
  'The county seat of Newton County, in the valley of the Little Buffalo River among the Ozark Mountains. Its commercial centre, the 26 buildings round the courthouse square and the streets off it, was put up between the 1870s and about 1950, and nearly all of it is built of native stone, quarried nearby or gathered from the bed of the Little Buffalo. Five buildings are the work of Gould Jones, a local blacksmith and mason known for setting brick among his stone. The district was listed on the National Register in 2010, the courthouse on its own in 1994.',
  'From the square: the Newton County Courthouse, built by the WPA in 1939 of granite and limestone, H-shaped, with a plaque reading "U.S.A./1939/W.P.A." and an elk statue of 2017 on its lawn; the Brasel Mercantile Store of 1873 (now part of the Ozark Café), the oldest building in the district; the B. F. Ruble Building of 1894 at 101 W. Church Street, built of cut granite for the Newton County Bank, with a plaque "B.F. Ruble, 1894", and its 1903 neighbour with another plaque; the 1905 Phillips General Store and post office at 207–209 N. Stone Street; and Gould Jones\'s stone and multicoloured-brick fronts of 1920 at 202–206 N. Spring Street. The 1903 granite jail at 300 N. Spring Street has its own entry. Shops and cafés keep their own hours; the rest is seen from the street.',
  '',
  'Public streets round the courthouse square; small mapped parking lots on North Spring and East Church streets beside the square.',
  [W('Jasper Commercial Historic District'),W('Newton County Courthouse (Arkansas)'),L('National Register nomination, Jasper Commercial Historic District (Arkansas Heritage)','https://www.arkansasheritage.com/docs/default-source/national-registry/NW0190-pdf')],
  th=[36.00816,-93.18669],thn='Lot on North Spring Street, on the square',brick='?'),
N('sarah-heinz-house-pittsburgh','Sarah Heinz House','Pittsburgh','paw','civic','standing',40.45496,-79.99280,'site','view','walk','','1914–1915',
  'A settlement house built in 1914 by H. J. Heinz in memory of his wife, Sarah Young Heinz, beside the Heinz works on the North Side, and formally opened on June 6, 1915. The work had begun in 1901 when his son Howard started a boys\' club in three rooms of a tenement on Progress Street; it grew into the Covode House, and girls\' clubs followed. The new building had a swimming pool, a gymnasium, game and club rooms, a roof garden used for basketball, a city milk station and a maternity dispensary. It was run and paid for by the Heinz family.',
  'The Sarah Heinz House Association still runs youth programmes from One Heinz Street, at Heinz and Ohio streets, as it has for more than a hundred years (its own page). A photograph of August 2026 on Wikimedia Commons shows it standing: three storeys of dark red brick with pale stone bands, a carved seal over the arched centre doorway and a stone balustrade along the roof. A youth club, not open to drop-in visitors: interior not checked.',
  '',
  'A working youth centre on a city street: look from the pavement. Street parking; no lot was looked for.',
  [W('Sarah Heinz House'),L('Sarah Heinz House Association','https://www.sarahheinzhouse.org/'),L('Photograph, August 2026 (Wikimedia Commons)','https://commons.wikimedia.org/wiki/File:Sarah_Heinz_House,_East_Allegheny,_2026-08-18.jpg')],
  th=None,thn=None,brick='yes',bcol='red'),
]

PIN_NOTES={
 'brunckows-cabin-az':'OpenStreetMap\'s point for Brunckow\'s Cabin (Wikipedia gives no coordinate). On the aerial the pin is on a low rise beside a dry wash; the walls could not be made out, so it marks the area only.',
 'government-cable-office-seward':'Address lookup of 218 6th Avenue, the address in the National Register record. On the aerial it falls on the street in front of a row of houses; which house is number 218 could not be told, so the pin marks the spot to look from.',
 'jasper-commercial-district-ar':'Wikipedia\'s coordinate for the Newton County Courthouse, at the heart of the square.',
 'sarah-heinz-house-pittsburgh':'Address lookup of 1 Heinz Street, the address the association gives; on the aerial it falls on a large building between the expressway ramps and the railway, about 35 m from Wikipedia\'s point.',
}
