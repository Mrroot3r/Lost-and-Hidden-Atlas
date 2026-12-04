# December 4, 2026: leads job. Three places from the leads queue, each from sources read on this day:
# the New Haven Building Archive (Yale) and Lost New England for Hendrie Hall; the National Register record and form
# and Wikipedia for the Sitka house; Discover Indiana History and Building South Bend (Notre Dame) for the Oliver works.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_rqzx','label':'Leads: Hendrie Hall, the Sitka observatory house, the Oliver plow works stack','added':'2026-12-04 12:50'}
PLACES=[
N('hendrie-hall-yale','Hendrie Hall (old Yale Law School)','New Haven','ctsw','civic','standing',41.30960,-72.92598,'exact','view','walk','','1894–1900',
  'Built in 1894 and enlarged in 1900 as the home of Yale Law School, paid for in large part by John William Hendrie, a Yale graduate who gave $65,000 toward it (Lost New England). The law school stayed nearly 40 years, and William Howard Taft taught there. The New Haven Building Archive gives the architects as Cady, Berg & See and the style as Italian Renaissance Revival; the hall was renovated and joined to a new addition in 2017 for the Yale School of Music.',
  'The Elm Street front facing the New Haven Green: an arched entrance with divided arch windows, a small arcade, a balustrade along the roofline and little balustrades before the second-floor windows. The New Haven Building Archive describes a heavy masonry front at one end and warm sandstone at the other, with the 2017 addition plainly joined at the side by the parking lot. Interior not checked; the building is the School of Music\'s.',
  accn='Owned by Yale University and used by the Yale School of Music. Seen from Elm Street, across from the New Haven Green; street parking and city garages nearby, not checked. Not described anywhere read as open to visitors.',
  links=[L('New Haven Building Archive (Yale): Hendrie Hall, 165 Elm Street','https://nhba.yale.edu/building?id=281'),
         L('Lost New England: Hendrie Hall','https://lostnewengland.com/?p=16766')],
  brick='?',arch='Cady, Berg & See',archw='New Haven Building Archive: "Architect Cady, Berg & See (original) and KPMB Architects (2017)".'),
N('coast-geodetic-survey-house-sitka','Coast and Geodetic Survey Seismological and Geomagnetic House (Forest Service House)','Sitka','ak','landmark','standing',57.05063,-135.33582,'exact','view','walk','','1916',
  'A two-story frame house with a gambrel roof, built in the summer of 1916 by the U.S. Coast and Geodetic Survey as office and living quarters for the staff of the Sitka magnetic observatory, set up in 1901. From 1922 cables tied the house to the observatory so its magnetometer could be watched from here, and in 1929 the observatory\'s seismometer was moved into the house\'s basement, cut into bedrock. The observatory moved away in 1940; the Army Signal Corps then used the house, and from 1961 the U.S. Forest Service, hence its other name (Wikipedia; the National Register form). On the National Register since 1986.',
  'The white clapboard cottage with a gambrel roof, shed dormers on the east and west sides, covered front and back porches and a single brick chimney. The Register form of 1986 called it one of the last gambrel-roofed cottages in Sitka, with its outside virtually unchanged since 1916. A historical marker titled "Forest Service House" is listed on HMdb. What it is used for now was not checked; interior not checked.',
  accn='Federal property in 1986 (USDA Forest Service, says the Register form); who uses it now was not checked. Seen from Seward Street in downtown Sitka, a short walk from St. Michael\'s Cathedral. No parking checked.',
  links=[W('US Coast and Geodetic Survey Seismological and Geomagnetic House'),
         L('National Register record 86003234','https://npgallery.nps.gov/AssetDetail/NRIS/86003234'),
         L('National Register nomination form','https://npgallery.nps.gov/GetAsset/a2aba9dd-ab9c-47da-adb1-98f5beb80f53'),
         L('HMdb: Forest Service House','https://www.hmdb.org/m.asp?m=181580')],
  brick='?'),
N('oliver-chilled-plow-works-smokestack','Oliver Chilled Plow Works smokestack and powerhouse','South Bend','in','industry','standing',41.66848,-86.26335,'site','view','drive','','1920s–2002',
  'The Oliver Chilled Plow Works grew from a foundry James Oliver and Harvey Little bought into in 1855; in 1876 Oliver moved it to the Perkins Farm on the southwest edge of South Bend, where five buildings employed 400 men casting 300 plows a day (Building South Bend, Notre Dame). After 1901 it called itself the largest plow maker in the world. The smokestack and powerhouse were added in the expansions that began in 1920, and after the demolitions of 2002 they are the only structures left of the factory (Discover Indiana History).',
  'The tall red-brick stack (a 2015 photograph on Wikimedia Commons shows it), which still carries the Oliver name, and the powerhouse behind it, in what is now the Oliver Industrial Park; the site is used by Rose Brick & Materials (Discover Indiana History). Look from Oliver Plow Court or the nearby streets.',
  accn='A working business in an industrial park at 918 Oliver Plow Court; no source says the public may go onto the lot. View from the street only. Parking not checked.',
  links=[L('Discover Indiana History: Oliver Chilled Plow Works Smokestack','https://discoverindianahistory.org/items/show/441'),
         L('Building South Bend (Notre Dame): Oliver factory buildings','https://buildingsouthbend.nd.edu/history/oliver-family/factory-buildings/'),
         W('Oliver Farm Equipment Company')],
  brick='some',bcol='red'),
]
PIN_NOTES={
 'hendrie-hall-yale':'ArcGIS address point for 165 Elm Street, New Haven; on the aerial it falls on the building on Elm Street facing the Green.',
 'coast-geodetic-survey-house-sitka':'Wikipedia\'s coordinate for 210 Seward Street; the address point is 20 m west. On the aerial the pin is on a small house on a rise above Seward Street.',
 'oliver-chilled-plow-works-smokestack':'ArcGIS address point for 918 Oliver Plow Court, the address Discover Indiana History gives; on the aerial it falls on a dark building with a long shadow beside it, taken to be the powerhouse and its stack; not confirmed.',
}
