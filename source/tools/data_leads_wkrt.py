# December 9, 2026: leads from the queue (tools/leadq.py), settled by a scheduled leads session.
# Every fact below comes from the linked sources, opened when this was written: Wikipedia read as raw text, National
# Register records and forms from the Park Service, Historic Montana (the state's Register sign program) and the
# Blackfoot Valley Dispatch (Lincoln), the New York State Military Museum's armory page and survey sheet (Marcy Avenue),
# the Italian Catholic Federation's shrine page, the Burbank
# Historical Society and GCatholic (Burbank), and the George W. Adams Educational Center's FAQ (Prospect Place).
from data_b import N
from data_ma import W
BATCH={'key':'leads_wkrt','label':'Leads settled: a 1925 Florida land-boom fountain, an abolitionist mansion, a log hall, a Brooklyn armory and Mother Cabrini\'s chapel','added':'2026-12-09 19:05'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
FUL_FORM='https://npgallery.nps.gov/GetAsset/ac85ccfa-ea23-4f8e-acc5-0cae593d4d6a'
GWA_FAQ='https://www.gwacenter.org/faqhistorical'
HMT='https://historicmt.org/items/show/827'
BVD='https://www.blackfootvalleydispatch.com/story/2018/08/08/community/lincoln-village-keeps-community-hall-thriving/386.html?m=false'
DMNA='https://museum.dmna.ny.gov/armories-arsenals/brooklyn-armory-marcy-avenue-forty-seventh-regiment'
DMNA_PDF='https://museum.dmna.ny.gov/application/files/8915/4110/2543/Brooklyn_MarcyAve.pdf'
BS_ARM='https://www.brownstoner.com/brooklyn-life/walkabout-with-6'
ICF='https://www.icf.org/about/cabrini'
BHS='https://www.burbankhistoricalsoc.org/burbankstory/mother-frances-xavier-cabrini-and-her-lasting-legacy-in-burbank-california'
GC_SRB='https://gcatholic.org/churches/usa-11/20797'
PLACES=[
N('fulford-by-the-sea-entrance','Fulford-by-the-Sea Entrance (Fulford Monument)','North Miami Beach','fl','curio','standing',25.93472,-80.15417,'exact','public','drive','',
  '1924–1925',
  'A 32-foot fountain pavilion of four crossing triumphal arches under a mosaic-tiled dome, built in the middle of what was then Fulford Boulevard as the entrance to Fulford-by-the-Sea, a land-boom subdivision of 1925. It was meant to be the first of five such entrances, each costing $15,000; the hurricane of 1926 and the end of the boom stopped the other four. The fountain was dry from 1957 until the city restored it in 1987, and it is now on the city\'s logo. It was listed on the National Register in 2010.',
  'Cast stone scored to look like cut blocks, on a concrete base: composite pilasters, pediments with dentils, "FULFORD BY THE SEA" across the entablatures, four cast-stone unicorn busts round a dome of green and gold tile with a fleur-de-lis finial, and a working fountain falling down steps into a pool 30 feet across. The central finial of the fountain was gone by about 1960; brick crosswalks, plaques and new lights were added in 1987.',
  'The one entrance of five that a Florida boom town ever built.',
  'Owned by the City of North Miami Beach. It stands in a traffic circle at NE 172nd Street and NE 23rd Avenue, with crosswalks to it on all four sides; park on the nearby streets and cross at the crosswalks.',
  [W('Fulford-by-the-Sea Monument'),NR('10000937'),['National Register form (2010)',FUL_FORM]],
  brick='?',arch='Harry J. Beshgetoorian',builder='Florida Cities Finance Company',
  archw='National Register record and form: designed by Harry J. Beshgetoorian; the Florida Cities Finance Company began to erect it in 1924',
  stone='FULFORD BY THE SEA',stonew='National Register form (2010): the entablatures are inscribed "FULFORD BY THE SEA"'),
N('prospect-place-trinway','Prospect Place (George W. Adams mansion)','Trinway','oh','landmark','standing',40.13472,-82.01167,'site','open','drive','burned',
  '1856',
  'A 29-room mansion built in 1856 for George Willison Adams, an abolitionist, near Dresden; it is on the Ohio Underground Railroad Association\'s list of Underground Railroad sites. The first house on the foundation burned, in an arson fire, soon after it was finished, and the present house was built on the same foundation with fire stops: solid brick inner walls and a layer of mortar between the floors. It had running hot and cold water from a pressurised cistern. After long neglect it is being restored by a non-profit, the G. W. Adams Educational Center.',
  'The mansion and its barn. The centre says about 85 per cent of the house can be seen on its weekend history tours, depending on the restoration, and only the ground floor of the barn; the tours involve several flights of stairs.',
  'An abolitionist\'s house, burned once and rebuilt fireproof.',
  'Run by the G. W. Adams Educational Center, a non-profit. Its FAQ says the weekend history tours are not guided and the house may close in extreme heat or weather; Wikipedia gives the tours as free, weekends from noon to 4 p.m., March to November, but the centre\'s own tours page could not be opened when this was written, so check before going. The Register record places it south of Trinway on Ohio 77.',
  [W('Prospect Place'),NR('79001913'),['G. W. Adams Educational Center: visitor FAQ',GWA_FAQ]],
  brick='?',hours='?',arch='George Blackburn',archw='National Register record: architect Blackburn, George',conf='mixed'),
N('lincoln-community-hall-mt','Lincoln Community Hall','Lincoln','mt','civic','standing',46.95531,-112.68350,'exact','view','drive','',
  '1918',
  'An eight-sided log hall built over two years by volunteers under the carpenter Tom Hensley, of logs cut and dragged from Stonewall Creek, on land partly given by Leonard Lambkin, and dedicated with a dance on Lincoln\'s Birthday, February 12, 1918. Dances paid for the kitchen and dining room added at the back in 1920. It has served as the town\'s dance hall, theatre, roller rink and gymnasium ever since, and is one of the last log public buildings of its size in Montana.',
  'An octagonal log building facing Main Street (Montana 200); the roof truss was raised with a 1913 Buick. The kitchen was renovated about 2018. Interior not checked.',
  'An eight-sided log dance hall raised by a whole town.',
  'Owned by the community and kept by a board of directors; it is hired out for events. Look from Main Street; it opens for events only.',
  [NR('86003674'),['Historic Montana: Lincoln Community Hall',HMT],['Blackfoot Valley Dispatch (2018): Lincoln Village keeps Community Hall thriving',BVD]],
  brick='no',builder='Tom Hensley',archw='Historic Montana: built by volunteers under the direction of carpenter Tom Hensley; the National Register record spells him Hensler, Tom et al.'),
N('marcy-avenue-armory-brooklyn','47th Regiment Armory (Marcy Avenue Armory)','Brooklyn (Williamsburg)','nyc','fort','standing',40.70306,-73.95327,'site','view','walk','',
  '1883–1884; 1899',
  'A castellated armory built in 1883 and 1884 for the 47th Regiment of the National Guard, to designs by William A. Mundell, and greatly enlarged in 1899 with a second drill shed attributed to the state architect Isaac G. Perry. The regiment was sent out several times to quell riots in the city after the Civil War. It is still a working military post.',
  'Load-bearing brick walls with limestone trim on a raised, rusticated stone base. The 1883 block is a long castellated building whose round-arched windows are mostly bricked in; the 1899 drill shed is more of a fortress, with round entrance and corner towers, machicolated cornices and crenellated parapets. Both drill sheds survive with their steel trusses; interior not open to the public.',
  'A Brooklyn armory still in uniform after 140 years.',
  'An active New York National Guard facility at 355 Marcy Avenue, between Heyward and Lynch Streets: look from the sidewalks only.',
  [['New York State Military Museum: Marcy Avenue Armory',DMNA],['New York State Military Museum: armory survey sheet',DMNA_PDF],['Brownstoner: Walkabout, Brooklyn armories',BS_ARM]],
  brick='yes',bcol='red',arch='William A. Mundell; Isaac G. Perry',archw='New York State Military Museum: William A. Mundell, original design; Isaac G. Perry, 1899 addition of second drill shed'),
N('mother-cabrini-chapel-burbank','Mother Cabrini\'s chapel (Mother Cabrini Shrine)','Burbank','ca','worship','standing',34.18470,-118.30613,'site','open','walk','',
  '1916; moved 1973',
  'A small chapel to the Virgin Mary that Mother Frances Xavier Cabrini built in 1916 on Mount Raphael, above her sisters\' Villa Cabrini in the Verdugo Mountains, where she came daily to pray; pilgrims climbed to it every December, and people believed it kept fire from the farms below. When the hill was sold to a developer in 1970, the Italian Catholic Federation raised the money to save it and moved it down in 1973 to the grounds of St. Robert Bellarmine Church. A library about the saint was built beside it in 1993. Nothing is said in these sources to survive of her preventorium on the hill, where Woodbury University now stands.',
  'The 1916 chapel and the 1993 library beside it, on the parish grounds at 133 North Fifth Street. Interior not checked.',
  'The chapel a saint prayed in, carried down a mountain.',
  'Kept by the Italian Catholic Federation on the grounds of St. Robert Bellarmine parish. Its page gives the opening times and says it opens by appointment too; there is a pilgrimage and Mass each November. Street parking in downtown Burbank.',
  [['Italian Catholic Federation: Mother Cabrini Shrine',ICF],['Burbank Historical Society: Mother Cabrini in Burbank',BHS],W('St. Robert Bellarmine Catholic Church (Burbank, California)'),['GCatholic: St. Robert Bellarmine',GC_SRB]],
  brick='?',hours='9 a.m. to 1 p.m. on the 2nd Sunday of January, February, April, June, September and November, and by appointment'),
]
PIN_NOTES={
 'fulford-by-the-sea-entrance':'Wikipedia\'s coordinate, in the traffic circle at NE 172nd Street and NE 23rd Avenue named in the Register record.',
 'prospect-place-trinway':'Wikipedia\'s coordinate, at the drive just west of the mansion seen on the aerial.',
 'lincoln-community-hall-mt':'Address lookup of 404 Main Street, the address Historic Montana gives.',
 'marcy-avenue-armory-brooklyn':'Address lookup of 355 Marcy Avenue, the address the state military museum gives; it falls on the armory block at the Marcy Avenue corner, with the big drill shed just to the northeast.',
 'mother-cabrini-chapel-burbank':'Address lookup of the parish, 133 North 5th Street; where the chapel stands on the grounds is not given.',
}
