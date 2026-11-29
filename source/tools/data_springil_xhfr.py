# November 29, 2026: Springfield, Illinois, from the names in one walk-through video of the city's old buildings.
# The video was only a list of names to look up; every fact here comes from a source opened while writing:
# Wikipedia read as raw text, the National Register records, SangamonLink (the Sangamon County Historical
# Society's site), Illinois Times, and the pages of the Governor's Mansion, the Lincoln Presidential Library,
# the Illinois State Fair, the cathedral parish and First Presbyterian Church.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
DT='Downtown Springfield: street parking and paid lots and garages nearby; which is closest was not checked. '
NR=lambda r: L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+r)
SL=lambda t,p: L('SangamonLink: '+t,'https://sangamoncountyhistory.org/?p='+p)

BATCH={'key':'springil_xhfr','label':'Springfield, Illinois','added':'2026-11-29 09:33'}

PLACES=[
N('christ-episcopal-church-springfield-il','Christ Episcopal Church','Springfield','il','worship','standing',39.79740,-89.64760,'exact','view','walk','','1888',
  'A Richardsonian Romanesque church of rusticated stone, built in 1888 to designs by Bullard & Bullard. The businessmen George H. Webster and Charles Ridgely helped pay for it on condition that it always hold a low church service, and it is now the only low church parish in the Episcopal Diocese of Springfield. A parish house was added in 1914 and a Sunday school building in 1950. It was listed on the National Register in 1980.',
  'Rough-faced stone walls and a rounded chancel; the stained glass windows are the thing to see. Interior not checked.',
  '',
  'An active parish at 611 East Jackson Street; look from the street. Its own page with service times was not found (a site of the same name belongs to Christ Episcopal Church in Springfield, Missouri). '+DT,
  [W('Christ Episcopal Church (Springfield, Illinois)'),NR('80001410')],
  brick='?',hours='?',arch='Bullard & Bullard',archw='National Register record'),

N('cathedral-immaculate-conception-springfield-il','Cathedral of the Immaculate Conception','Springfield','il','worship','standing',39.79373,-89.64882,'exact','open','walk','','1927–1928',
  'The seat of the Catholic Diocese of Springfield in Illinois. The diocese moved its seat here from Alton in 1923 and needed a larger church; the cornerstone was laid on August 14, 1927 and the cathedral was dedicated on October 14, 1928, under Bishop James Aloysius Griffin. It replaced the city\'s first Church of the Immaculate Conception, in use from 1858 to 1928.',
  'A classical front in a modified Greek Revival style, faced with Kasota limestone, a golden stone quarried at Mankato, Minnesota. The complex holds the diocese\'s offices and an elementary school at its south end. Inside, which anyone may see at Mass, was not described by the sources read.',
  '',
  'Active cathedral parish at 524 East Lawrence Avenue; Mass times are on the parish page, which says they can change for holidays. '+DT,
  [W('Cathedral of the Immaculate Conception (Springfield, Illinois)'),L('Cathedral parish: liturgical schedule','https://spicathedral.org/about/liturgical-schedules/')],
  brick='?',hours='Mass Saturday 8 a.m. and 4 p.m.; Sunday 7 a.m., 10 a.m. and 5 p.m.; Monday to Friday 7 a.m. and 5:15 p.m.'),

N('first-presbyterian-church-springfield-il','First Presbyterian Church','Springfield','il','worship','standing',39.79864,-89.64697,'exact','open','walk','','1866–1868',
  'The congregation the Lincoln family attended while they lived in Springfield; it dates from 1828. Its present church, at Seventh Street and Capitol Avenue, was built for the Third Presbyterian Church: the cornerstone was laid in 1866 and it was dedicated in 1868, and First Presbyterian bought it in 1872. Lincoln never saw this building, but Mary Todd Lincoln\'s funeral was held here on July 19, 1882.',
  'The church has seven Tiffany windows, the first, the Angel of the Resurrection, put in in 1895. The chancel was remodelled in 1940, and the organ case is in a late Renaissance style.',
  'Lincoln\'s congregation, with seven Tiffany windows.',
  'Active church at 321 South Seventh Street; anyone may come to services. The church says visitors can park on Sunday mornings and in the evenings in the Federal Courthouse alley spaces, except on August 1 and 2. '+DT,
  [W('First Presbyterian Church (Springfield, Illinois)'),L('First Presbyterian Church: home page','https://www.lincolnschurch.org/'),L('First Presbyterian Church: history','https://www.lincolnschurch.org/history')],
  brick='?',hours='Sunday worship 10:45 a.m. (and 9 a.m. online); Wednesday service 5:30 p.m.'),

N('illinois-governors-mansion-springfield','Illinois Governor\'s Mansion','Springfield','il','landmark','standing',39.79633,-89.65009,'exact','open','walk','','1855',
  'The official home of the governor of Illinois, an Italianate house designed by the Chicago architect John M. Van Osdel and finished in 1855; Governor Joel Matteson opened it on January 10, 1856. It is one of the three oldest governor\'s mansions in the United States still lived in, and alterations in 1898 gave the outside its neoclassical touches. It was listed on the National Register in 1976.',
  'Still used for state dinners and meetings, it is also shown as a house museum, its rooms kept in the style of the 19th century; a visitor center was added in the last renovation.',
  '',
  'Owned by the State of Illinois, at 410 East Jackson Street. Free guided tours, booked at least 24 hours ahead through the mansion\'s page; adults need an ID. In November and December 2026 the mansion was closed for decorating and offered free 30-minute holiday tours instead, with the usual tours to come back in January 2027. Other sources read in November 2026 gave the usual tours as Friday to Sunday at 1:45 and 3 p.m., but the mansion\'s own page did not give times. '+DT,
  [W('Executive Mansion (Springfield, Illinois)'),NR('76000728'),L('Illinois Governor\'s Mansion: planning your visit','https://governorsmansion.illinois.gov/visit.html')],
  brick='?',hours='Guided tours by free reservation, booked 24 hours ahead; holiday tours only in November and December, usual tours from January 2027',arch='John M. Van Osdel',archw='Wikipedia; National Register record'),

N('st-nicholas-hotel-springfield-il','St. Nicholas Hotel','Springfield','il','hotel','standing',39.80249,-89.65033,'exact','view','walk','','1855; 1910; 1924',
  'A hotel at 400 East Jefferson Street that began in a building of 1855; an annex was added in 1910 and the present Georgian Revival main building, designed by H. L. Stevens & Co. of New York, went up in 1924. It was then the second-tallest building in Springfield after the Capitol, and legislators did much of their business there. Its visitors included three presidents, Truman, Eisenhower and Kennedy, and Secretary of State Paul Powell lived in it; after his death in 1970 about $750,000 in cash was found in his suite. It was listed on the National Register in 1983 and is now apartments.',
  'A tall classical-revival front on Jefferson Street. Now apartments: look from the street.',
  'The hotel where $750,000 was found in shoeboxes.',
  'Private apartment building; look from the sidewalk. '+DT,
  [W('St. Nicholas Hotel (Springfield, Illinois)'),NR('83000336')],
  brick='?',hours='',arch='H. L. Stevens & Co.',archw='National Register record'),

N('leland-hotel-springfield-il','Leland Hotel','Springfield','il','hotel','standing',39.79849,-89.64828,'exact','view','walk','','1867; 1911',
  'A hotel on the northwest corner of Sixth Street and Capitol Avenue that served Springfield for 103 years. The first Leland opened in January 1867 (Wikipedia gives it as built from 1864 to 1867); a fire on March 26, 1908 destroyed its top two floors and badly damaged the rest, and an eight-story Leland, the building that stands, opened on August 12, 1911. The Franklin Life Insurance Company was founded at a meeting in the hotel in 1884, and the horseshoe sandwich, a Springfield dish, was first served here in 1928. It closed as a hotel in 1970; from 1972 its lower floors were classrooms for Sangamon State University and its upper ones offices of the Illinois Commerce Commission, which is there now.',
  'An eight-story hotel block of 1911 at the corner. Offices now: look from the street.',
  'Birthplace of the horseshoe sandwich.',
  'State offices (the Illinois Commerce Commission), at the northwest corner of Sixth Street and Capitol Avenue; look from the street. '+DT,
  [W('Leland Hotel (Springfield, Illinois)'),SL('Leland Hotel','8661'),L('Illinois Times: Temples in ruins (2011)','https://www.illinoistimes.com/news-opinion/temples-in-ruins-11441167/')],
  brick='?',hours='',conf='mixed'),

N('springfield-union-station-il','Springfield Union Station','Springfield','il','rail','standing',39.80377,-89.64855,'exact','view','walk','stations','1897–1898',
  'A Richardson Romanesque station of 1897 and 1898, designed by the Illinois Central Railroad\'s chief architect Francis T. Bacon and shared by several railroads, the Illinois Central chief among them. It opened on January 2, 1898 and served trains until 1971. Its 110-foot clock tower lost its hands in 1936 and was taken down to the base in 1946. Restored for $12.5 million, with the tower rebuilt, it reopened in 2007 as part of the Abraham Lincoln Presidential Library and Museum; it was listed on the National Register in 1978.',
  'The rebuilt clock tower and the Romanesque arches face Madison Street, beside Union Square Park.',
  'A station whose clock tower came back after sixty years.',
  'Owned by the State of Illinois, at 500 East Madison Street, across from the Lincoln Presidential Museum. The museum\'s page said in November 2026 that Union Station is not open to the public; look from the street or from Union Square Park, which the museum gives as open 8 a.m. to 10 p.m. daily. The museum\'s garage is at Sixth and Madison Streets, entered from Sixth.',
  [W('Springfield Union Station (Illinois)'),NR('78001189'),L('Lincoln Presidential Library: cost of admission','https://presidentlincoln.illinois.gov/visit/plan-your-visit/cost/'),L('Lincoln Presidential Library: hours','https://presidentlincoln.illinois.gov/hours-of-operation/'),L('Lincoln Presidential Library: directions and parking','https://presidentlincoln.illinois.gov/visit/directions-parking')],
  brick='?',hours='',arch='Francis T. Bacon',archw='Wikipedia; National Register record'),

N('illinois-state-fairgrounds-springfield','Illinois State Fairgrounds','Springfield','il','amuse','standing',39.83612,-89.64083,'area','view','walk','','1894',
  'The State Fair chose Springfield as its home in January 1894, after forty years of moving among a dozen cities. The cornerstone of the Exposition Building was laid on July 4, 1894 and it was first used at the 1895 fair; it is the oldest building on the grounds. The Coliseum followed in 1901, and the cattle barns and show pavilion in 1928 and 1931. The 366 acres were listed on the National Register as a historic district in 1990, its architect given as Charles Herrick Hammond. Much has been lost: the domed building linked to the Exposition Building by a covered walkway burned in 1917. A tower of Machinery Hall fell while it was being built in 1895.',
  'The Exposition Building of 1894, the Coliseum of 1901 and the barns and pavilions of the late 1920s, around a 13,000-seat grandstand and a racetrack.',
  '',
  'State-owned grounds, at Sangamon Avenue and Peoria Road. The State Fair is held each August and other shows and races through the year; when the grounds are open to walk in outside events was not checked.',
  [W('Illinois State Fairgrounds'),NR('90000720'),SL('Illinois State Fair','1973'),L('Illinois State Fair: Exposition Building','https://statefair.illinois.gov/non-fair-events/facilities/building/exposition-building.html')],
  brick='?',hours='',arch='Charles Herrick Hammond',archw='National Register record'),

N('franklin-life-building-springfield-il','Franklin Life Insurance Building','Springfield','il','civic','standing',39.79300,-89.64780,'site','view','walk','','1913',
  'The Franklin Life Insurance Company, founded in 1884, left its crowded downtown building of 1893 for a new headquarters on Sixth Street between Lawrence Avenue and Cass Street, eight blocks south. George H. Helmle designed it as a steel-and-limestone block with Corinthian columns modelled on the Temple of Olympian Zeus in Athens, and it opened in 1913. Office towers were added in 1948 and 1952 and a four-story building facing Seventh Street in 1964, under a statue of Benjamin Franklin. The state bought the complex in 2009 and the Illinois State Police moved in.',
  'The colonnaded front of 1913 on Sixth Street, with the later towers behind. Offices: look from the street.',
  'An insurance company\'s temple of 1913.',
  'State offices (the Illinois State Police headquarters) at Sixth Street and Lawrence Avenue; look from the street. '+DT,
  [SL('Franklin Life Insurance Co.','2207'),L('Illinois Times: Temples in ruins (2011)','https://www.illinoistimes.com/news-opinion/temples-in-ruins-11441167/')],
  brick='?',hours='',arch='George H. Helmle',archw='Illinois Times, 2011'),
]

