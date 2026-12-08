# December 8, 2026: a "leads" session (PROMPTS.md job 3), sixteen leads from the queue, four places added. Sources read:
# Wikipedia, the National Register record and two Georgia markers (HMdb 43729, 101522) and Columbus State University's
# archive for the Columbus Ironworks; Wikipedia and the inn's own site for Henderson Castle; the church's own history and
# Sunday pages and HMdb 299988 for First Congregational, Elgin; Brownstoner (two articles) for the Montague, Brooklyn.
# Pins looked at on the aerial.
from data_b import N
from data_ma import W
BATCH={'key':'leads_fdac','label':'Leads: Columbus Ironworks, Henderson Castle, Elgin\'s First Congregational, the Montague','added':'2026-12-08 19:52'}

def L(t,u): return [t,u]

PLACES=[
N('columbus-ironworks-ga','Columbus Ironworks (Columbus Georgia Convention & Trade Center)','Columbus','ga','industry','standing',32.46306,-84.99528,'site','view','walk','','1853–',
  'An iron works founded in 1853 on the Chattahoochee bluff at Front Avenue. In the Civil War the Confederate government ran it as the Naval Iron Works, making cannon, munitions, steam engines and two gunboats; the state marker credits it with the first breech-loading cannon. Union troops burned it in April 1865, it was working again that September, and later it made iron goods for farms, mills and riverboats and the ice machines for the world\'s first ice factory, two blocks away. It burned again in 1902; the riverwalk marker says the building that stands now was put up by the company after that fire, while Wikipedia and the Register give 1853, so the age of the present walls is not settled. It is now the city\'s convention and trade centre and was listed on the National Register in 1969.',
  look='The long works building on Front Avenue between 8th and 10th Streets, now the convention centre, with the 1954 state marker on the wall by the passenger drop-off and a second marker on the Chattahoochee Riverwalk behind it. Wikipedia says the centre shows relics of the factory inside; the inside was not checked.',
  accn='City convention and trade centre: look from Front Avenue and from the Chattahoochee Riverwalk, a public path behind the building. The inside is open for events; event hours were not checked. Downtown street parking and lots; fees not checked.',
  links=[W('Columbus Ironworks'),L('National Register record (69000046)','https://npgallery.nps.gov/AssetDetail/NRIS/69000046'),L('HMdb: Columbus Iron Works (state marker)','https://www.hmdb.org/m.asp?m=43729'),L('HMdb: Columbus Iron Works (riverwalk marker)','https://www.hmdb.org/m.asp?m=101522'),L('Columbus State University archives: Iron Works & Arsenal','https://digitalarchives.columbusstate.edu/items/show/226')],
  conf='mixed',brick='?'),
N('henderson-castle-kalamazoo','Henderson Castle','Kalamazoo','mi','landmark','standing',42.29293,-85.60501,'site','open','walk','','1895–',
  'A 25-room Queen Anne house of Lake Superior sandstone and brick, built in 1895 on West Main Hill above downtown Kalamazoo for Frank Henderson, whose Henderson-Ames Company made regalia and uniforms for fraternal orders and the military. It was designed by C. A. Gombert of Milwaukee and cost $72,000, with seven baths, an elevator and a third-floor ballroom, and woodwork in mahogany, bird\'s-eye maple, quartered oak, birch and sycamore. Henderson had laid out the neighbourhood round it from his wife\'s land in 1888. It is now an inn with a restaurant, a wine cave and tours.',
  look='The stone and brick castle with its towers at the top of Monroe Street. The inn says it gives castle tours and has a restaurant (h Chop House), a lounge and a wine cave, so the inside can be seen by booking; the original woodwork is described by Wikipedia and was not checked.',
  accn='Privately owned inn and restaurant (Henderson Castle). Tours, dinner and stays are booked through the castle (269-344-1827); its page gives no set times. Street parking on the hill was not checked.',
  links=[W('Henderson Castle (Kalamazoo)'),L('Henderson Castle (the inn\'s own site)','https://www.hendersoncastle.com/')],
  brick='?',hours='Daily tours, dinner and stays by reservation (call 269-344-1827); the castle\'s page gives no times',arch='C. A. Gombert',archw='Wikipedia: designed by C. A. Gombert of Milwaukee, Wisconsin'),
N('first-congregational-church-elgin','First Congregational Church','Elgin','il','worship','standing',42.03744,-88.28079,'exact','open','walk','','1889–',
  'The third building of Elgin\'s oldest congregation, organized in 1836 in the log cabin of the town\'s founder, James T. Gifford. It was built in 1889 at Chicago and Center Streets for $35,000, of red pressed brick with brownstone trim, and laid out inside as a church in the round, the Akron plan of the time. Its large hall served the town as an auditorium: Jane Addams, Booker T. Washington and John Dewey spoke there, and high school graduations were held in it. After the Second World War the east part was taken down for an education wing, whose outside was redone in 2008–09 to match the old church.',
  look='A red pressed-brick church with brownstone trim on the corner of Chicago and Center Streets; a marker on the congregation\'s history is at its southwest corner. The church says its sanctuary organ has over 250 pipes and that tours can be booked by calling it; the rest of the inside was not checked.',
  accn='An active United Church of Christ congregation. Sunday worship is open to all; for a tour call the church (847-741-4045). Downtown Elgin street parking; not checked.',
  links=[L('First Congregational Church of Elgin: history','https://fcc-elgin.org/history'),L('First Congregational Church of Elgin: Sunday','https://fcc-elgin.org/sunday'),L('HMdb: First Congregational Church of Elgin','https://www.hmdb.org/m.asp?m=299988')],
  brick='yes',bcol='red',hours='Sunday worship 10:30 to 11:30 a.m.'),
N('the-montague-105-montague-street-brooklyn','The Montague (Hotel Montague), 105 Montague Street','Brooklyn (Brooklyn Heights)','nyc','landmark','standing',40.69521,-73.99535,'exact','view','walk','','1885–1886',
  'A seven-storey Queen Anne apartment house built in 1885–86 for William Ziegler to designs by the Parfitt Brothers, built when upscale apartment houses were just beginning to take hold in the city: fourteen apartments, two to a floor, with servants\' rooms, elevator service and decoration by Tiffany, at $100 a month. In 1900 the developer Louis Horowitz bought it and made it a residential hotel with a restaurant on the ground floor, cutting up the large apartments. It is now a co-op, and it is a city landmark.',
  look='Terra-cotta ornament on the front, including a grotesque leaning out over the street, and floral bands; the faded painted words "Hotel Montague" from the hotel years are on the side wall. The Parfitt Brothers\' twin Berkeley and Grosvenor apartments of the same year stand just up the block at 111–117 Montague Street.',
  accn='Private co-op apartments: look from Montague Street, a public shopping street between Henry and Hicks Streets.',
  links=[L('Brownstoner: Building of the Day, 105 Montague Street','https://www.brownstoner.com/architecture/building-of-the-96'),L('Brownstoner: The Parfitt Brothers\' luxury apartments in Brooklyn Heights','https://www.brownstoner.com/architecture/parfitt-brothers-115-montague-street-brooklyn-heights-grosvenor-berkeley')],
  brick='?',arch='Parfitt Brothers',archw='Brownstoner (both articles): designed by the Parfitt Brothers for William Ziegler'),
]

PIN_NOTES={
 'columbus-ironworks-ga':'Wikipedia\'s coordinate for the Register listing; it sits on the long works building on Front Avenue on the aerial.',
 'henderson-castle-kalamazoo':'Address point for 100 Monroe Street from the ArcGIS geocoder, beside Wikipedia\'s coordinate (42.29287, -85.605); haze covers the house on the aerial, so the pin marks the site.',
 'first-congregational-church-elgin':'Address point for 256 East Chicago Street from the ArcGIS geocoder; it sits on the church at the corner on the aerial.',
 'the-montague-105-montague-street-brooklyn':'Address point for 105 Montague Street from the ArcGIS geocoder; it sits on the row on Montague Street on the aerial.',
}
