# Wyoming county courthouses the Atlas did not have. Most have no encyclopedia article: read from courthouses.co, the National Register forms and
# records, WyoHistory, SAH Archipedia and Wikipedia.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def NF(u): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + u]
def CO(s): return ['Courthouses.co', 'https://courthouses.co/us-states/v-z/wyoming/' + s + '/']

BATCH={'key':'court_wy','label':'County courthouses, Wyoming','added':'2026-12-22 17:31'}

PLACES=[
N('albany-county-courthouse-laramie','Albany County Courthouse','Laramie','wy','gov','standing',41.31129,-105.59031,'exact','view','drive','','1931–1932',
  'It replaced a courthouse begun in 1871, the first built for the purpose in Wyoming, which was pulled down in 1931. The architects were Wilbur H. Hitchcock and William Dubois; Hitchcock died before the plans were done.',
  look='Four Art Deco stories of local stone in shades of buff and pink, stepped at the corners, with three arches at the door and one big arched window above. The lobby is gray marble.',
  hook='Art Deco in pink and buff Wyoming stone.',
  accn='A working county courthouse at 525 East Grand Avenue; the grounds are public. Visiting hours were not checked.',
  links=[CO('albany_county'), ['WyoHistory: Albany County Courthouse','https://www.wyohistory.org/field-trips/albany-county-courthouse']],
  brick='no', bcol='none', arch='Wilbur H. Hitchcock; William Dubois', builder='C. B. Jenson', archw='Courthouses.co names the architect and builder'),

N('big-horn-county-courthouse-basin','Big Horn County Courthouse','Basin','wy','gov','standing',44.38177,-108.04051,'exact','view','drive','','1916–1918',
  'The county\'s first courthouse was built of logs and burned in January 1899. This $90,000 one came from a Denver architect, W. N. Bowman, and was built by the Monarch Engineering Company between 1916 and 1918.',
  look='Red brick trimmed with Bedford limestone, under a hipped roof of red tile, with four columns at the front and an eight-sided lobby inside. An addition of 1976 and 1977 is on the north side.',
  hook='From a log cabin to columns and a tile roof in one generation.',
  accn='A working county courthouse at 420 West C Street; the grounds are public. Visiting hours were not checked.',
  links=[CO('big-horn')],
  brick='yes', bcol='red', arch='W. N. Bowman', builder='Monarch Engineering Company', archw='Courthouses.co names the architect and builder'),

N('carbon-county-courthouse-rawlins','Carbon County Courthouse','Rawlins','wy','gov','standing',41.79014,-107.2405,'exact','view','drive','','1938–1940',
  'The county did its first business in a former saloon. This is its Depression-era courthouse, built from 1938 to 1940 for $130,500 to designs by Frederic Hutchinson Porter, and renovated in 2022 and 2023.',
  look='Buff brick and concrete in tall Art Deco lines. Inside are a round hall with stained glass and marble stairs, and the jail was put on the fourth floor.',
  hook='Its first home was a saloon.',
  accn='A working county courthouse at 415 West Pine Street; the grounds are public. Visiting hours were not checked.',
  links=[CO('carbon-county')],
  brick='no', bcol='buff', arch='Frederic Hutchinson Porter', builder='Spiegelberg Lumber & Building Company', archw='Courthouses.co names the architect and builder'),

N('goshen-county-courthouse-torrington','Goshen County Courthouse','Torrington','wy','gov','standing',42.06553,-104.18231,'exact','view','drive','','1913–1914',
  'This cost $40,000. William Redding of Denver drew it and J. T. Kerns built it. The newer part is from 1982 and 1983.',
  look='Buff brick in the classical manner, with a two-column porch at the front. Interior not checked.',
  accn='A working county courthouse at 2125 East A Street; the grounds are public. Visiting hours were not checked.',
  links=[CO('goshen-county')],
  brick='no', bcol='buff', arch='William Redding', builder='J. T. Kerns', archw='Courthouses.co names the architect and builder'),

N('hot-springs-county-courthouse-thermopolis','Hot Springs County Courthouse','Thermopolis','wy','gov','standing',43.64684,-108.20888,'exact','view','drive','','1938–1939',
  'A Depression courthouse built with federal help. For the two years before it the county made do with a trust company\'s building on Broadway.',
  look='Buff brick in plain Art Deco. A county building of 1982 is joined to it. Interior not checked.',
  accn='A working county courthouse at 415 Arapahoe Street; the grounds are public. Visiting hours were not checked.',
  links=[CO('hot-springs-county')],
  brick='no', bcol='buff'),

N('lincoln-county-courthouse-kemmerer','Lincoln County Courthouse','Kemmerer','wy','gov','standing',41.79254,-110.54028,'exact','view','drive','','1925',
  'A big domed courthouse for a small town, by Headlund & Watkins of Salt Lake City. Lady Justice stands on the dome; the first statue had to be replaced after people shot holes in it. The Register gives 1925; Courthouses.co gives 1925 to 1932.',
  look='Brick in mixed reds with six Doric columns across the front and a squared dome with a gold-colored roof. An open hall is under the dome. A county war memorial of 1990 stands beside it.',
  hook='The first Lady Justice was lost to target practice.',
  accn='A working county courthouse at 925 Sage Avenue, at Garnet Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Lincoln County Courthouse (Wyoming)'), CO('lincoln-county'), NR('84000385','Lincoln County Courthouse')],
  brick='yes', bcol='red', conf='mixed', arch='Headlund & Watkins', builder='Thomas G. Rowland', archw='Wikipedia and Courthouses.co name them'),

