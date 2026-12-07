# December 7, 2026: leads session (queue). Three leads that stood up as places: the Union Pacific water
# tower at West Yellowstone, Bethel Methodist Protestant Church at Andrewsville, Delaware, and the ghost
# town of Ancho, New Mexico.
from data_b import N
from data_ma import W

BATCH={'key':'leads_xsea','label':'Leads: West Yellowstone, Andrewsville, Ancho','added':'2026-12-07 15:51'}

PLACES=[
N('union-pacific-water-tower-west-yellowstone','Union Pacific Water Tower','West Yellowstone','mt','rail','standing',44.658333,-111.101667,'area','view','walk','stations','1910',
  'The Union Pacific built a steel water tank in 1910 at the end of its Oregon Short Line branch, which had reached the west edge of Yellowstone in 1907 and gave rise to the town. The tank held 65,000 gallons, measured 24 feet across and 20 feet high, and stood on a 50-foot tower; a pump house beside it drew from a well drilled in 1911 and fed a water column for the locomotives. It is one of the railroad buildings of 1910 to 1915 in the town\'s railroad terminus historic district, and it still stands.',
  look='The steel tank on its tall frame, with the small pump house beside it, whose outside was altered in the 1920s to match the other railroad buildings. The depot and dining lodge, now the Museum of the Yellowstone, are in the same district. Interior not checked.',
  accn='In the West Yellowstone Oregon Shortline Terminus Historic District, near the depot. Who owns the tower was not checked; look from the street. The pin marks the historic district, not the tower itself, which could not be picked out on the aerial.',
  links=[W('West Yellowstone Oregon Shortline Terminus Historic District'),['Destination Yellowstone: Historic District Industrial Buildings','https://destinationyellowstone.com/historic-district-industrial-buildings/'],['Museum of the Yellowstone: Historic District','https://museumoftheyellowstone.org/historic-district']],
  conf='', brick='no', bcol='none', hours=''),
N('bethel-methodist-protestant-church-andrewsville','Bethel Methodist Protestant Church','Andrewsville','de','worship','standing',38.86149,-75.63509,'area','view','drive','','1871, 1905',
  'A small country church built in 1871 where Andrewsville Road meets Todds Chapel and Prospect Church Roads, west of Harrington. It is a one-storey frame building of three by four bays under a gable roof, about 30 by 40 feet, with Gothic touches; the inside was redone in 1905. A cemetery beside it holds only one or two gravestones. It was listed on the National Register in 1998.',
  look='The gabled frame church and its small graveyard at the crossroads. Whether it still holds services, and the interior, were not checked.',
  accn='At the junction of Delaware routes 61, 114 and 304. Ownership and services were not checked; look from the road.',
  links=[W('Bethel Methodist Protestant Church'),['National Register record 98001093','https://npgallery.nps.gov/AssetDetail/NRIS/98001093']],
  conf='', brick='?', hours=''),
N('ancho-nm','Ancho','Ancho','nm','town','ruins',33.9372,-105.7412,'area','view','drive','','1901–1959',
  'A railroad and ranching hamlet that grew round a brick plant using the local fire clay. Sources differ on its start: Wikipedia and New Mexico Tourism say the railway came in 1901 and the plant followed; Legends of America says Bosque founded the plant in 1905, the year the depot was built. Its bricks and plaster went to San Francisco after the 1906 earthquake. Legends of America says Phelps Dodge bought the plant in 1917 and built a 16-kiln works; Wikipedia says it closed in 1921, and it was dismantled after a sale in 1937. The depot closed in 1959 and in 1963 became a museum called "My House of Old Things"; the post office shut in 1969.',
  look='A scatter of buildings in the desert: the brick school of 1930, which Legends of America says still stands and bears a sign that it may be used as a church, the old depot and several abandoned houses. Wikipedia and New Mexico Tourism say residents restored the school and the station. Nothing of the brick plant is said to remain.',
  accn='About two miles east of U.S. 54, north of Carrizozo. Wikipedia and New Mexico Tourism say most of the land and buildings are private and not open to the public; look from the road only.',
  links=[W('Ancho, New Mexico'),['New Mexico Tourism: Ancho','https://www.newmexico.org/places-to-visit/ghost-towns/ancho/'],['Legends of America: Ancho','https://www.legendsofamerica.com/nm-ancho/']],
  conf='mixed', brick='?', hours=''),
]

PIN_NOTES={
 'union-pacific-water-tower-west-yellowstone':'The Wikipedia coordinate for the historic district; the tower itself could not be picked out on the aerial, so the pin marks the area.',
 'bethel-methodist-protestant-church-andrewsville':'The Wikipedia coordinate fell in a wood lot; the pin was moved to the three-way road junction about 285 m to the south-east, where the National Register record places the church. Several buildings stand there and the church could not be told among them on the aerial, so the pin marks the area.',
 'ancho-nm':'The Wikipedia point for the hamlet; it marks the settlement, not one building.',
}
