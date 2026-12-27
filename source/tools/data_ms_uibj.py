#!/usr/bin/env python3
# Lauderdale County, Mississippi (Meridian, Kewanee, Causeyville), batch ms_uibj, December 27, 2026. Sources: the
# Mississippi Department of Archives and History's historic resources inventory (record pages and survey photographs),
# its National Register forms (single buildings and the Meridian Downtown Historic District), Wikipedia, the museums'
# and businesses' own pages, Visit Meridian, the Meridian Star and Queen City Newsfeed. Every pin was looked at on
# satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def MD(n,t='Mississippi historic resources inventory record'): return L(t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%n)
def PROP(n): return L('National Register form (PDF)','https://www.apps.mdah.ms.gov/nom/prop/%d.pdf'%n)
DOWN=L('National Register form, Meridian Downtown district (PDF)','https://www.apps.mdah.ms.gov/nom/dist/191.pdf')

BATCH={'key':'ms_uibj','label':'Mississippi: Lauderdale County','added':'2026-12-27 01:46'}

PLACES=[
N('threefoot-building-meridian','Threefoot Building (Threefoot Hotel)','Meridian','ms','shop','standing',32.36455,-88.70055,'exact','open','walk','','1929–1930',
'Meridian\'s Art Deco skyscraper, built as an office tower on the site the Threefoot family\'s business had held. It was '
'largely empty from the 1990s, the National Trust listed it as endangered in 2010, and it opened as a hotel in November 2021. '
'The state record dates it 1929 to 1930 and the district form writes 1924. The sources count 15, 16 or 17 storeys.',
look='A granite base, brick piers rising between window panels, polychrome terra cotta, tile mosaics and copper casement '
'windows, with oriental motifs in the terra cotta of the set-back top. The opening notice says the elevator lobby keeps its '
'marble, a mail chute, brass elevator doors and Art Deco light fixtures.',
accn='601 22nd Avenue. A working hotel; its ground floor restaurant and lobby are the parts to ask about. Street parking '
'downtown.',
links=[MD(16641),DOWN,W('Threefoot Building'),L('Meridian Star, the hotel\'s opening','https://meridianstar.com/?p=22103')],
conf='mixed',brick='no',bcol='dark',hours='?',
arch='Claude H. Lindsley; Frank Fort',archw='The state inventory: designed by C.H. Lindsley and Frank Fort.',stars='4'),

N('grand-opera-house-meridian','Grand Opera House (MSU Riley Center)','Meridian','ms','theatre','standing',32.36392,-88.70034,'exact','open','walk','','1889–1890',
'The half-brothers who ran the Marks-Rothenberg department store built an opera house in the same block and opened it in '
'December 1890 with The Gypsy Baron. It became a picture house about 1920, closed in 1927 and was then used for storage '
'for most of the century. Mississippi State University reopened it in 2006 as part of the Riley Center, which also takes in '
'the store.',
look='Red brick fronts with pale stone trim and rows of arched windows along 5th Street, the Marks-Rothenberg store beside '
'the theatre. Inside are the restored auditorium with its parterre, dress circle and gallery. The state record calls it the '
'largest and best-preserved late 19th century opera house in Mississippi.',
accn='2206 5th Street. The university\'s page says the building is generally open for business and scheduled tours on '
'weekdays. Shows are ticketed.',
links=[MD(16581),PROP(16581),L('MSU Riley Center, guest questions','https://www.msurileycenter.com/visit-us/guest-faqs'),
L('Mississippi History Now, Grand Opera House','https://mshistory.mdah.ms.gov/issue/grand-opera-house-of-mississippi'),DOWN],
brick='yes',bcol='red',hours='Monday to Friday 9 a.m. to 5 p.m. for business and scheduled tours',
arch='G. M. Torgerson; J. B. McElfatrick',archw='The National Register form: Torgerson drew the Marks-Rothenberg block, J. B. McElfatrick of St. Louis the theatre interior.',
stars='4'),

N('temple-theater-meridian','Hamasa Shrine Temple Theater','Meridian','ms','theatre','standing',32.36529,-88.70222,'exact','open','walk','','1923–1928',
'Built for Meridian\'s Hamasa Shriners, with a theatre the Saenger chain leased in 1927 and finished. The Shriners moved in '
'when the ballroom opened in 1924. It opened as a cinema and vaudeville house and is now used for stage shows and concerts.',
look='A Moorish Revival front with a giant horseshoe arch on fluted columns, scalloped cornice, and plenty of terra cotta '
'ornament on the two street sides. Inside, the sources describe a Byzantine motif, marble fountains, bronze chandeliers and a '
'Robert Morton theatre organ.',
accn='2320 8th Street. Privately owned theatre; go to a show, or see the outside from the sidewalk.',
links=[MD(16644),PROP(16644),W('Temple Theater (Meridian, Mississippi)'),L('Meridian Star, Rebirth of the Temple Theater (2012)','https://meridianstar.com/?p=294969')],
brick='no',bcol='buff',hours='?',
arch='Emile Weil',archw='The National Register form and Wikipedia name Emile Weil.',stars='4'),

N('merrehope-meridian','Merrehope','Meridian','ms','mansion','standing',32.36632,-88.71004,'exact','open','walk','','c.1858–1904',
'A small house built in 1858 for Juriah Jackson, daughter of the first settler Richard McLemore, grew into a two-storey '
'Italianate villa about 1881 and was remodelled in 1904 into the columned mansion seen now. The National Register form tells '
'that General Joseph E. Johnston stayed in the early house in 1863.',
look='A white mansion with tall fluted Ionic columns on two sides, a second floor balcony and heavy bracketed cornices. The '
'form calls it a 26-room house; the visitor bureau calls it a 20-room Neoclassical Revival mansion.',
accn='905 Martin Luther King Jr. Drive (31st Avenue). A house museum run for the public. A news report of 2026 had its '
'Christmas tours running to December 31; regular hours were not found, so ask before going.',
links=[MD(17913),PROP(17913),L('Visit Meridian, Merrehope','https://visitmeridian.com/listing/merrehope/'),
L('Queen City Newsfeed, Trees of Christmas 2026','https://queencitynewsfeed.com/news/local/2026-11-22/merrehope-lights-up-for-58th-trees-of-christmas-in-meridian/')],
conf='mixed',brick='no',bcol='none',hours='?',stars='3'),

N('meridian-city-hall','Meridian City Hall','Meridian','ms','gov','standing',32.36378,-88.70253,'exact','view','walk','','1914–1915',
'Meridian\'s city hall, designed by P. J. Krouse with C. L. Hutchisson as consultant and built in 1914 and 1915. A long restoration '
'that returned it to its first appearance ended in January 2012.',
look='A white stone building on a raised basement of rusticated blocks: fluted Ionic columns across the front, a tall parapet '
'crested with anthemions and a big palmette over the middle step. Inside, the restoration brought back the scagliola columns, '
'the marble grand stair and oak and marble floors.',
accn='601 24th Avenue. A working city hall with a front lawn; see it from the street or go in on city business.',
links=[MD(16645),PROP(16645),W('Meridian City Hall')],
brick='no',bcol='none',
arch='P. J. Krouse; C. L. Hutchisson',builder='Hancock & McArthur',archw='The National Register form (1979): Krouse architect, Hutchisson consulting, Hancock & McArthur contractors.',
stars='3'),

N('meridian-post-office-courthouse','U.S. Post Office and Courthouse','Meridian','ms','gov','standing',32.36633,-88.69986,'exact','view','walk','','1932–1933',
'A federal post office and courthouse in the Art Deco manner, built in 1932 and 1933. In 1967 eighteen Klan members were tried '
'here for the 1964 murders of three civil rights workers near Philadelphia, Mississippi. The court left in 2012.',
look='A three storey limestone front of eleven bays above granite steps, a bronze grille with ears of corn over the doors, and '
'the post office motto cut across the top. The form describes a marble lobby with its original marble, steel and bronze desks.',
accn='2100 9th Street, a federal building: look from the sidewalk. The lobby\'s opening times were not checked.',
links=[MD(16661),PROP(16661),W('United States Post Office and Courthouse (Meridian, Mississippi)')],
brick='no',bcol='none',
arch='P. J. Krouse; Frank Fort',archw='The state inventory: designed by P. J. Krouse and Frank Fort.',stars='2'),

N('lauderdale-county-courthouse-meridian','Lauderdale County Courthouse','Meridian','ms','gov','standing',32.36503,-88.69873,'exact','view','walk','','1905, remodelled 1939',
'Built as a classical courthouse by Penn J. Krouse and C. L. Hutchisson and remodelled in the late 1930s into the Art Deco '
'building that stands. The state record gives 1905 and the district form 1903 for the first building.',
look='Three storeys of brick on a banded base, stone pilasters between window and spandrel panels, Art Deco frieze ornament and '
'a set-back tower with rounded corners.',
accn='500 21st Avenue. A working courthouse; see it from the street.',
links=[MD(16655),DOWN],
conf='mixed',brick='some',bcol='mixed',
arch='P. J. Krouse; C. L. Hutchisson',archw='The state inventory: built 1905 under Krouse and Hutchisson, remodelled 1939 by Krouse and L. L. Brasfield.',stars='2'),

N('st-patricks-church-meridian','St. Patrick\'s Catholic Church','Meridian','ms','worship','standing',32.36334,-88.70479,'exact','view','walk','','1886',
'The parish\'s present church was built in 1886 under Father Louis Vally, who had served the sick through the yellow fever '
'epidemic of 1878. The city let him be buried in the churchyard, which a Register form of 1979 calls the only grave in Meridian '
'outside a cemetery. The same form says a stone from an old French abbey church is set in the cornerstone.',
look='Brick Gothic Revival: a four storey square tower with pinnacles at the corners, lancet stained glass windows in recessed '
'bays, corbel tables and parapeted gables with blind arcades. The priest\'s grave is on the east lawn.',
accn='2614 Davis Street. An active parish; its Mass times could not be read when this was written.',
links=[MD(16647),PROP(16647),W('St. Patrick\'s Catholic Church (Meridian, Mississippi)')],
brick='yes',bcol='red',
arch='Alfred Zucker; George S. Covert',archw='The National Register form names Alfred Zucker/George S. Covert.',stars='3'),

N('first-presbyterian-church-meridian','First Presbyterian Church','Meridian','ms','worship','standing',32.36665,-88.70177,'exact','view','walk','','1912',
'A stone church of 1912 designed by P. J. Krouse, the city\'s busiest architect of the years around 1900 to 1920. The '
'cornerstone of the congregation\'s earlier building, dated March 30, 1867, is set into its wall.',
look='Rock-faced random coursed stone, steep gable roofs, a battlemented corner tower with pinnacles and big traceried '
'pointed windows. Inside, curved seating runs on a diagonal axis.',
accn='911 23rd Avenue. An active church; see it from the sidewalk. Service times were not read.',
links=[MD(16648),PROP(16648)],
brick='no',bcol='none',
arch='P. J. Krouse',archw='The National Register form says P. J. Krouse designed it.',stars='2'),

N('soule-steam-feed-works-meridian','Soulé Steam Feed Works (Soulé Steam Museum)','Meridian','ms','industry','standing',32.36527,-88.69675,'site','open','walk','','c.1889–1910',
'A works that George W. Soulé founded in 1892, making steam engines and sawmill machinery that went around the world. The '
'Mississippi Industrial Heritage Museum took over the complex in 2004 and runs it as a museum.',
look='Stucco-clad brick shops and offices with segmental-arched windows on 4th and 5th Streets, and inside them belts, shafting, '
'machine tools and the old office with its wooden partitions. A marker on 19th Avenue says one building began in 1892 as a '
'candy factory.',
accn='1808 4th Street. The museum\'s page gives Thursday to Saturday, with last entry at 3 p.m.; a state tourism page gives '
'Tuesday to Saturday. Check the museum\'s page for closures and events.',
links=[MD(16628),DOWN,L('Soulé Steam Museum, visiting','https://industrialheritagemuseum.com/'),W('Soulé Steam Feed Works')],
conf='mixed',brick='some',bcol='red',hours='Thursday to Saturday 10 a.m. to 4 p.m., last entry 3 p.m.',stars='4'),

N('wechsler-school-meridian','Wechsler School','Meridian','ms','school','standing',32.37151,-88.70919,'exact','view','walk','','1894',
'Built in 1894 as a brick public school for Black children and named for Rabbi Judah Wechsler of Meridian\'s Congregation Beth '
'Israel, who is said to have taken a strong interest in their schooling. It grew in 1914 and 1951. The state calls it the oldest '
'surviving African American public school building in Mississippi.',
look='The two storey building of 1894 with its full-height pilasters and a bracketed canopy over the north door, the brick annex '
'of 1914 and the plain wing of 1951. The outside was covered with stucco in the 1920s; one classroom still showed pine floor.',
accn='1415 30th Avenue. In 1991 the building held offices, classrooms and a senior citizens\' meal centre; its use now was not '
'checked, and state photographs of 2020 show a boarded door and broken windows. See it from the street.',
links=[MD(16679),PROP(16679)],
brick='no',bcol='maybe',stars='2'),

N('stevenson-primary-school-meridian','Stevenson Primary School ("Little Central")','Meridian','ms','school','standing',32.36731,-88.70389,'exact','view','walk','','1911',
'The second Stevenson School on the ground where Meridian\'s first white public school opened in 1885. P. J. Krouse designed '
'it in 1911, it was enlarged in 1937, and it stopped being a school in the 1950s.',
look='A two storey tan brick school on a raised basement, a round-arched doorway with sidelights and fanlight, and stepped, '
'curving parapet gables above the bays.',
accn='1015 25th Avenue. It was city school offices and storage in 1979; see it from the street.',
links=[MD(16650),PROP(16650)],
brick='no',bcol='buff',
arch='P. J. Krouse',archw='The National Register form names P. J. Krouse.',stars='2'),

N('meridian-waterworks-pumping-station','Meridian Water Works pumping station','Meridian','ms','water','standing',32.36511,-88.69132,'exact','view','walk','','1887',
'The pumping station put up in 1887 for the Meridian Water Works Company, with a clear water basin beside it. A concrete chimney '
'of 146 feet was added in 1924, the only one of three smokestacks left.',
look='Stucco-scored brick with pilasters, tin pediments and bracketed cornice, round-arched and fanlit windows, and the letters '
'"1887 Meridian Water Works" set into the north front, with the tall 1924 chimney.',
accn='B Street at 17th Avenue, on the city\'s water treatment grounds: view from outside the fence.',
links=[MD(16675),PROP(16675)],
brick='no',bcol='maybe',
stone='1887 Meridian Water Works',stonew='The National Register form (1989): a sign in concrete letters on the north front.',stars='2'),

N('simmons-wright-company-store-kewanee','Simmons-Wright Company store','Kewanee','ms','shop','standing',32.42437,-88.43837,'exact','open','drive','','1884; store rebuilt 1926',
'A country general store run since 1884 on the old road to Alabama, beside the railroad. The first wooden store burned in 1926 '
'and was rebuilt in brick the same year. It still trades.',
look='A two storey brick store with the company name painted high on the front, a wooden porch awning hung on cables, and inside '
'a wrap-around balcony, the old shelves and show cases and a wood stove. A warehouse on brick piers and the old cotton gin and '
'other sheds stand around it.',
accn='5493 Highway 11/80, at Kewanee-Lauderdale Road, west of the Alabama line. A working shop; its opening hours were not found.',
links=[MD(17976),PROP(17976),L('The store\'s own page','https://thesimmons-wrightcompany.com/TakeATour.html'),W('The Simmons & Wright Company')],
brick='yes',bcol='red',hours='?',stars='3'),

N('causeyville-historic-district','Causeyville stores and mill','Causeyville','ms','town','standing',32.25838,-88.56209,'site','view','drive','','c.1895–1930',
'What is left of a farming and lumber village south-east of Meridian: two country stores facing two houses across the '
'Causeyville road, listed on the National Register in 1986. Raynor\'s Store later had a grist mill. The Causeyville General '
'Store, which opened in 1895, had been closed for at least two years in 2017, when a pickup knocked down its porch.',
look='Raynor\'s Store in unpainted board and batten under a deep porch, and T. J. Bostick\'s raised frame store with a false '
'front, beadboard inside and a porch on square brick piers.',
accn='On Causeyville Road. Private property: see it from the road. Whether either store is open now was not checked.',
links=[L('National Register form, Causeyville Historic District','https://npgallery.nps.gov/GetAsset/83ec4f0f-8ec6-47a2-a124-7de1255637ad'),
L('Meridian Star, store damaged by collision (2017)','https://meridianstar.com/news/local_news/historic-causeyville-general-store-damaged-by-collision/article_87eaa40d-2cd0-518d-b98f-799460a050e2.html')],
brick='some',bcol='red',stars='2'),

N('mclemore-cemetery-meridian','McLemore Cemetery','Meridian','ms','burial','standing',32.36764,-88.69455,'site','view','walk','cemeteries','1839',
'The burying ground of Richard McLemore, the first white settler of the Meridian area. Members of his family lie there with, '
'reportedly, victims of the yellow fever of 1878 and of the Meridian riot of 1871.',
look='An old hilltop graveyard under large shade trees inside a cast-iron fence.',
accn='1601 16th Avenue. The county maintains it, a note on the 1979 survey says; see it in daylight and keep to the edge if '
'the gate is shut.',
links=[MD(16651),PROP(16651)],
brick='?',stars='2'),

N('beth-israel-cemetery-meridian','Temple Beth Israel Cemetery','Meridian','ms','burial','standing',32.37737,-88.68255,'exact','view','walk','cemeteries','1870',
'The Jewish burying ground of Congregation Beth Israel, in use from at least 1870. The National Register form calls it an unusually '
'intact Victorian cemetery with fine statuary.',
look='A walled rectangle with two roads crossing at a round planter, Victorian monuments, among them the Winner family plot with a '
'bronze bust and marble angels, and a child\'s grave topped with marble shoes and stockings.',
accn='19th Street at 5th Avenue. Private cemetery run for the congregation; see it from the road and ask before going in.',
links=[MD(17921),PROP(17921),W('Beth Israel Cemetery (Meridian, Mississippi)')],
brick='?',stars='3'),

N('key-field-old-terminal-meridian','Old terminal and hangar at Key Field','Meridian','ms','civic','standing',32.33757,-88.74275,'exact','view','drive','','1930',
'The terminal, hangar and powerhouse opened with Meridian\'s airport in November 1930, the earliest airport buildings left in '
'Mississippi. Al and Fred Key ran the field and set a world record for staying in the air there; the airport was named for them in 1935.',
look='A two storey brick terminal with stepped end walls, a porte-cochère with an arched wall, round-arched casement windows and '
'a control tower at the middle, with the old hangar and powerhouse behind.',
accn='U.S. Highway 11 South at Meridian Regional Airport. An active airfield: look from the public road and parking, and do '
'not go onto the apron.',
links=[MD(17931),PROP(17931),W('Meridian Regional Airport')],
brick='yes',bcol='red',stars='3'),

N('union-station-meridian','Union Station east wing and express depot','Meridian','ms','rail','standing',32.36426,-88.69602,'exact','open','walk','stations','1905–1906',
'The part left of Meridian\'s Mission Revival station of 1906. Most of the depot came down in 1966; the surviving wing was '
'renovated and reopened with a new addition in 1997. The former express building beside it is now the Meridian Railroad Museum.',
look='Look for the original eastern wing and the express depot: brick and stucco walls, hip roofs with exposed rafter tails and '
'arched transoms. The tall tower is a modern rebuild of one lost in the late 1940s. Across Front Street stands the Union Hotel '
'of about 1910.',
accn='1805 and 1901 Front Street. A working Amtrak and bus station; the museum\'s hours were not checked.',
links=[MD(16622),DOWN,W('Union Station (Meridian, Mississippi)')],
brick='some',bcol='red',hours='?',stars='2'),

N('kress-store-meridian','S. H. Kress and Co. store','Meridian','ms','shop','standing',32.36373,-88.70065,'exact','view','walk','','c.1934',
'A Kress five-and-ten built about 1934 and enlarged about 1953. The district form calls it an exceptional Art Deco commercial '
'building.',
look='A pale terra cotta front with slim pilasters, tall narrow windows and ornament along the top. Photographs of 2003 show tall KRESS '
'signs on it; by 2018 Mississippi State University\'s name was there instead.',
accn='2214 5th Street, beside the Riley Center. A 2018 photograph shows it in use by Mississippi State University. See it from the sidewalk.',
links=[MD(16583),DOWN],
brick='no',bcol='buff',stars='3'),
]