PIN_NOTES={
 'christ-episcopal-church-springfield-il':'The address, 611 East Jackson Street, from the ArcGIS geocoder. The aerial shows the pin on the church building.',
 'cathedral-immaculate-conception-springfield-il':'The address, 524 East Lawrence Avenue, from the ArcGIS geocoder. The aerial shows the pin on a large building with a green roof facing Lawrence Avenue.',
 'first-presbyterian-church-springfield-il':'The Wikipedia coordinate for the church at Seventh Street and Capitol Avenue. The aerial shows the pin on the church building at the corner.',
 'illinois-governors-mansion-springfield':'The address, 410 East Jackson Street, from the ArcGIS geocoder. The aerial shows the pin on the mansion, with its oval drive in front.',
 'st-nicholas-hotel-springfield-il':'The address, 400 East Jefferson Street, from the ArcGIS geocoder. The aerial shows the pin on the tall hotel block.',
 'leland-hotel-springfield-il':'The northwest corner of Sixth Street and Capitol Avenue, which SangamonLink gives. The address 527 East Capitol Avenue, from the ArcGIS geocoder, falls on a tall corner block that the aerial shows; not checked from the ground.',
 'springfield-union-station-il':'The address, 500 East Madison Street, from the ArcGIS geocoder. The aerial shows the pin on the red-roofed station north of Union Square Park.',
 'illinois-state-fairgrounds-springfield':'The National Register list coordinate for the district. The aerial shows it on the racetrack in the middle of the grounds; the Exposition Building was not picked out.',
 'franklin-life-building-springfield-il':'Sixth Street south of Lawrence Avenue, the site the sources give. The aerial shows the pin on the west side of a large office complex on the east side of the street; which part is the 1913 building was not picked out.',
}
