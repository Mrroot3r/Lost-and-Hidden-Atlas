# December 9, 2026: places finished from the leads queue (tools/leadq.py), one batch of a scheduled leads run.
# Each lead's own row, and a video where one named the place, was a tip only: every fact below is from a source opened
# for this batch (National Register records and forms, Wikipedia read as raw text, the Fort Wayne History Center,
# HMdb, Input Fort Wayne, Spring Hill College's own page).
from data_b import N
from data_ma import W
BATCH={'key':'leads_pgkc','label':'Leads finished: Fort Wayne, Mobile, Pocahontas County, Searcy County, Warrenville','added':'2026-12-09 09:52'}

PLACES=[
N('trinity-english-lutheran-fort-wayne','Trinity English Lutheran Church','Fort Wayne','in','worship','standing',41.07735,-85.14468,'site','view','walk','','1925',
  'Fort Wayne\'s first English-speaking Lutheran congregation, the English Lutheran Church of the Holy Trinity, broke away from the German Lutherans in 1846, and in 1864 put up a brick Gothic church at Wayne and Clinton streets. Under Paul Krauss, pastor for nearly fifty years from 1920, it built the present church on West Wayne Street between Fairfield and Ewing, dedicated in 1925 and designed by B. G. Goodhue, one of the leading Gothic Revival architects. Its steeple still rings the town\'s oldest church bell, which first rang in 1837 as a call to worship and as the fire alarm.',
  'A Gothic Revival church of 1925 of pale stone, with a tall green copper spire over the crossing, green roofs and a large traceried window in the gable (a 2018 photograph on Wikimedia Commons), on the south side of West Wayne Street; the old bell hangs in the steeple. A historical marker stands on the sidewalk just west of Ewing Street. Interior not checked.',
  '',
  'An active Lutheran church in downtown Fort Wayne. A local magazine story (Input Fort Wayne, date not given) says the church opens its doors to the public from 10 a.m. to 2 p.m. Tuesday to Thursday; the church\'s own page could not be opened when this was written, so service times and visiting hours were not checked. Street parking downtown; not checked on the ground.',
  [['Fort Wayne History Center: First churches','https://historycenterfw.blogspot.com/2015/01/first-churches.html'],['HMdb: Trinity English Lutheran Church marker','https://www.hmdb.org/m.asp?m=197187'],['Input Fort Wayne: Trinity English','https://inputfortwayne.com/trinity-english-spotlight']],
  brick='no',bcol='none',arch='B. G. Goodhue',archw='Fort Wayne History Center: "Designed by B.G. Goodhue ... the church was dedicated in 1925"'),

N('sodality-chapel-spring-hill-mobile','Sodality Chapel, Spring Hill College','Mobile','al','worship','standing',30.69222,-88.13528,'site','view','walk','','1850',
  'A plain one-room frame chapel built about 1850 for the college\'s Sodality, a student society that joined the Primary Sodality of the Blessed Virgin Mary in Rome in 1849, under the first Jesuit president of Spring Hill College, Father Francis Gautrelet. When fire swept the campus in 1869, it was the one building to survive, and it is the oldest frame building left on the campus. It was listed on the National Register in 1984.',
  'A one-story gabled chapel on low brick piers, with a lower gable over the sanctuary, a double front door under a semicircular fanlight, and three windows on each side glazed in two colours, a pale greenish-blue ground with an amber cross. The Register form of 1984 found it unchanged since it was built except perhaps the rear sacristy. It stands in a landscaped spot near the shrine to St. Francis Xavier. Interior not checked.',
  '',
  'On the private campus of Spring Hill College, 4307 Old Shell Road. Whether visitors may walk the grounds was not checked; look from the campus roads. Parking was not checked on the ground.',
  [W('Sodality Chapel'),['National Register record: Sodality Chapel','https://npgallery.nps.gov/AssetDetail/NRIS/84000122'],['National Register form','https://npgallery.nps.gov/GetAsset/28c45665-3dd9-4f50-8c3b-45a586a2a06f']],
  brick='?',apart='spring-hill-college-quadrangle-mobile: a separate building and Register listing, about 200 m from the quadrangle'),

N('stewartfield-spring-hill-mobile','Stewartfield','Mobile','al','landmark','standing',30.69417,-88.14222,'site','view','walk','','1849–1850',
  'A Greek Revival raised cottage built in 1849 and 1850 as a summer house for Roger Stewart, a Scot who made a fortune in cotton in Mobile, and soon enlarged as a home, with a ballroom at the back and an oval race track in front. It passed to his widow and daughter, and Spring Hill College bought it in 1903, naming it Gonzaga Hall; for many years it held the Fine Arts Department. It was listed on the National Register in 1984, and the college now rents it out for events.',
  'A one-story frame house raised on brick piers, its plan roughly a Greek cross, with a five-bay front gallery of fluted Doric columns without bases, a delicate dentil course, and a semicircular ballroom at the back that old residents said had a "spring floor" for dancing. The circular drive in front is what is left of the race track, and the house faces down the oak-lined Avenue of the Oaks. The Register form of 1984 notes the original white-painted siding and a surviving wine cellar. Interior seen only at events.',
  '',
  'On the western edge of the private campus of Spring Hill College, 4307 Old Shell Road. The college rents the house for events (its facility rentals page); whether visitors may walk to it otherwise was not checked, so look from the campus roads. Parking was not checked on the ground.',
  [W('Stewartfield (Mobile, Alabama)'),['National Register record: Stewartfield','https://npgallery.nps.gov/AssetDetail/NRIS/84000124'],['National Register form','https://npgallery.nps.gov/GetAsset/2e29b8a1-e549-4c9e-8db8-2b4d8b407891'],['Spring Hill College: facility rentals','https://www.shc.edu/about-spring-hill-jesuit-college/spring-hill-college-administration/facility-rentals/']],
  brick='?'),

N('pocahontas-times-print-shop-marlinton','Pocahontas Times Print Shop','Marlinton','wv','industry','standing',38.223056,-80.095,'site','view','walk','','1900',
  'A one-story frame shop about 21 by 75 feet, built in 1900 for The Pocahontas Times, a weekly newspaper published since 1882. A Babcock press bought about 1911 and a paper folder were still in it in the 1970s, fed one side at a time by hand, as the Register\'s photographs of 1975 show. It was listed on the National Register in 1977.',
  'A long, plain gabled frame building of painted clapboard at 810 Second Avenue, beside the Odd Fellows lodge (a photograph on Wikimedia Commons shows an antiques sign over the door). Whether the press is still inside, and what the building is used for now, were not checked.',
  '',
  'In downtown Marlinton; look from Second Avenue. Owner and present use not checked. Street parking; not checked on the ground.',
  [W('Pocahontas Times Print Shop'),['National Register record: Pocahontas Times Print Shop','https://npgallery.nps.gov/AssetDetail/NRIS/77001379'],['National Register form and photographs','https://npgallery.nps.gov/GetAsset/15e15d4c-4222-47bb-8c1b-a3abfd4f9f92']],
  brick='no',bcol='none',apart='ioof-lodge-marlinton: next door, a separate building and Register listing'),

N('ioof-lodge-marlinton','IOOF Lodge Building, Marlinton','Marlinton','wv','civic','standing',38.223528,-80.094444,'site','view','walk','','c. 1905',
  'A two-story frame Italianate commercial building put up about 1905 by its owner, Brown McLauren Yeager, on the lots of a hotel that had burned in 1902, one of the first buildings on this side of the river. It held shops below and the Odd Fellows lodge upstairs, and at times a picture house (about 1911) and a restaurant. The Register form of 2000 says it keeps its original size and shape, with no additions. It was listed on the National Register in 2000.',
  'A two-story frame building about 106 by 56 feet at Eighth Street and Second Avenue, with attic windows across the front and painted pressed-metal siding stamped to look like brick, most of it original (Register form). Interior not checked.',
  '',
  'Privately owned; look from Second Avenue or Eighth Street. Street parking; not checked on the ground.',
  [W('IOOF Lodge Building (Marlinton, West Virginia)'),['National Register record: IOOF Lodge Building','https://npgallery.nps.gov/AssetDetail/NRIS/00000249'],['National Register form','https://npgallery.nps.gov/GetAsset/2e0a911e-532f-4673-8095-28031f71fe0c']],
  brick='?',builder='Brown McLauren Yeager',archw='National Register form: "built c. 1905 by owner Brown McLauren Yeager with an unknown architect"'),

N('pleasant-green-church-seebert','Pleasant Green Methodist Episcopal Church','Seebert','wv','worship','standing',38.141805,-80.189854,'site','view','drive','cemeteries','1888',
  'A small frame church built in 1888 for the African American community near Seebert, which it served until about 1976; it is now empty. Its burying ground behind it served the church and the local Black community. It was listed on the National Register in 2012.',
  'A one-story front-gable church of clapboard on stone piers, with a central bell tower over the entrance holding its original bell, pointed-arch windows in the tower and nine-over-six windows on the sides. "1888" is cut into the corner foundation stone at the front. Inside, the Register form records pews in six rows, wood wainscoting and a black walnut altar rail, pulpit and doors. The cemetery slopes down behind; the old parsonage stands just south.',
  '',
  'On County Route 27 (Seebert Road), about a mile northwest of Seebert and a quarter mile from US 219. The church is set 55 feet back from the road on a lawn. Owner not checked; look from the road and do not go in. Roadside parking not checked.',
  [['National Register record: Pleasant Green Methodist Episcopal Church','https://npgallery.nps.gov/AssetDetail/NRIS/12001052'],['National Register form','https://npgallery.nps.gov/GetAsset/e524db57-efb5-4627-abef-e80d484e3361']],
  brick='?',stone='1888',stonew='National Register form (2012): "1888" is inscribed into the southwest corner foundation stone on the front of the building'),

N('oak-hill-school-house-marshall','Oak Hill School House','Marshall','ar','civic','standing',35.8225,-92.73028,'area','view','drive','','c. 1934',
  'A one-room school of fieldstone built about 1934, with stone gathered by hand nearby, on the site of a frame school of 1910 in rural Searcy County. It taught the children of the district until the mid-1950s and has served since as the community\'s gathering place, for social events and church services. It was listed on the National Register in 2019.',
  'A single-story fieldstone building on a stone foundation with a corrugated metal gable roof and a gabled porch with square posts and a fieldstone knee wall at the center of the north front; the rear wall is solid stone with no windows. Inside are rows of church pews and a pulpit (Register form).',
  '',
  'At 151 Little Oak Hill Road, southwest of Marshall. A community building; look from the road. Parking not checked.',
  [W('Oak Hill School House'),['National Register record: Oak Hill School House','https://npgallery.nps.gov/AssetDetail/NRIS/100003339'],['National Register form','https://npgallery.nps.gov/GetAsset/5294b9c1-ad19-4a45-b8aa-932cac25f489']],
  brick='no',bcol='none'),

N('warren-mill-warrenville','Warren Mill','Warrenville','sc','industry','standing',33.55194,-81.80861,'site','view','drive','','1896–1898',
  'A textile mill built in 1896 to 1898 for the Warren Manufacturing Company to a design by William B. Smith Whaley, a leading architect of Southern mills. The Graniteville Mill Company bought it in 1919 and ran it until it closed in 1982. It was listed on the National Register as a district in 2016, and in September 2023 work began to turn it into apartments, keeping the two steel water towers and the brick chimney.',
  'A four-story brick main mill with one- and two-story additions, two steel water towers and a brick chimney, at South Carolina Highway 421 and Trestle Pass.',
  '',
  'Private; being made into apartments since 2023 (Wikipedia). Look from Highway 421 or Trestle Pass. Parking not checked.',
  [W('Warren Mill')],
  brick='?',arch='William B. Smith Whaley',archw='Wikipedia (Warren Mill): "a design by William B. Smith Whaley"'),
]

