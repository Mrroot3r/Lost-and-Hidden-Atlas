# Leads queue, December 9, 2026: six places from the leads list and the video names, each from sources read for it.
from data_b import N
from data_ma import W

BATCH={'key':'leads_zqrd','label':'Leads: a clothing store, a cinema, a Masonic theatre, a cathedral, a university tower, a hotel','added':'2026-12-09 19:52'}

PLACES=[
N('samuel-i-fox-building-san-diego','Samuel I. Fox Building (Lion Clothing Company)','San Diego','ca','civic','standing',32.71555,-117.1595,'site','view','walk','','1929',
  'Samuel Fox took over the Lion Clothing Company, founded in 1886 by his brother-in-law Isaac Kuhn, and in 1929 built this four-storey store for it at Sixth Avenue and Broadway, to plans by William Templeton Johnson, the architect of the San Diego Trust and Savings Bank across Broadway. It cost $500,000 and was finished before the stock market crash. The Lion was later sold to Cluett Peabody and in the 1970s to Marci\'s Women\'s Stores; the upper floors are now 23 lofts.',
  look='A mix of Mission Revival and Mediterranean work: cast iron grilles, carved terra cotta panels between the third and fourth floors, heraldic lions in full relief, carved corbels and an overhanging tile roof. Inside there were 16-foot ceilings, walnut window frames and oak panelling. A Gaslamp Quarter plaque by the entrance tells its story. A restaurant has the ground floor; interior not otherwise checked.',
  accn='Private lofts above a ground-floor restaurant, at the south-west corner of Sixth Avenue and Broadway in downtown San Diego. Seen from the public sidewalks; street parking and garages nearby.',
  links=[['San Diego Jewish World (from the Gaslamp Gazette, April 2018): A Gaslamp Tale of Fox and Lion','https://www.sdjewishworld.com/?p=107864'],
         ['Pacific Coast Architecture Database: Lion Clothing Store #2','https://pcad.lib.washington.edu/building/997'],
         ['Cool San Diego Sights: the Samuel I. Fox Building','https://coolsandiegosights.com/2020/07/31/san-diegos-historic-samuel-i-fox-building']],
  brick='no',bcol='maybe',arch='William Templeton Johnson',archw='Gaslamp Gazette (Sandee Wilhoit, 2018) and the Pacific Coast Architecture Database both name William Templeton Johnson'),

N('luna-theater-clayton-nm','Luna Theater (Mission Theater)','Clayton','nm','civic','standing',36.45122,-103.18515,'site','open','drive','','1916',
  'A store of the Herzstein family burned on Main Street in 1915, and Morris Herzstein rebuilt the site as a store and a picture house together. The Mission Theater opened in February 1916; Gibraltar Enterprises bought it in 1935, renamed it the Luna and gave it a new marquee and neon sign. The Leighton family owned it from 1984, and Clayton MainStreet bought it in 2009. It still shows films, and was listed on the National Register in 2007.',
  look='A Mission Revival front of brick walls faced with pebble-dash stucco, the 1935 marquee and the winking man-in-the-moon neon sign (restored in 2009) over a recessed entry; the adjoining store front at 6 Main Street was built with it. The auditorium has no balcony, seats about 375 on a sloping floor, and keeps 1930s furnishings and seats with Art Deco mouldings (Register form). A marker stands outside.',
  accn='A working one-screen cinema at 4 Main Street in Clayton, run by Clayton MainStreet; across the street from the Hotel Eklund. Street parking on Main Street. Show times were not found on a page that could be read; the theatre\'s own site refused the request.',
  hours='?',
  links=[W('Luna Theater'),
         ['National Register form, Luna Theater (2007)','https://npgallery.nps.gov/GetAsset/fcf48632-5941-4111-9773-93f6e6365cdc'],
         ['Cinema Treasures: Luna Theater','https://cinematreasures.org/theaters/8801'],
         ['New Mexico Magazine: historic movie theaters','https://www.newmexicomagazine.org/blog/post/historic-movie-theaters-new-mexico/'],
         ['HMdb: The Luna Theatre Complex','https://www.hmdb.org/m.asp?m=292894']],
  brick='no',bcol='maybe'),

N('masonic-temple-temple-theater-tacoma','Masonic Temple Building and Temple Theater (Landmark Convention Center)','Tacoma','wa','civic','standing',47.26279,-122.44558,'site','view','walk','','1927',
  'A Masonic meeting hall with a theatre in it, built in 1927 to designs by the Tacoma architect Ambrose J. Russell in a Renaissance Revival manner. The theatre was known in turn as the Temple, Heilig\'s and John Hamrick\'s Temple Theater. Local lodges met there for many years; none do now, and the building is a catering and convention hall, the Landmark Convention Center. It was listed on the National Register in 1993.',
  look='The building from St. Helens Avenue. Interior not checked; the inside is seen only at events held there.',
  accn='A privately run event and convention hall at 47 St. Helens Avenue, Tacoma, open for booked events only. Seen from the public street. No public hours were read.',
  links=[W('Masonic Temple Building-Temple Theater'),
         ['National Register record 93000357','https://npgallery.nps.gov/AssetDetail/NRIS/93000357']],
  brick='?',arch='Ambrose J. Russell',archw='National Register record 93000357 names Russell, Ambrose J.; Wikipedia credits him with the hall and theatre'),

N('cathedral-of-the-rockies-boise','Cathedral of the Rockies (Boise First United Methodist Church)','Boise','id','worship','standing',43.62263,-116.20232,'exact','open','walk','','1960',
  'Boise\'s first Methodist church was founded in 1872, met first at 8th and Bannock and moved to 10th and State in 1902. The present church in the North End opened in 1960, a cross-shaped Gothic Revival building by Harold E. Wagoner and Jedd Jones. Senator Frank Church\'s funeral was held there in 1984. A stained-glass panel of Robert E. Lee was taken out in 2021 and replaced with one of Bishop Leontine T. Kelly.',
  look='A Gothic Revival church on a cross plan. Inside, many tall stained-glass windows with Bible stories and figures from American history, a large window behind the altar, and a rose window over the choir loft, the best loved of the glass (Idaho Architecture Project).',
  accn='An active United Methodist church at 717 North 11th Street, Boise; anyone may come to its Sunday services. Street parking in the North End.',
  hours='Sundays: services 9 and 11 a.m. (classic) and 10 a.m. (contemporary)',
  links=[W('Cathedral of the Rockies'),
         ['Idaho Architecture Project: Cathedral of the Rockies','https://www.idahoarchitectureproject.org/properties/cathedral-of-the-rockies/'],
         ['Cathedral of the Rockies: services','https://www.cathedraloftherockies.org/']],
  brick='?',arch='Harold E. Wagoner; Jedd Jones',archw='Idaho Architecture Project: "The architects of the cathedral were Harold E. Wagoner and Jedd Jones"'),

N('roger-gaudry-building-montreal','Roger-Gaudry Building, Université de Montréal','Montreal','qc','civic','standing',45.50263,-73.61458,'site','view','walk','','1928–1943',
  'The first building the Université de Montréal put up after it became independent of Laval University in 1920. Ernest Cormier, architect and engineer, designed it, and it went up in two phases from 1928 to 1943 on the north-west slope of Mount Royal. It joins a Beaux-Arts plan, a long axis with wings in mirror image, to a concrete frame, spare masonry walls and stylised geometric ornament of the Art Deco years, under a central tower 82 metres high. It became a National Historic Site of Canada in 2017.',
  look='The 22-storey central tower with wings of six to eight storeys, a small bell tower on the west gable and a stepped tower at the east end over the lecture halls. A monumental stair leads to a granite landing and three great doors. The Hall of Honour and the main lecture hall inside are Art Deco rooms (Parks Canada); interior visiting not checked.',
  accn='A working university building at 2900 Édouard-Montpetit Boulevard, on the Université de Montréal campus. Seen from the campus paths and the boulevard; the Université-de-Montréal and Édouard-Montpetit Metro stations are close by.',
  links=[['Parks Canada: Roger Gaudry Building National Historic Site','https://parks.canada.ca/culture/designation/lieu-site/pavillon-roger-gaudry-building'],
         ['Canada\'s Historic Places: Roger-Gaudry Building','https://historicplaces.ca/en/rep-reg/place-lieu.aspx?id=23675']],
  brick='no',bcol='maybe',arch='Ernest Cormier',archw='Parks Canada and Canada\'s Historic Places: "designed by architect and engineer Ernest Cormier"'),

N('stillwell-hotel-los-angeles','Stillwell Hotel','Los Angeles','ca','hotel','standing',34.04482,-118.25864,'site','view','walk','','1912',
  'A downtown hotel built in 1912 at 838 South Grand Avenue to designs by the Los Angeles firm of Kysor and Noonan (Charles Henry Kysor and Frederick B. Noonan). Its front was repainted in 2012. That is all the sources read say of it; its later history is not checked.',
  look='The 1912 hotel front on Grand Avenue. Interior not checked.',
  accn='At 838 South Grand Avenue, downtown Los Angeles; seen from the public sidewalk. Whether it still takes guests was not checked on a page of its own.',
  links=[['Pacific Coast Architecture Database: Stillwell Hotel','https://pcad.lib.washington.edu/building/21143']],
  brick='?',arch='Kysor and Noonan',archw='Pacific Coast Architecture Database: designers Kysor and Noonan (Charles Henry Kysor; Frederick B. Noonan)'),
]

PIN_NOTES={
 'samuel-i-fox-building-san-diego':'Street-corner geocode for Sixth Avenue and Broadway, set at the south-west corner, where the sources place the building; the aerial shows the pin on a four-storey block with a tile roof edge at that corner.',
 'luna-theater-clayton-nm':'HMdb position of the marker at 4 Main Street, beside the theatre; the aerial shows the pin on the Main Street block of stores.',
 'masonic-temple-temple-theater-tacoma':'Address point for 47 St. Helens Avenue from the geocoder. The aerial shows the pin on the building.',
 'cathedral-of-the-rockies-boise':'Address point for 717 North 11th Street from the geocoder. The aerial shows the pin on the building.',
 'roger-gaudry-building-montreal':'Address point for 2900 Édouard-Montpetit Boulevard from the geocoder; the aerial shows the pin on the central block of a large campus building.',
 'stillwell-hotel-los-angeles':'Address point for 838 South Grand Avenue from the geocoder. The aerial shows the pin on the building.',
}
