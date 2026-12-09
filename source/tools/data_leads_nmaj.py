# December 9, 2026: a "leads" session (PROMPTS.md job 3) from the queue (tools/leadq.py), sixteen leads handed out.
# Sources read: National Register records and nomination forms (form.py), Wikipedia read as raw text, the Encyclopedia of
# Arkansas, the Ann Arbor Observer's museum guide, The Mining Journal (Marquette), Ransom County's own site for its hours.
# Pins are Register or Wikipedia points, each looked at on the aerial (see PIN_NOTES).
from data_b import N
from data_ma import W

BATCH={'key':'leads_nmaj','label':'Leads: Douglas border station, Ransom County Courthouse and Lisbon hotel, two Ann Arbor Greek Revival houses and the St. Joe depot','added':'2026-12-09 11:04'}

def NR(ref,label):
    return ['National Register record: '+label+' ('+ref+')','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]

PLACES=[
N('us-inspection-station-douglas-az','U.S. Inspection Station (Raul Hector Castro Port of Entry)','Douglas','az','civic','standing',31.33468,-109.56037,'site','view','drive','','1932–1933',
  'The border station on the Pan American Highway, at the line between Douglas and Agua Prieta, Sonora. Money for it was voted in 1928; ground was broken on August 30, 1932 and the customs and immigration services moved in on June 1, 1933, with an open house on June 4. The Treasury\'s Supervising Architects Louis A. Simon and James A. Wetmore are named on its Register form, and McKee Construction of El Paso and Los Angeles built it. The General Services Administration renovated and enlarged the crossing in 1993, and in 2015 it was renamed for Arizona governor Raúl Héctor Castro. On the National Register since 2014.',
  look='A Spanish Colonial Revival main building of brick covered in stucco, with terra cotta trim and a tile roof, two connected annexes (the old public health unit and inspection shed) and a small garage of 1933 to the north; the big carport, head house and truck dock are from the 1990s. Interior not checked.',
  accn='A working federal port of entry run by U.S. Customs and Border Protection, fenced on the north and east: look from the public side on the Pan American Highway and First Street, and do not photograph inspection work. Parking was not checked; leave the crossing lanes clear. The crossing itself is open around the clock (Wikipedia).',
  links=[W('Douglas, Arizona Port of Entry'),NR('14000242','U.S. Inspection Station--Douglas, Arizona'),['National Register nomination form (PDF)','https://npgallery.nps.gov/GetAsset/e7ce6bd0-779b-4f8f-b3c7-2b2c94085316']],
  brick='no',arch='Louis A. Simon; James A. Wetmore',builder='McKee Construction',
  archw='National Register form (2014): architects "James A. Wetmore, Louis A. Simon", builder "McKee Construction" of El Paso and Los Angeles'),

N('ransom-county-courthouse-lisbon-nd','Ransom County Courthouse','Lisbon','nd','civic','standing',46.44222,-97.68444,'exact','open','walk','','1937–1938',
  'Lisbon had been the county seat for fifty years when people in the north of the county pressed to move it to Enderlin; bond issues for a new courthouse failed twice in 1935, and a third vote in 1937 carried it, with WPA money. Minot architect Ira Rush designed it, one of several Art Deco courthouses he drew for North Dakota, and its Register form calls it the only example of the style in the southeast of the state. The local paper reported the cornerstone laying in August 1938 and the contractor handing it over in November 1938. On the National Register since 1985.',
  look='Three storeys of Bedford stone on a granite base under a flat roof, five bays across, with fluted pilasters, lined spandrels and a patterned lintel framing the entrance, and RANSOM COUNTY COURT HOUSE on the frieze; a stone memorial stands in front. Inside, by the form: terrazzo floors, marble wainscot on the stairs and corridors, and a courtroom whose panelling and hanging lights carry on the Deco lines.',
  accn='Ransom County\'s courthouse, still in use as its offices (the county\'s own site gives the hours). Street parking in town; parking was not checked on the ground.',
  hours='Monday to Friday 8 a.m. to 4:30 p.m.',
  links=[W('Ransom County Courthouse'),NR('85002988','Ransom County Courthouse'),['National Register nomination form (PDF)','https://npgallery.nps.gov/GetAsset/ec2caef6-463e-46bd-9774-906d37595832'],['Ransom County: courthouse hours','https://ransomcountynd.net/']],
  brick='no',arch='Ira Rush',
  archw='National Register record and form (1985): "Architect: Ira Rush", contractor unknown'),

N('bradford-hotel-lisbon-nd','Bradford Hotel (Lisbon Hotel)','Lisbon','nd','hotel','standing',46.44278,-97.68222,'site','view','walk','','1909',
  'A three-storey hotel half a block west of Main Street, built in 1909 for about $25,000 by the Northwestern Mutual Investment Company of Fargo and named for its first keeper, E. M. Bradford. The plans gave forty rooms with bath upstairs and a lobby, dining room and kitchen below, with a barber shop and a sample room for travelling salesmen in the basement. The dining room and barber shop had closed by the early 1930s; A. E. Carter bought it in 1937 and made part of it his family\'s flat, and later owners turned rooms into apartments. In 1987, when it was listed on the National Register, it was apartments.',
  look='A T-shaped brick building of three storeys over a raised basement, symmetrical, with a centred door under a fanlight and between sidelights, a flat roof behind a parapet with a small corbel, and iron spindle rails round the basement window wells (Register form, 1987). Whether it still stands and its present use were not checked beyond the aerial. Interior not checked.',
  accn='Private (apartments in 1987): look from Fourth Avenue West. Street parking.',
  links=[W('Bradford Hotel (Lisbon, North Dakota)'),NR('87001766','Bradford Hotel'),['National Register nomination form (PDF)','https://npgallery.nps.gov/GetAsset/2f976220-0af9-4514-b6ea-fe3624b6de3a']],
  conf='mixed',brick='?',apart='lisbon-opera-house: the opera house is another building on Main Street; the hotel is half a block west of it'),

N('judge-robert-s-wilson-house-ann-arbor','Judge Robert S. Wilson House (Wilson-Wahr House)','Ann Arbor','mi','landmark','standing',42.28194,-83.74361,'exact','view','walk','','c. 1835–1850',
  'A Greek Revival house at 126 North Division Street. Robert S. Wilson, a lawyer who came from New York in 1835 and served a year as Washtenaw County probate judge, had it built about 1839 and sold it in 1850 to John H. Welles, who is thought to have added the rear wing; Wikipedia gives the likely order as the middle section in 1835, the temple front in 1843 and the kitchen and servants\' wing in 1850. George and Emma Wahr bought it at a tax sale in 1893, let it to sororities and fraternities for some twenty years and then lived in it; the family kept it until 2002. On the National Register since 1972.',
  look='A two-storey temple-fronted house of brick finished in stucco on a stone foundation, with a full-width portico of four fluted Ionic columns rising through both storeys (Fiske Kimball likened them to the Temple of the Wingless Victory at Athens), matching pilasters round the door and shuttered windows.',
  accn='A private house: look from North Division Street only. Street parking in town.',
  links=[W('Judge Robert S. Wilson House'),NR('72000663','Judge Robert S. Wilson House')],
  brick='no'),

N('kempf-house-museum-ann-arbor','Kempf House Museum (Henry Bennett House)','Ann Arbor','mi','landmark','standing',42.27889,-83.74444,'exact','open','walk','','1853',
  'A Greek Revival house at 312 South Division Street, built about 1853 for Henry DeWitt Bennett, Ann Arbor\'s postmaster through most of the 1850s. Reuben and Pauline Kempf, both musicians, bought it (in 1890 by Wikipedia, while the Ann Arbor Observer has the family there from 1888) and made it a centre of the town\'s music, receiving Paderewski, Victor Herbert and Ernestine Schumann-Heink; they lived there until their deaths in 1945 and 1953. The city acquired it after 1969 and made it a museum. On the National Register since 1973.',
  look='A frame, one-and-a-half-storey temple-style house on a brick foundation, with four massive squared Doric columns, three small frieze windows and a pediment across the front. Inside: Victorian furniture, the Kempfs\' belongings including Ann Arbor\'s first concert grand piano, an 1877 Steinway, and the music studio restored as it was when they taught.',
  accn='A city-owned house run as a museum by a volunteer board (Ann Arbor Observer guide): open houses on some Sundays, guided tours by appointment with a few days\' notice, and lectures in spring and autumn. The museum\'s own site could not be opened when this was written. Street parking downtown.',
  hours='?',
  links=[W('Kempf House Museum'),NR('73000959','Henry Bennett House'),['Ann Arbor Observer: Kempf House Museum','https://annarborobserver.com/guide/kempf-house-museum/']],
  conf='mixed',brick='?'),

N('st-joe-mna-depot-ar','St. Joe Missouri and North Arkansas Railroad Depot','St. Joe','ar','rail','standing',36.02972,-92.80250,'exact','open','drive','','c. 1912',
  'The depot of the Missouri and North Arkansas Railroad in St. Joe, a town incorporated in 1902 when the railroad came. The National Register form and Wikipedia date it to about 1912; the Encyclopedia of Arkansas calls it the 1902 depot. It closed when the railroad ended service in 1946, and the form calls it the best surviving wood-frame depot of the line in Arkansas and the only depot in Searcy County on its original spot. A local group restored it from June 2009; it opened as a museum in May 2011, with a grand opening on June 28, 2011.',
  look='A one-storey weatherboarded depot under a gable-on-hip roof with broad eaves and simple stick trim, and a telegrapher\'s bay of three two-over-two windows on the old track side; rolling wooden freight doors at the east end and on the south. The two red brick chimneys had been taken down by 1993. A marker stands on the grounds.',
  accn='A museum run by local volunteers on the south side of U.S. 65 in the middle of St. Joe, with parking in front of the depot. The Encyclopedia of Arkansas gives weekday and Saturday-morning hours and says volunteers will open it at other times on request; those were not checked with the museum.',
  hours='?',
  links=[W('St. Joe station'),NR('93000988','St. Joe Missouri and North Arkansas Railroad Depot'),['Encyclopedia of Arkansas: St. Joe Historical Missouri and North Arkansas Depot and Museum','https://encyclopediaofarkansas.net/entries/st-joe-historical-missouri-and-north-arkansas-depot-and-museum-3736/']],
  conf='mixed',brick='no',bcol='none',apart='henley-hotel-st-joe: the hotel was built across from the depot and is a separate building'),
]

PIN_NOTES={
 'us-inspection-station-douglas-az':'Wikipedia\'s point for the port of entry; on the aerial it falls on the long roofs of the inspection buildings at the crossing, where the 1933 building cannot be told from the 1990s additions, so the pin marks the site.',
 'ransom-county-courthouse-lisbon-nd':'Wikipedia\'s point for the courthouse; on the aerial it sits on a large flat-roofed building on its own block.',
 'bradford-hotel-lisbon-nd':'The Register list point given by Wikipedia; on the aerial a large flat-roofed building stands there, half a block west of Main Street, which fits the hotel, but it could not be told for certain from above.',
 'judge-robert-s-wilson-house-ann-arbor':'Wikipedia\'s point for 126 North Division Street; on the aerial the house is mostly under trees beside the street.',
 'kempf-house-museum-ann-arbor':'Wikipedia\'s point for 312 South Division Street; on the aerial a house among trees on the street.',
 'st-joe-mna-depot-ar':'Wikipedia\'s point for the depot; on the aerial a long building with a hipped roof stands at the pin, on the south side of the highway.',
}
