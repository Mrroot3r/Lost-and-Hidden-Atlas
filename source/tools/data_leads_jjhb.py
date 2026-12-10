# Leads queue, December 10, 2026: two places from the leads queue (both named in videos), each from sources read for it.
from data_b import N
from data_ma import W

BATCH={'key':'leads_jjhb','label':'Leads: a bus-line hotel in San Diego, a cast-iron hotel over the Shanghai tunnels','added':'2026-12-10 06:51'}

PLACES=[
N('sofia-hotel-pickwick-san-diego','Sofia Hotel (Pickwick Terminal Hotel)','San Diego','ca','hotel','standing',32.71597,-117.16431,'site','open','walk','hotels','1926–1927',
  'Built by Pickwick Stages, a San Diego stage line that had grown into a bus company, as a hotel above its bus terminal at 150 West Broadway, on the site of the Pickwick Theatre, which was pulled down in 1926. Wikipedia gives construction as begun in 1926 and the hotel opened in May 1927; it was the third of the company\'s bus-terminal hotels in the Southwest. The radio station KGB had its studios here in the 1930s. After years of decline it was renovated in 2006–2007 and reopened as the Sofia Hotel, still a working hotel.',
  look='A tall Gothic Revival front with a crenellated roofline, terra cotta and plaster ornament and large paned windows. The Gaslamp Quarter Historical Foundation describes the facade as variegated brown brick and says the ground floor has Moorish arches. Interior not checked beyond the hotel\'s own page, which speaks of original windows and dark mahogany furniture.',
  hook='A hotel built over a bus station in 1926, when the buses were still called stages.',
  accn='A working hotel (Historic Hotels of America member since 2008); the lobby is for guests and visitors of the hotel. The front is on West Broadway between Front Street and First Avenue in downtown San Diego; street and garage parking only. The architect\'s first name is given as Wilber by the hotel association and as William by the Gaslamp foundation.',
  links=[W('Sofia Hotel'),
         ['Historic Hotels of America: Sofia Hotel','https://www.historichotels.org/us/hotels-resorts/sofia-hotel/'],
         ['Pacific Coast Architecture Database: Pickwick Hotel','https://pcad.lib.washington.edu/building/21998/'],
         ['Gaslamp Quarter Historical Foundation: The Pickwick/Sofia Hotel','https://gaslampfoundation.org/?p=11509']],
  conf='mixed',hours='?',brick='yes',bcol='red',
  arch='Wilber Peugh',archw='Historic Hotels of America: "Designed by master architect Wilber Peugh"; the Gaslamp Quarter Historical Foundation names him William Peugh'),

N('merchant-hotel-shanghai-tunnels-portland','Merchant Hotel and the Shanghai tunnels','Portland','or','hotel','standing',45.52428,-122.67269,'site','open','walk','hotels','1880–1884',
  'A Victorian Italianate cast-iron hotel filling half a block on the south side of NW Davis Street between Second and Third avenues, in the Skidmore/Old Town National Historic Landmark District. The Nicolai brothers built it: the Second Avenue section was finished in 1880 and the Third Avenue section opened in 1884, and it had one of the city\'s first hydraulic elevators. It stopped being a hotel in 1967 and was renovated into shops in 1968–1969. Under it are basements that belong to what Portland calls the Shanghai tunnels: passages and basements under Old Town that were linked for moving goods from the river. Historians say the stories of sailors being kidnapped through them are not borne out; Portland historian Barney Blalock traces them to newspaper tales of 1962 and the tours of the 1970s.',
  look='The cast-iron storefronts and upper floors of the hotel along Davis Street, Second and Third avenues. Inside, Old Town Pizza & Brewing uses the old hotel lobby: its own page says the order window is the hotel\'s reception desk, between the lobby\'s cast-iron posts. The basement tour goes little farther than this building\'s own basement, Travel Portland says. Other tenants named by Wikipedia are the Oregon Nikkei Legacy Center, with the Japanese American History Museum.',
  hook='A tour through the basement of an 1880 hotel, and how much of the Shanghai legend holds up.',
  accn='Privately owned building with shops, a restaurant and a museum. Travel Portland says the tunnels are not to be explored alone, being unsafe or leading nowhere, and the only way to see them is the guided tour that starts at Old Town Pizza & Brewing, NW Davis Street at Second Avenue: 90 minutes, adults only, tickets from the tour\'s own site. Tour times were not given on the pages read. Street parking and garages in Old Town; the Old Town/Chinatown light-rail stop is close by.',
  links=[W('Merchant Hotel (Portland, Oregon)'),W('Shanghai tunnels'),
         ['Travel Portland: Portland\'s Shanghai Tunnels','https://www.travelportland.com/culture/portland-shanghai-tunnels/'],
         ['Shanghai Tunnels Underground Tour (Old Town Pizza & Brewing)','https://shanghaitunnels.com/']],
  hours='?',brick='no',bcol='maybe'),
]

PIN_NOTES={
 'sofia-hotel-pickwick-san-diego':'Coordinate from the Wikipedia article; on the aerial it falls on a tall building on the north side of West Broadway, as the address says.',
 'merchant-hotel-shanghai-tunnels-portland':'Coordinate from the Wikipedia article on the Merchant Hotel; on the aerial it falls on the half block south of NW Davis Street between Second and Third avenues.',
}
