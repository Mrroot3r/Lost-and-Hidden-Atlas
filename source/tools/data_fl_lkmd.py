# December 1, 2026: a first batch in Lake County, Florida (central Florida lakes country), the Florida county with the most
# National Register listings the Atlas lacked. Nine standing buildings in Mount Dora, Tavares, Howey-in-the-Hills,
# Fruitland Park, Umatilla, Montverde and Eustis: a Victorian hotel, a railroad depot, a courthouse museum, a pioneer
# church, a pioneer house and a mansion built in the land boom.
# Sources read in this session: the National Register record and nomination form for each (NPGallery, read with tools/form.py);
# Wikipedia articles (tools/wiki_raw.py); the operators' own pages read with tools/page.py (Lakeside Inn, Holy Trinity
# Episcopal Church, the City of Tavares history museum page, the Howey Mansion); a web search for the mansion's tour
# arrangements. Pins are Esri address points for each building's street address. Nothing was checked on the ground.
from data_b import N
from data_ma import W
BATCH={'key':'fl_lkmd','label':'Lake County, Florida: nine old buildings','added':'2026-12-01 16:31'}

PLACES=[
N('lakeside-inn-mount-dora','Lakeside Inn','Mount Dora','fl','hotel','standing',28.79819,-81.64531,'site','open','drive','','1883',
  'Built in 1883 as the Alexander House by John Alexander, John McDonald and his daughter Annie McDonald Stone, who hired Caroline Bruce to run its ten rooms. It was renamed the Lake House and then the Lakeside Inn. The Gatehouse (1908) and Sunset Cottage (1914) came later. After the Boston hotel man Archie Hulbert bought it, a three-storey centre, dining room, kitchen and circular drive were added. President Calvin Coolidge and Grace Coolidge stayed a month in the winter of 1930. The inn says it is the oldest continuously operating hotel in Florida and the last of central Florida\'s grand Victorian-era hotels. The National Register listing names Frederick Wentworth as architect and the years 1883, 1914 and 1929.',
  'Five yellow-and-white buildings on the shore of Lake Dora, with a 200-foot verandah lined with white rocking chairs, a grand lobby and stone gateposts. Which parts are original and which are later additions was not checked.',
  'Florida\'s oldest hotel still taking guests.',
  'A working hotel at 100 North Alexander Street; guests, diners and gift-shop visitors are welcome. Its dining room and tavern hours were not checked. Parking was not checked.',
  [W('Lakeside Inn (Mount Dora, Florida)'),['Lakeside Inn','https://www.lakeside-inn.com/'],['National Register record 87000481','https://npgallery.nps.gov/AssetDetail/NRIS/87000481']],
  hours='?',brick='?',arch='Frederick Wentworth',archw='National Register record, 87000481'),

N('old-acl-station-mount-dora','Old Mount Dora Atlantic Coast Line station','Mount Dora','fl','rail','standing',28.79916,-81.64590,'site','view','walk','','1915',
  'A one-storey wood-frame depot of 1915 with a hip roof, built for passengers and baggage on the Atlantic Coast Line through Mount Dora. The National Register form calls it one of the oldest wood-frame depots in Florida still on its original site, and ties it to the growth of citrus and winter tourism around the town. The freight platform was taken away and the old siding was covered with aluminium siding when the Chamber of Commerce took over the building.',
  'A small hip-roofed depot with a stepped parapet over the telegrapher\'s bay. The form says the outside kept most of its original features; the inside was changed (a drop ceiling and air conditioning were added).',
  'A 1915 depot from the citrus-and-tourist railroad days.',
  'The Mount Dora Chamber of Commerce owned the building when it was listed in 1992 (341 Alexander Street). Its present use and any opening hours were not checked; look at it from the street.',
  [['National Register record 92000099','https://npgallery.nps.gov/AssetDetail/NRIS/92000099']],
  brick='no',bcol='none'),

N('old-lake-county-courthouse-tavares','Old Lake County Courthouse and museum','Tavares','fl','civic','standing',28.80203,-81.73010,'site','open','drive','','1923–1926',
  'A five-storey Neo-Classical Revival county courthouse of brick, designed by Alan J. Macdonough, with colossal Ionic columns, pilasters and keystone arched windows. The Register form dates the building to 1923–1926; Wikipedia says 1922. Inside is a two-storey lobby with patterned tile floors, ornate ceiling moldings and a ceramic dado. A flag-base monument of 1937 stands on the grounds. Part of the building now holds the Lake County Historical Museum.',
  'The columned front, the tiled two-storey lobby and the first-floor museum of county history. Which interior rooms the public sees was not checked.',
  'A county seat built like a temple.',
  'The City of Tavares runs the history museum on the first floor, 315 West Main Street; its page gives the open days and hours below. Admission and parking were not checked.',
  [W('Old Lake County Courthouse (Florida)'),['City of Tavares: History Museum','https://tavaresfl.gov/1271/History-Museum'],['National Register record 98001199','https://npgallery.nps.gov/AssetDetail/NRIS/98001199']],
  hours='Tuesday, Thursday and Friday 10 a.m. to 2 p.m.',brick='?',arch='Alan J. Macdonough',archw='National Register form: "designed by Alan J. Macdonough"'),

N('howey-mansion-howey-in-the-hills','Howey Mansion','Howey in the Hills','fl','landmark','standing',28.72326,-81.77519,'site','open','drive','','1925–1927',
  'The house of William J. Howey, who bought a large tract in Lake County in 1916 and founded Howey-in-the-Hills as a citrus-growing town. It was designed by the New York architect Katharine Cotheal Budd, who is said in the Register form to have built or altered seventy-two Hostess Houses across the country. The 20-room Mediterranean Revival house has pale pink-beige stucco, a red-brown tile roof and a two-storey bas-relief entrance. It was put up for sale in 2017 and bought by two brothers who have been restoring it as an events venue.',
  'Stucco walls with arched openings and a carved two-storey frontispiece, with a service wing built to match. How much of the 1920s interior survives was not checked.',
  'A pink Mediterranean villa among the citrus groves.',
  'Privately owned and run as a wedding and event venue at 1001 North Citrus Avenue. Its own page says historic tours are by reservation only, booked through its tours and events page; a web search result gave 20 people a tour and weekday 11 a.m. tours, which was not confirmed on the page. Parking was not checked.',
  [W('Howey Mansion'),['The Howey Mansion','https://thehoweymansion.com/present.html'],['National Register record 83001426','https://npgallery.nps.gov/AssetDetail/NRIS/83001426']],
  hours='Historic tours by reservation only',brick='no',bcol='none',arch='Katharine Cotheal Budd',archw='National Register record, 83001426'),

N('holy-trinity-episcopal-fruitland-park','Holy Trinity Episcopal Church','Fruitland Park','fl','worship','standing',28.87634,-81.91699,'site','open','drive','','1888',
  'A small Carpenter Gothic church built for an English colony of about 80 settlers who came to the Zephyr Lake country in the 1880s. The parish was founded in December 1886; the church was built in 1888 on an acre bought from Sam Tanner, and its first service was on December 2, 1888. The lych gate at the entrance dates from 1889. The 1974 Register form calls it "Florida Gothic" and says the building survives unchanged as one of the finest rural Anglican churches in the state. Sources differ on what it cost ($2,150 in one, $2,500 in another).',
  'Tall stained glass windows with pointed arches, and a lych gate (a roofed gateway where a coffin rests) at the grounds\' entrance. The furnishings were not checked.',
  'An English colony\'s church in the Florida scrub, with its lych gate.',
  'Still a parish church at 2201 Spring Lake Road. Its own page gives Sunday services at 8:00 a.m. (Rite 1) and 10:30 a.m. (Rite 2). Parking was not checked.',
  [W('Holy Trinity Episcopal Church (Fruitland Park, Florida)'),['Holy Trinity: history','https://holytrinityfp.com/history'],['Holy Trinity Episcopal Church','https://holytrinityfp.com/']],
  hours='Sunday services 8:00 and 10:30 a.m.',brick='no',bcol='none'),

N('umatilla-methodist-church','Methodist Episcopal Church, South, at Umatilla','Umatilla','fl','worship','standing',28.92755,-81.67006,'site','open','drive','','1922',
  'A one-storey brick church of 1922 designed by the local architect Ira A. Rice, who mixed Gothic, Classical, Prairie and Italian Renaissance details. It has two entry towers, a pedimented front with two classical columns, sculpted gable parapets and stained glass in the pointed windows. The builders kept the frame shell of the congregation\'s 1886 church (a gabled frame building with a belfry) inside the Sunday school wing at the north end. A later addition and a picnic shelter are not part of the listing.',
  'The stained glass windows and cast-concrete lintels of the 1922 part. The inside was not checked.',
  'A 1922 brick church built around its 1886 frame predecessor.',
  'Now the First United Methodist Church of Umatilla, 100 West Guerrant Street. Services were not checked, so no hours are given. Parking was not checked.',
  [['National Register record 99001707','https://npgallery.nps.gov/AssetDetail/NRIS/99001707']],
  hours='?',brick='?',arch='Ira A. Rice',archw='National Register form, 99001707'),

N('harper-house-montverde','Harper House','Montverde','fl','landmark','standing',28.59886,-81.66726,'site','view','drive','','about 1880',
  'The oldest building in Montverde, put up about 1880 and bought in 1885 by Reuben Wyatt Harper, who used it as a store and the town\'s first post office. After his marriage in 1892 he made it the family home. Harper ran a citrus packing house and general store, gave land to bring the Tavares and Gulf Railroad to town, helped found the Montverde School and sat on the city council. It is the only building left that is tied to him and is still owned by his descendants.',
  'A two-storey frame house with a steep front gable, a wrap-around veranda, two-over-two sash windows and a second-floor sleeping porch at the rear, on brick piers. The form says it keeps its late-1800s character to a high degree.',
  'The first post office of Montverde, still in the family.',
  'A private home at 17408 East Porter Avenue, owned by Harper\'s descendants: look at it from the street and do not go onto the property. Parking was not checked.',
  [['National Register record 04000969','https://npgallery.nps.gov/AssetDetail/NRIS/04000969']],
  brick='no',bcol='none'),

N('witherspoon-lodge-mount-dora','Witherspoon Lodge No. 111','Mount Dora','fl','civic','standing',28.80954,-81.63844,'site','view','drive','','1921',
  'A frame Masonic hall of 1921 in the East Town neighbourhood, built by Mount Dora\'s African American residents. It belongs to the Prince Hall Masons under the Most Worshipful Union Grand Lodge of Florida and is one of the oldest Black Masonic lodges in the state. Between 1922 and 1926 it also served as a school while the nearby Milner Rosenwald Academy was being developed. The Register form describes a rectangular wood building with a front-facing gable, drop siding and a crimped-metal roof, on concrete-block piers. The form gives its address as both 1410 and 1470 North Clayton Street.',
  'A plain gabled frame hall with corner boards and one-over-one windows. The inside was not checked.',
  'A Black fraternal hall that doubled as a schoolhouse.',
  'Owned and used by the lodge; its meetings are not open to the public. Look at it from North Clayton Street (the form gives two house numbers, 1410 and 1470). Parking was not checked.',
  [['National Register record 09000346','https://npgallery.nps.gov/AssetDetail/NRIS/09000346']],
  brick='no',bcol='none'),

N('clifford-house-eustis','Clifford House','Eustis','fl','landmark','standing',28.85794,-81.68609,'site','view','drive','','1911',
  'The Register form for the Clifford-Taylor House, on North Bay Street by Lake Eustis, says it was finished in 1911 for Unity Clifford by her husband, a pioneer of Eustis who had homesteaded by Lake Woodward in 1875, built a store in 1881 and helped found one of the town\'s first three churches. The form blames the freezes of 1894 and 1895 for the delay in building it. He died in 1919, and in 1974 it was still in his family. The form says it survived unchanged on its original site, one of the few turn-of-the-century houses of its kind left in Eustis.',
  'A hip-roofed frame house with a two-storey pedimented portico on Doric columns, a balcony inside the portico, and a one-storey porch that runs along the front and down the east side. The roof was covered in asbestos shingles when it was listed in 1974; its condition now was not checked.',
  'The founder\'s house by the lake, built after two freezes.',
  'A private house at 536 North Bay Street. Look at it from the street. Parking was not checked.',
  [['National Register record 75000559','https://npgallery.nps.gov/AssetDetail/NRIS/75000559']],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'lakeside-inn-mount-dora':'Esri address point for 100 North Alexander Street.',
 'old-acl-station-mount-dora':'Esri address point for 341 Alexander Street.',
 'old-lake-county-courthouse-tavares':'Esri address point for 315 West Main Street.',
 'howey-mansion-howey-in-the-hills':'Esri address point for 1001 North Citrus Avenue.',
 'holy-trinity-episcopal-fruitland-park':'Esri address point for 2201 Spring Lake Road.',
 'umatilla-methodist-church':'Esri address point for 100 Guerrant Street.',
 'harper-house-montverde':'Esri address point for 17408 Porter Avenue.',
 'witherspoon-lodge-mount-dora':'Esri address point for 1410 North Clayton Street.',
 'clifford-house-eustis':'Esri address point for 536 North Bay Street.',
}