PIN_NOTES={
 'trinity-english-lutheran-fort-wayne':'The HMdb position of the church\'s historical marker, on West Wayne Street just west of Ewing Street; on the aerial the ring takes in a tall dark building on the street\'s south side, which fits the church.',
 'sodality-chapel-spring-hill-mobile':'The coordinate in the Wikipedia article. On the aerial it falls on a ring of trees beside a large flat-roofed building; the small chapel itself could not be picked out under the trees, so the pin marks the spot only roughly.',
 'stewartfield-spring-hill-mobile':'The coordinate in the Wikipedia article; the aerial shows a house with a circular drive in front, which fits the description.',
 'pocahontas-times-print-shop-marlinton':'The National Register list\'s coordinate.',
 'ioof-lodge-marlinton':'The National Register list\'s coordinate.',
 'pleasant-green-church-seebert':'The National Register list\'s coordinate; the aerial shows a small white building on a lawn beside the road, which fits the church.',
 'oak-hill-school-house-marshall':'The coordinate in the Wikipedia article. The aerial shows only trees and a track there, with no building to be seen, so the pin marks the area only; the address is 151 Little Oak Hill Road.',
 'warren-mill-warrenville':'The coordinate in the Wikipedia article; the aerial shows the large mill building with new white roofs.',
}
