# December 22, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Six places added: the old Kansas City Public Library at Ninth and Locust; the Denver Municipal Auditorium
# (Ellie Caulkins Opera House); the Thompson Block, Portland, Maine; the Aaron Haines Family Cemetery,
# Haines Falls, New York; and the two Dock Hill Road stone arch bridges at Cornwall-on-Hudson, New York.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_dqjm','label':'Leads settled: an 1897 library, Denver\'s 1908 auditorium, a Portland block, a Catskill family cemetery and two stone arches','added':'2026-12-22 12:53'}

PLACES=[
N('kansas-city-public-library-1897-ninth-locust','Old Kansas City Public Library (Ninth and Locust)','Kansas City','kcmo','library','standing',39.10369,-94.57689,'exact','view','walk','','1895–1897, 1917–1918',
  "Built from 1895 to 1897 as the Kansas City Public Library, with the Board of Education also housed in it, and enlarged to the north in 1917 and 1918. The city's marker names the architects as William F. Hackney, Charles A. Smith and Adriance Van Brunt. Besides the books it held science and art collections, which grew into the Nelson Gallery and the Kansas City Museum. The library had moved here from Eighth and Oak and stayed until its new main library at Twelfth and Oak opened in 1960, the library's own history says. It is on the National Register (1977) and is a Kansas City landmark.",
  look="A Second Renaissance Revival building of grey limestone over a rusticated granite base on the north-east corner of Ninth and Locust, with loggias on the second storey and a frieze carved with the names of American authors and statesmen (the Register form and the city's marker). The east side, away from the streets, is yellow brick, and red brick shows under the 1917 addition there. The marker stands at the south-west corner. HMdb's photograph of 2019 says the building then housed an insurance company. Interior not checked.",
  hook='Kansas City\'s art museum and science museum both began in this library.',
  accn="Privately used office building at 500 East 9th Street, downtown; seen from the public sidewalks of Ninth and Locust. Street parking and downtown garages nearby. Whether visitors may go in was not checked.",
  links=[L('National Register record 77000807','https://npgallery.nps.gov/AssetDetail/NRIS/77000807'),L('Missouri State Historic Preservation Office: Register nomination','https://mostateparks.com/sites/g/files/zuston361/files/media/pdf/2025/02/kansas-city-public-library.pdf'),L('HMdb: Kansas City Public Library Building marker','https://www.hmdb.org/m.asp?m=252079'),L('Kansas City Public Library: library history','https://kclibrary.org/library-history')],
  arch='William F. Hackney; Charles A. Smith; Adriance Van Brunt',archw='The Kansas City Landmarks Commission marker (HMdb): "Architects: William F. Hackney, Charles A. Smith and Adriance Van Brunt"; the Register record gives "Hackney, W.F. et al."',
  brick='some',bcol='mixed'),

N('denver-municipal-auditorium-ellie-caulkins','Denver Municipal Auditorium (Ellie Caulkins Opera House)','Denver','co','theatre','standing',39.74472,-104.99833,'site','open','walk','','1907–1908',
  "Denver's Municipal Auditorium, designed by the city's building inspector and architect Robert Willison, had its cornerstone laid in 1907 and opened in July 1908 in time for the Democratic National Convention that nominated William Jennings Bryan; the Denver Architecture Foundation gives the opening as July 5, Wikipedia as July 7. A movable proscenium let it be a theatre of about 3,300 seats or an arena of 12,000. The arena half, rebuilt in 1953, was pulled down in 1990 for the Temple Buell Theatre, and the 1908 auditorium's shell was rebuilt inside as the Ellie Caulkins Opera House, opened in September 2005 as the home of Opera Colorado.",
  look="The 1908 exterior on Fourteenth Street, with terra cotta symbols of music and theatre on its pilasters; in the 2005 work its stone and trim were repaired, some of its outline light bulbs put back and most of the bricked-in windows opened again (Denver Architecture Foundation). The entrance is now from the Galleria of the Denver Performing Arts Complex. The hall inside is new, of 2005.",
  hook='Built in a year for a national convention, and still a stage.',
  accn="City-owned, part of the Denver Performing Arts Complex, 1385 Curtis Street. Open for performances with a ticket; the complex has its own parking garage. Performance times were not checked.",
  links=[W('Ellie Caulkins Opera House'),W('Denver Auditorium Arena'),L('Denver Architecture Foundation: Ellie Caulkins Opera House','https://denverarchitecture.org/site/ellie-caulkins-opera-house/'),L('History Colorado: Robert Willison, architect','https://www.historycolorado.org/sites/default/files/media/document/2017/Architects_willison.pdf')],
  conf='mixed',arch='Robert Willison',archw='History Colorado\'s biographical sketch: "He is best known for designing the Denver Municipal Auditorium (1908)"; the Denver Architecture Foundation spells him Robert O. Wilson',
  brick='?',hours='?'),

N('thompson-block-portland-me','Thompson Block','Portland','mes','bank','standing',43.65889,-70.25306,'site','view','walk','','1867–1868',
  "A commercial block built in 1867 and 1868 on Middle Street after Portland's great fire of 1866, designed by George M. Harding, who also designed the Rackleff and Woodman buildings beside it. With them it makes one of the few places in Portland where the streetscape rebuilt after the fire still stands, because twentieth-century urban renewal took so much of the rest (the Register form, as Wikipedia gives it). It is on the National Register (1973).",
  look="A three-and-a-half-storey brick block at 117 to 125 Middle Street, east of Church Street, with a polychrome slate mansard roof. The ground floor is an arcade on iron supports; above, stone piers and rusticated stone belt courses, paired round-arched windows on the second floor and hooded segmental ones on the third, two of them rising into dormers through the bracketed cornice (Wikipedia, from the Register form). Shops on the ground floor; interior not checked.",
  hook='Three blocks by one architect, all that shows how Portland rebuilt after 1866.',
  accn="Privately owned shops and offices in the Old Port, seen from the Middle Street sidewalk. Metered street parking and city garages nearby.",
  links=[W('Thompson Block'),L('National Register record 73000127','https://npgallery.nps.gov/AssetDetail/NRIS/73000127')],
  arch='George M. Harding',archw='Wikipedia, from the Register form: "designed by architect George M. Harding"',
  apart='rackleff-building-portland: the Rackleff Building is the next block west, across Church Street',
  brick='?'),

N('aaron-haines-family-cemetery','Aaron Haines Family Cemetery','Haines Falls','cat','burial','standing',42.19650,-74.09304,'site','view','walk','cemeteries','1860–1968',
  "The burying ground of the Haines family, who gave Haines Falls its name and ran The Vista, their home and boarding house, on this ground through the years of the Catskill resort trade. Aaron Haines died in 1883 and the granite obelisk over his family's graves was put up in 1884. Burials ran from 1860 to 1968, 21 in all; The Vista is gone and the cemetery is the one thing left of the family's place here, the Register form says. On the National Register (2018).",
  look="Twenty markers on a round hillock with woods to the north and west and a view south to the Catskills: a tall obelisk of dressed and polished granite in the middle, and simple tablet stones around it, among them those of Edward A. Hains, his wife and their small son, carved with a flower and a bird (the Register form).",
  hook='The family that named Haines Falls, on its own hilltop.',
  accn="Privately owned (Register form; the owner is not named in it). It lies behind an auto business on the north side of Route 23A, at the west edge of the Mountain Top Historical Society's grounds, and a narrow unpaved lane runs to it beside the business. Nothing read says visitors may go in: ask the historical society next door before walking up, and otherwise look from the edge of its grounds.",
  links=[L('National Register record 100002462','https://npgallery.nps.gov/AssetDetail/NRIS/100002462'),L('National Register nomination form','https://npgallery.nps.gov/GetAsset/dc91ced8-c172-432b-bb76-b13f97120b06')],
  apart='haines-falls-station: the railroad station is the historical society\'s museum, about 180 m east',
  brick='no',bcol='none'),

N('dock-hill-road-extension-stone-arch-bridge','Dock Hill Road Extension Stone Arch Bridge','Cornwall-on-Hudson','midh','bridge','standing',41.44278,-74.00694,'area','view','drive','','about 1870',
  "A stone arch road bridge on the Dock Hill Road Extension in the village of Cornwall-on-Hudson, built about 1870 and put on the National Register in 2010. A second stone arch of about 1850 stands lower down Dock Hill Road.",
  look="A stone arch bridge. Nothing more was read about it: its span, what it crosses and its state were not checked.",
  accn="On a village road; look from the road. Whether there is anywhere to stop was not checked.",
  links=[W('Dock Hill Road Extension Stone Arch Bridge'),L('National Register record 09001230','https://npgallery.nps.gov/AssetDetail/NRIS/09001230')],
  brick='no',bcol='none'),

N('lower-dock-hill-road-stone-arch-bridge','Lower Dock Hill Road Stone Arch Bridge','Cornwall-on-Hudson','midh','bridge','standing',41.44500,-74.00333,'area','view','drive','','about 1850',
  "A stone arch road bridge on Dock Hill Road in the village of Cornwall-on-Hudson, built about 1850 of stone quarried nearby, and put on the National Register in 2010. A second stone arch, of about 1870, carries the Dock Hill Road Extension.",
  look="A stone arch of local stone. Nothing more was read about it: its span, what it crosses and its state were not checked.",
  accn="On a village road; look from the road. Whether there is anywhere to stop was not checked.",
  links=[W('Lower Dock Hill Road Stone Arch Bridge'),L('National Register record 10000227','https://npgallery.nps.gov/AssetDetail/NRIS/10000227')],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'kansas-city-public-library-1897-ninth-locust':'Moved about 30 m from HMdb\'s position for the marker at the corner of Ninth and Locust onto the building on the north-east corner, seen on the aerial.',
 'denver-municipal-auditorium-ellie-caulkins':'Wikipedia\'s coordinate for the Ellie Caulkins Opera House; on the aerial it falls on the glass Galleria roof of the arts complex, beside the theatre buildings.',
 'thompson-block-portland-me':'Wikipedia\'s coordinate for the Thompson Block.',
 'aaron-haines-family-cemetery':'The National Register list\'s coordinate; it falls on a clearing on a small rise in the woods west of the historical society\'s grounds, and the bare-ground LiDAR shows the hillock.',
 'dock-hill-road-extension-stone-arch-bridge':'Wikipedia\'s coordinate, from the Register list; on the bare-ground LiDAR it is where the road crosses a stream ravine.',
 'lower-dock-hill-road-stone-arch-bridge':'Wikipedia\'s coordinate, from the Register list; it falls on the wooded slope above the river and the bridge itself could not be made out, so the pin marks only the area.',
}
