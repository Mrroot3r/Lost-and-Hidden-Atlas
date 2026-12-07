# December 7, 2026: places finished from the leads queue (tools/leadq.py, sixteen leads handed out to a scheduled session).
# Every fact below comes from a page opened in this session: Wikipedia read as raw text, National Register records and forms
# (npgallery), the managing bodies' own pages where they opened, and the local histories named in each entry's links.
# Leads that came from videos were tips only: the narrator's words are not used.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(n,t): return ['National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
ST='On a city street: look from the pavement. Street parking only; no lot was looked for.'

BATCH={'key':'leads_zshh','label':'Leads finished: Brooklyn, Baltimore, Plymouth, Moscow, New Orleans, Lexington, Newark','added':'2026-12-07 16:56'}

PLACES=[
N('jenkins-trust-company-brooklyn','Jenkins Trust Company and Long Island Storage Warehouse','Brooklyn (Bedford–Stuyvesant)','nyc','civic','standing',40.68607,-73.95092,'exact','view','drive','','1906',
  'Built in 1906 at 390 Gates Avenue, on the southwest corner of Nostrand Avenue, as the main office of the Jenkins Trust Company, with banking rooms on the lower floors and a storage warehouse above. The Jenkins brothers had founded the trust company in 1905; it later opened six branches. Brownstoner names Frank J. Helmle as the architect, the AIA-guide entry on nyc-architecture.com the firm Helmle, Huberty & Hudswell. A tall neo-Baroque tower once crowned it and made it the tallest building in Bedford; the tower is gone and the building stands without it. It was later an IBM office.',
  'The low brownstone blocks on the Gates and Nostrand corner. The tower that once stood on top is gone. Interior not checked.',
  '',
  'An office building; who owns it and what it is used for now was not checked. '+ST,
  [L('Brownstoner: The Fall of the Jenkins Family Financial Empire, Part 1','https://www.brownstoner.com/history/walkabout-the-fall-of-the-jenkins-family-financial-empire-part-one'),
   L('nyc-architecture.com: originally Long Island Storage Warehouse and Jenkins Trust Company','https://3g.nyc-architecture.com/BES/BED003-IBMProductsDivision%20.htm')],
  brick='?',arch='Helmle, Huberty & Hudswell',archw='nyc-architecture.com (AIA guide entry): Helmle, Huberty & Hudswell; Brownstoner names Frank J. Helmle'),

N('western-female-high-school-baltimore','Western Female High School (Booker T. Washington Middle School)','Baltimore (Upton)','md','civic','standing',39.30290,-76.62787,'site','view','drive','','1896',
  'Western Female High School, founded in 1844 as one of Baltimore\'s two public high schools for girls, moved into this building at Lafayette and McCulloh Streets, 1301 McCulloh Street, in 1896. Baltimore Heritage says it was designed by the English-born Baltimore architect Alfred Mason; its Upton tour says it was designed by the City Building Inspector. An annex followed in 1911. Western moved out in January 1928, and the building passed to Coppin Normal School, the Colored Junior High School and the offices of Baltimore\'s colored schools; it is now Booker T. Washington Middle School. Additions were built in 1928 and 1951.',
  'A three-and-a-half-storey Romanesque Revival building on a raised basement of rusticated stone. Look for the carved pilaster capitals, one with a man\'s face, and the leafy carving above the arch, which Baltimore Heritage likens to Louis Sullivan\'s work, and a small attic balcony on the Lafayette Street side. The 1928 addition is in a darker brick. Interior not checked.',
  '',
  'A city public school (Baltimore City Public Schools): look from the street, and keep cameras on the building during school hours. '+ST,
  [L('Baltimore Heritage: Booker T. Washington Middle School (1896)','https://baltimoreheritage.github.io/places/booker-t-washington-middle-school/'),
   L('Baltimore Heritage: Upton and Old West Baltimore tour','https://baltimoreheritage.github.io/tours/2012/11/02/upton-old-west-baltimore'),
   W('Western High School (Maryland)')],
  conf='mixed',brick='yes',bcol='red',arch='Alfred Mason',archw='Baltimore Heritage, citing Miller and Kurtze, Baltimore Public School Architecture 1829-1941; its Upton tour says the City Building Inspector designed it'),

N('duxbury-pier-light','Duxbury Pier Light ("Bug Light")','Plymouth Harbor','south','light','standing',41.98743,-70.64855,'exact','boat','boat','','1871',
  'A cast-iron "sparkplug" lighthouse built in 1871 on the north side of the main channel into Plymouth Harbor, to mark the shoal off Saquish Head; Wikipedia calls it the first of its kind in the United States. It is 47 feet tall with three levels that held living quarters and a watch room. It was automated in 1964, saved from replacement by a fibreglass pole by the local group Project Bug Light in the 1980s, and, Lighthouse Friends says, handed to that group, now Project Gurnet and Bug Light, in 2019, though its visitor notes still say the Coast Guard owns it. It is still a working aid to navigation.',
  'The red-based, white-topped tower with a black lantern standing alone on the flats, ringed with the stones laid round its base in 1886. The tower is closed.',
  'The country\'s first sparkplug lighthouse, still out on its shoal.',
  'Out on the water in Plymouth Harbor. Lighthouse Friends says the best views are from the water, from a harbor cruise out of Plymouth; no boat operator\'s page was read for times. Looked after by Project Gurnet and Bug Light. The tower is closed.',
  [W('Duxbury Pier Light'),L('Lighthouse Friends: Duxbury Pier Lighthouse','https://www.lighthousefriends.com/light.asp?ID=516'),
   L('Plymouth Independent: Gurnet Light changes owners','https://www.plymouthindependent.org/?p=25470')],
  brick='no'),

N('hotel-moscow-idaho','Hotel Moscow','Moscow','id','hotel','standing',46.731904,-117.001842,'exact','view','walk','','1891–1892',
  'A three-storey Romanesque Revival hotel at Fourth and Main Streets, begun in 1891 for R. H. Barton on the site of Moscow\'s first hotel, the Barton House, which burned in 1890, and finished in 1892. The ground floor once held a barber shop and a cigar and candy store. The National Register form of 1978 calls it a slightly chastened survivor: the turret roof over the curved corner is gone and the corner entrance has been filled in. Listed on the National Register in 1978.',
  'Light red brick with sandstone trim: broad round arches on the Main Street front, light stone voussoirs and archivolts against the brick, and round-arched windows on the third floor under recessed panels. A brick extension at the back is the one modern addition the form names. Interior not checked.',
  '',
  'In the Moscow Downtown Historic District, north of Friendship Square; who uses the building now was not checked, so look from the street. '+ST,
  [W('Hotel Moscow (Moscow, Idaho)'),NR('78001074','Hotel Moscow'),
   L('National Register form (1978)','https://npgallery.nps.gov/GetAsset/6a288b4b-5f69-4df1-9933-1cb52f64ae91'),
   L('University of Idaho Library: Latah County Historic Places, Hotel Moscow','https://lib.uidaho.edu/digital/latahsites/items/latahsites0069.html')],
  brick='yes',bcol='red',arch='M. J. Shields & Co.; Taylor & Lauder',archw='National Register record: architects Shields, M. J. & Co. and Taylor & Lauder'),

N('university-of-idaho-administration-building','Administration Building, University of Idaho','Moscow','id','inst','standing',46.725643,-117.011004,'exact','open','walk','','1907–1916',
  'The university\'s first building burned in 1906, and this one replaced it, built in phases from 1907: the main block by 1909, the north wing with its auditorium in 1912, and the south wing from 1916, enlarged in the 1930s. J. E. Tourtellotte & Co. designed the main body, Preusse and Zittle of Spokane the north wing, and Curtis Richardson of Lewiston the south wing (National Register form): a three-storey red brick Tudor Gothic building on a Y-shaped plan. It is still the university\'s administration building, and the 1912 auditorium is still used for performances and lectures. Listed on the National Register in 1978.',
  'Red brick with cast-stone and sandstone trim, a central bay rising to a tower, a two-storey Tudor-arched entry and octagonal towers. Inside, the north wing\'s auditorium of about a thousand seats keeps its stained-glass windows and has had only minor updates (the university). The building is open on weekdays.',
  '',
  'University of Idaho campus, 851 Campus Drive. The building is open weekdays and closed weekends and on university holidays (University of Idaho building page); the auditorium opens for events. Campus parking rules were not checked.',
  [NR('78001072','Administration Building, University of Idaho'),
   L('National Register form (1978)','https://npgallery.nps.gov/GetAsset/40c55ab7-1025-468e-af62-76998733c8e9'),
   L('University of Idaho: Administration Building','https://uidaho.edu/dfa/auxiliary-services/administrative-operations/building-operations/administration-building')],
  brick='yes',bcol='red',hours='Weekdays 7 a.m. to 10 p.m.; closed weekends and university holidays',
  arch='J. E. Tourtellotte & Co.; Preusse and Zittle; Curtis Richardson',archw='National Register form: Tourtellotte and Company designed the main body, Preusse and Zittle of Spokane the north wing (1912), Curtis Richardson of Lewiston the south wing (begun 1916)'),

N('banks-arcade-new-orleans','Banks\' Arcade (St. James Hotel)','New Orleans','la','hotel','standing',29.94977,-90.06777,'exact','view','walk','','1833',
  'Thomas Banks built the arcade in 1833 to the design of the Prussian-born engineer Charles Zimpel: two three-storey commercial blocks joined by a glass-roofed passage, holding shops, a restaurant, offices, billiard rooms, an armory and rooms for gentlemen. It was one of the many slave markets of New Orleans before the Civil War. A fire in 1851 badly damaged it. About a third of the block-long row survives at 330 Magazine Street; it was restored in 1941 and turned into the St. James Hotel in 1999. The old passage is now the walk street Arcade Place.',
  'The Magazine Street front: three storeys of brick over a row of identical granite piers, with a two-storey cast-iron gallery on the corner unit added after the Civil War (SAH Archipedia). Interior not checked.',
  'A hotel now stands in the surviving third of a building where people were once sold.',
  'A working hotel; search results list it in December 2026 as the voco St. James, but the hotel\'s own page could not be opened, so look from Magazine Street and Arcade Place. '+ST,
  [W('Banks\' Arcade'),L('SAH Archipedia: St. James Hotel (Banks Arcade)','https://sah-archipedia.org/buildings/LA-02-OR113')],
  brick='?',arch='Charles Zimpel',archw='Wikipedia and SAH Archipedia: Charles F. Zimpel, 1833'),

N('masonic-college-site-lexington-mo','Masonic College site and replica, College Park','Lexington','mo','civic','marker',39.18987,-93.87618,'site','public','walk','','1847–1932; replica 1934',
  'The Grand Lodge of Missouri moved its Masonic College here in 1847. It was the Union headquarters during the Battle of Lexington. From 1871 to 1925 it was Central Female College, later the Central College for Women, a Methodist school for women. The building burned on August 20, 1932. In 1934 the Masons built a small replica of it on the site and gave it to the city as College Park; Wikipedia calls it one-quarter scale, a Masonic history blog 40 percent.',
  'The replica, a small red brick building with a pediment and white columns (Wikimedia Commons photograph, 2017), dedicated on May 18, 1934, with four columns standing at the four corners of the old building; they commemorate the Battle of Lexington, the Central College for Women, the college presidents and its students.',
  '',
  'College Park, given to the City of Lexington "for the perpetual enjoyment of the public" (One Minute Mason); city park rules were not checked. Street parking; none was looked for.',
  [W('Masonic College'),W('Central Female College'),L('One Minute Mason: Missouri\'s unique Masonic College (2014)','https://oneminutemason.blogspot.com/2014/12/missouris-unique-masonic-college.html')],
  conf='mixed',brick='yes',bcol='red'),

N('licking-county-tb-sanatorium-newark','Licking County TB Sanatorium (Licking County Health Department)','Newark','oh','inst','standing',40.09866,-82.44751,'site','view','drive','','1931–1932',
  'The county\'s tuberculosis sanatorium, the "TB San", built in 1931–32 for $250,000 and open to patients from September 1932 to March 1967, when rest, fresh air, food and exercise were the treatment. Afterwards it held an outpatient TB clinic, the County Home from 1969 to 1988, and county offices. The county health department moved in in 1966 and has owned the building since 2015.',
  'The old sanatorium building and a two-sided Ohio historical marker put up in 2019 by the health department and the Ohio History Connection, on Turner Road west of King Road. Interior not checked.',
  '',
  'The Licking County Health Department\'s offices, 675 Price Road. The marker stands beside Turner Road. A working public office: its hours were not checked, so look from outside.',
  [L('HMdb: Licking County TB Sanatorium / Licking County Health Department marker','https://www.hmdb.org/m.asp?m=142456')],
  brick='?'),
]

PIN_NOTES={
 'jenkins-trust-company-brooklyn':'Address lookup for 390 Gates Avenue (a point on the building); the aerial shows it on the corner building at Gates and Nostrand.',
 'western-female-high-school-baltimore':'Address lookup for 1301 McCulloh Street; the aerial shows it on the school building.',
 'duxbury-pier-light':'Wikipedia\'s coordinate; Lighthouse Friends gives the same point, and the aerial shows the tower on its ring of stones.',
 'hotel-moscow-idaho':'The National Register list\'s point, at Fourth and Main; the aerial shows it on the corner building.',
 'university-of-idaho-administration-building':'The National Register list\'s point; the address lookup for 851 Campus Drive falls 10 m away; the aerial shows it on the building.',
 'banks-arcade-new-orleans':'Address lookup for 330 Magazine Street; the aerial shows it on the street-front block, in tall buildings\' shadow.',
 'masonic-college-site-lexington-mo':'Wikipedia\'s coordinate for the Masonic College site; it falls on the small building in the middle of College Park.',
 'licking-county-tb-sanatorium-newark':'Address lookup for 675 Price Road; the aerial shows it on the main building.',
}
