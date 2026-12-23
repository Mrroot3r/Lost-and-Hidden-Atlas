# December 23, 2026: leads from the queue (tools/leadq.py), settled by a scheduled leads session.
# Sources opened: Wikipedia (Pratt Institute; Wright Tavern (Wentworth, North Carolina));
# the New York City Landmarks Preservation Commission's designation report LP-2010 (Pratt Institute Main Building) and the
# Historic Districts Council's page on it; the National Register record for Wright Tavern (70000467) and the pages of the
# Museum and Archives of Rockingham County; Urban Milwaukee's building page and Milwaukee Magazine (2014) on the Railway
# Exchange Building.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_rqvx','label':'Leads settled: Pratt Institute, Wentworth, Milwaukee','added':'2026-12-23 09:58'}

PLACES=[

N('pratt-institute-main-building-brooklyn','Pratt Institute Main Building','Brooklyn (Clinton Hill)','nyc','school','standing',40.69130,-73.96400,'exact','view','walk','','1885–1887',
  'The first building of Pratt Institute, the school the oil man Charles Pratt founded for working men and women. It was built in 1885 to 1887 as the Art and Industrial Building, to designs by Lamb & Rich, and the institute opened in it on October 17, 1887 with a drawing class of twelve students. South Hall (William B. Tubby, 1889 to 1891) and Memorial Hall (John Mead Howells, 1926 to 1927) were joined to it later, and the city made the three one landmark in 1981. A fire through the top floors in February 2013 destroyed much of the inside.',
  look='Six storeys of red brick in the Romanesque Revival style, with towers at the corners and a clock tower in the middle that looks over the Rose Garden. A porch of paired round brownstone arches on paired brownstone colonnettes stands before the door, reached by a double stair. Above the clock is a one-storey tower stage with arched openings, a crenellated cornice and small corner turrets. South Hall, of red brick, and Memorial Hall, behind a sandstone entrance, are attached. Interior not checked: it is a working school building.',
  hook='Pratt Institute opened here in 1887 with twelve students and one drawing class.',
  accn='Owned by Pratt Institute and in daily use. Wikipedia says the whole campus is open to the public as park space during the daytime; the institute\'s own visit page asks visitors to book a campus tour at least 48 hours ahead, and its hours for the grounds were not checked. The campus entrance is 200 Willoughby Avenue; the building\'s address is 215 Ryerson Street.',
  links=[W('Pratt Institute'),L('Landmarks Preservation Commission designation report LP-2010 (1981)','https://s-media.nyc.gov/agencies/lpc/lp/2010.pdf'),L('Historic Districts Council: Pratt Institute Main Building','https://hdc.org/buildings/pratt-institute-main-building-including-south-hall-and-memorial-hall/'),L('Pratt Institute: visit','https://www.pratt.edu/visit/')],
  brick='yes', bcol='red', arch='Lamb and Rich', archw='Landmarks Preservation Commission report LP-2010: "The Pratt Institute Main Building was designed by Lamb & Rich"; South Hall by William B. Tubby and Memorial Hall by John Mead Howells'),

N('wright-tavern-wentworth-nc','Wright Tavern','Wentworth','nc','hotel','standing',36.39833,-79.77028,'exact','open','drive','','1816',
  'A two-storey wooden tavern of about 1816, in the form of a "dog run" house, which the county museum calls the only two-storey wooden dog-run tavern of its elaborate kind in North Carolina. It was also known as the Reid House and Reid Hotel, and was the birthplace and home of Congressman James Wesley Reid. The Rockingham County Historical Society bought and restored it in the early 1970s; it was put on the National Register in 1970. Wikipedia\'s infobox gives about 1814 for the building, its text and the museum about 1816.',
  look='A two-storey, four-bay wooden building; Wikipedia says the inside has Federal-style details. It stands beside the old 1905 post office, now the museum\'s offices, and near the 1907 courthouse that holds the museum. The museum shows the tavern and its outbuildings by guided tour.',
  hook='A two-storey dog-run tavern of 1816, shown by the county museum.',
  accn='Owned by the Rockingham County Historical Society and shown by its Museum and Archives of Rockingham County, 1086 NC Highway 65. Admission takes in the museum galleries and a guided tour of the tavern and outbuildings: adults $10, seniors and students $5, members and children under 4 free (the museum\'s admission page, read December 2026). Parking at the museum.',
  links=[W('Wright Tavern (Wentworth, North Carolina)'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/70000467'),L('Museum and Archives of Rockingham County: historic complex','https://themarconline.org/marc-historic-complex.html'),L('Museum and Archives of Rockingham County: admission','https://themarconline.org/admission.html')],
  conf='mixed', brick='?', hours='Wednesday to Saturday 10 a.m. to 4 p.m.',
  apart='rockingham-county-courthouse-wentworth-nc: the old courthouse, now the museum, is a separate building about 70 m away'),

N('railway-exchange-building-milwaukee','Railway Exchange Building','Milwaukee','wi','civic','standing',43.03848,-87.90807,'exact','view','walk','','1901',
  'A twelve-storey office building finished in 1901 on a narrow lot, 40 feet by 100, by William Le Baron Jenney, the Chicago architect of the first steel-framed skyscraper. Urban Milwaukee says it was first called the Herman Building. Milwaukee Magazine says it stands on great concrete-and-steel pads, and that in 2014 its owner had begun restoring the front, with masons mending its terracotta panels.',
  look='A slim twelve-storey tower on East Wisconsin Avenue faced with terracotta; an old photograph shows the parapet before it was covered over with brick. Shops on the ground floor. Interior not checked.',
  hook='A slim 1901 tower by the father of the skyscraper.',
  accn='A private office building. Seen from the sidewalk of East Wisconsin Avenue (229 to 233 East Wisconsin Avenue).',
  links=[L('Urban Milwaukee: Railway Exchange Building','https://urbanmilwaukee.com/building/railway-exchange-building/'),L('Milwaukee Magazine: The Forgotten Skyscraper (2014)','https://www.milwaukeemag.com/theforgottenskyscraper/')],
  brick='?', arch='William Le Baron Jenney', archw='Milwaukee Magazine, 2014: Jenney "followed it up with the similar, and slimmer, Railway Exchange"'),

]

PIN_NOTES={
 'pratt-institute-main-building-brooklyn':'Address lookup for 215 Ryerson Street, the address in the landmark report; checked on the aerial.',
 'wright-tavern-wentworth-nc':'Wikipedia coordinate from the Register listing; checked on the aerial.',
 'railway-exchange-building-milwaukee':'Address lookup for 229 East Wisconsin Avenue, the address Urban Milwaukee gives; checked on the aerial.',
}