N('old-natrona-county-courthouse-casper','Old Natrona County Courthouse','Casper','wy','gov','standing',42.85156,-106.3255,'exact','view','drive','','1938–1940',
  'The courts have moved down the street, and the county\'s offices have this building now. Goodrich & Krusmark designed it at the end of the 1930s.',
  look='White limestone, Art Deco. The best thing is inside: the courtroom doors are covered in leather and marked with the brands of local ranches. The elevator doors are bronze.',
  hook='Courtroom doors in leather, burned with local cattle brands.',
  accn='County offices at 200 North Center Street; the grounds are public. Visiting hours were not checked.',
  links=[CO('natrona-county')],
  brick='no', bcol='none', arch='Goodrich & Krusmark', builder='Rugnstad & Olsen; John W. Howard', archw='Courthouses.co names the architect and builder'),

N('townsend-hotel-casper','Townsend Hotel (Townsend Justice Center)','Casper','wy','hotel','standing',42.85061,-106.32478,'exact','view','drive','','1923',
  'A downtown hotel of 1923 that ended up in court. After its hotel days it was taken into the county\'s new justice center in 2009 and 2010, and judges now sit where the guests did.',
  look='A downtown hotel block with a new courthouse worked into and round it. Its walls were not described in the sources read. Interior not checked.',
  hook='A 1923 hotel where judges now sit.',
  accn='A working court building at 115 North Center Street; look from the street. Visiting hours were not checked.',
  links=[CO('natrona-county'), NR('83004303','Townsend Hotel')],
  brick='?', arch='Garbutt, Weidner & Sweeney', archw='National Register record'),

N('niobrara-county-courthouse-lusk','Niobrara County Courthouse','Lusk','wy','gov','standing',42.76028,-104.4511,'exact','view','drive','','1919–1920',
  'George E. McDonald of Omaha designed it and D. W. Wood built it in 1919 and 1920.',
  look='Red brick on a high stone basement, with eight brick piers across the front that end in curled Ionic capitals and a small white cupola on top. The floors open round a circular space in the middle.',
  hook='Brick piers dressed up as Greek columns.',
  accn='A working county courthouse at 424 South Elm Street; the grounds are public. Visiting hours were not checked.',
  links=[['SAH Archipedia','https://sah-archipedia.org/node/23056'], CO('niobrara-county')],
  brick='yes', bcol='red', arch='George E. McDonald', builder='D. W. Wood', archw='SAH Archipedia and Courthouses.co'),

N('park-county-courthouse-cody','Park County Courthouse','Cody','wy','gov','standing',44.5255,-109.06711,'exact','view','drive','','1911–1912',
  'Built for $55,000, about two blocks from the Irma, Buffalo Bill\'s hotel. The architects were Link & Haire, who were at work on the domed courthouse at Forsyth, Montana, at the same time. It was restored in 1985.',
  look='Buff brick with a two-column front and an outsized square white cupola that has a clock in it. Interior not checked.',
  hook='A little brick temple in an oversized white hat.',
  accn='A working county courthouse at 1002 Sheridan Avenue; the grounds are public. Visiting hours were not checked.',
  links=[CO('park-county')],
  brick='no', bcol='buff', arch='Link & Haire', builder='Gagnon & Co.', archw='Courthouses.co names the architect and builder'),