PIN_NOTES={
'threefoot-building-meridian':'The state inventory point; on satellite pictures it lies at the tower.',
'grand-opera-house-meridian':'The state inventory point; on satellite pictures it lies on the roof of the block.',
'temple-theater-meridian':'The state inventory point; on satellite pictures it lies on the roof of the theatre.',
'merrehope-meridian':'Moved a few metres onto the house seen on satellite pictures.',
'meridian-city-hall':'The state inventory point; on satellite pictures it lies on the roof.',
'meridian-post-office-courthouse':'The state inventory point; on satellite pictures it lies on the building.',
'lauderdale-county-courthouse-meridian':'The state inventory point; on satellite pictures it lies on the courthouse.',
'st-patricks-church-meridian':'Placed on the church roof seen on satellite pictures, about 30 metres west of the state inventory point.',
'first-presbyterian-church-meridian':'The state inventory point; on satellite pictures it lies on the church.',
'soule-steam-feed-works-meridian':'The state inventory point, among the shop buildings seen on satellite pictures.',
'wechsler-school-meridian':'Placed on the school roof seen on satellite pictures, about 20 metres south of the state inventory point.',
'stevenson-primary-school-meridian':'The state inventory point; on satellite pictures it lies on the school roof.',
'meridian-waterworks-pumping-station':'Placed on the pumping station building seen on satellite pictures, about 27 metres from the state inventory point.',
'simmons-wright-company-store-kewanee':'The state inventory point; on satellite pictures it lies on the store.',
'causeyville-historic-district':'On the store roofs beside Causeyville Road seen on satellite pictures.',
'mclemore-cemetery-meridian':'The cemetery as mapped in OpenStreetMap.',
'beth-israel-cemetery-meridian':'The state inventory point; on satellite pictures it lies among the graves.',
'key-field-old-terminal-meridian':'The state inventory point; on satellite pictures it lies on the old terminal.',
'union-station-meridian':'Placed by eye on satellite pictures, on the long red-roofed wing northeast of the station tower. The old express depot is the smaller building farther northeast.',
'kress-store-meridian':'The state inventory point; on satellite pictures it lies on the block beside the Riley Center.',
}