N('platte-county-courthouse-wheatland','Platte County Courthouse','Wheatland','wy','gov','standing',42.05575,-104.95283,'exact','view','drive','','1917–1918',
  'The state\'s Freemasons laid the cornerstone on June 20, 1917, with the shops shut and a large crowd watching, and the court met here first on February 15, 1918. The plans had sat since 1914 while prices rose, and the local paper worked out that waiting had cost the county $15,000. The Baerresen Brothers of Denver, four brothers from Copenhagen, designed it.',
  look='Tan brick with a pediment and columns that are hollow and clad in terra cotta. Terra-cotta panels give the name and "A.D. 1917". The floors inside are black and white terrazzo and the stair is wood. On the lawn is a small copy of the Statue of Liberty, put up in 1943.',
  hook='Hollow terra-cotta columns, and a little Statue of Liberty on the lawn.',
  accn='A working county courthouse at 800 9th Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Platte County Courthouse (Wyoming)'), NF('78563abb-f964-45d1-97db-64a10922d4f8'), NR('08001004','Platte County Courthouse')],
  brick='no', bcol='buff', stone='PLATTE COUNTY COURT HOUSE / A.D. 1917', stonew='quoted in the National Register form (two terra-cotta panels)', arch='Baerresen Brothers', builder='Archie Allison', archw='National Register form'),

N('sheridan-county-courthouse-sheridan','Sheridan County Courthouse','Sheridan','wy','gov','standing',44.795,-106.95658,'exact','view','drive','','1904–1905',
  'The county\'s first courthouse and still its main one, built for $55,400 to designs by Link & McAllister. A jail and sheriff\'s house in the same style was added in 1913, and the courthouse was renovated from 2022 to 2024.',
  look='Buff brick with a two-column porch and an eight-sided dome with clocks and a green roof. The courtroom has a skylight.',
  hook='A green-roofed clock dome over Main Street.',
  accn='A working county courthouse at 224 South Main Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Sheridan County Courthouse (Wyoming)'), CO('sheridan'), NR('82001836','Sheridan County Courthouse')],
  brick='no', bcol='buff', arch='Link & McAllister', builder='Ferguson & Pearson', archw='National Register record; Courthouses.co (contractor)'),

N('old-teton-county-courthouse-jackson','Old Teton County Courthouse','Jackson','wy','gov','standing',43.4777,-110.7621,'exact','view','drive','','1930',
  'The county\'s first courthouse, used until the present one went up a little to the east in 1966 to 1968. It has been sold and is privately owned now. Charles Fox was both the designer and the builder.',
  look='One story of wood and fieldstone, more like a big cabin than a courthouse, with a hipped roof and a wide porch on the side facing Cache Street. Interior not checked.',
  hook='A county courthouse that looks like a big cabin.',
  accn='Privately owned; look from the sidewalk at 180 South Cache Street, at the corner of Simpson Avenue.',
  links=[['Courthouses.co: Teton County','https://courthouses.co/?p=204']],
  brick='no', bcol='none', arch='Charles Fox', builder='Charles Fox', archw='Courthouses.co names the architect and builder'),

N('uinta-county-courthouse-evanston','Uinta County Courthouse','Evanston','wy','gov','standing',41.26644,-110.96503,'exact','view','drive','','1873–1910',
  'Wyoming\'s oldest courthouse, and three buildings in one: a plain brick jail of 1873, a courthouse built onto it in 1874, and a grand front added in 1910 for $24,000. The first builders were Harvey Booth and William McDonald, and McDonald was also chairman of the county board that gave them the job.',
  look='Red brick with a two-column sandstone porch and a tile roof on the 1910 front; walk round to the back for the older parts. Those walls were stained deep red with a mixture said to have included slaughterhouse blood and stale beer. Pressed-metal ceilings and the main stair are still inside.',
  hook='The old walls were stained red, by the story, with slaughterhouse blood and stale beer.',
  accn='A working county courthouse at Courthouse Square, 225 9th Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Uinta County Courthouse'), NF('6c4b3c44-c3e6-43a3-a04a-dc200e010b9e'), CO('uinta-county'), NR('77001385','Uinta County Courthouse')],
  brick='yes', bcol='red', arch='W. H. Armstrong', builder='Harvey Booth; William McDonald', archw='National Register record and form (Courthouses.co gives G. A. Graves for the 1910 front)'),

N('washakie-county-courthouse-worland','Washakie County Courthouse','Worland','wy','gov','standing',44.01725,-107.95522,'exact','view','drive','','1936–1937',
  'Built in the Depression for $137,820 by Green Brothers Construction Company. J. G. Link & Son were the architects.',
  look='Buff-yellow brick with a flat roof and Art Deco lines. Interior not checked.',
  accn='A working county courthouse at 1000 Big Horn Avenue; the grounds are public. Visiting hours were not checked.',
  links=[CO('washakie-county')],
  brick='no', bcol='buff', arch='J. G. Link & Son', builder='Green Brothers Construction Company', archw='Courthouses.co names the architect and builder'),

N('weston-county-courthouse-newcastle','Weston County Courthouse','Newcastle','wy','gov','standing',43.85589,-104.2025,'exact','view','drive','','1910–1911',
  'The first contractors were fired, and a crew of local stonemasons led by John L. Sundstrom and Oscar Linden finished the job. The President spoke from its steps in October 1911: Courthouses.co says it was William Howard Taft, who was in office then; the Wikipedia article says Theodore Roosevelt.',
  look='White sandstone on the ground floor and red brick above, with paired columns, an eight-sided cupola with an eagle on it and a statue of Justice over the porch. The cupola windows have been boarded and many others filled with glass block. The matching wing on the west is a war memorial of 1953.',
  hook='White stone below, red brick above, an eagle on top.',
  accn='A working county courthouse at 1 West Main Street; the grounds are public. Visiting hours were not checked.',
  links=[W('Weston County Courthouse'), CO('weston-county'), NR('01000930','Weston County Courthouse')],
  brick='yes', bcol='red', conf='mixed', arch='Charles A. Randall', builder='Williams & Oak; John L. Sundstrom', archw='National Register record; Courthouses.co (contractors)'),
]

PIN_NOTES={
 'albany-county-courthouse-laramie': 'OpenStreetMap marks the courthouse here, and the aerial shows the building under the pin.',
 'big-horn-county-courthouse-basin': 'The aerial shows the red tile roof under the pin.',
 'carbon-county-courthouse-rawlins': 'Coordinate from the National Register listing, as Wikipedia gives it.',
 'goshen-county-courthouse-torrington': 'Coordinate from the National Register listing, as Wikipedia gives it.',
 'hot-springs-county-courthouse-thermopolis': 'OpenStreetMap marks the courthouse here, and the aerial shows the building under the pin.',
 'lincoln-county-courthouse-kemmerer': 'The Register coordinate falls on the street about 120 m to the north; OpenStreetMap marks the courthouse here, and the aerial shows its domed roof under the pin.',
 'old-natrona-county-courthouse-casper': 'Coordinate from the National Register listing, as Wikipedia gives it.',
 'townsend-hotel-casper': 'Coordinate from the National Register listing, as Wikipedia gives it.',
 'niobrara-county-courthouse-lusk': 'Placed on the old cross-shaped roof at the corner of the block, from the aerial; the county\'s street number belongs to the newer wing just north of it.',
 'park-county-courthouse-cody': 'Coordinate from the National Register listing, as Wikipedia gives it.',
 'platte-county-courthouse-wheatland': 'Coordinate from the National Register listing, as Wikipedia gives it.',
 'sheridan-county-courthouse-sheridan': 'Coordinate from the National Register listing, as Wikipedia gives it.',
 'old-teton-county-courthouse-jackson': 'The building at the northeast corner of Cache Street and Simpson Avenue, beside the OpenStreetMap address point for 180 South Cache Street, from the aerial.',
 'uinta-county-courthouse-evanston': 'Coordinate from the National Register listing, as Wikipedia gives it.',
 'washakie-county-courthouse-worland': 'Coordinate from the National Register listing, as Wikipedia gives it.',
 'weston-county-courthouse-newcastle': 'Coordinate from the National Register listing, as Wikipedia gives it.',
}
