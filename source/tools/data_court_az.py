from data_b import N
from data_ma import W

BATCH={'key':'court_az','label':'County courthouses, Arizona','added':'2026-12-22 18:16'}

def NR(n,t): return ['National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def NF(u): return ['National Register form','https://npgallery.nps.gov/GetAsset/'+u]
def CO(n): return ['Courthouses.co','https://courthouses.co/?p='+n]

PLACES=[
N('maricopa-county-courthouse-phoenix','Maricopa County Courthouse and Old City Hall','Phoenix','az','gov','standing',33.44769,-112.07573,'exact','open','drive','','1928–1929',
  'The county and the city each held to their own architect, so they shared one building: Edward Neild of Shreveport drew the outside, and Lescher & Mahoney of Phoenix the city\'s part. A sour note at the end was a $47,000 furniture contract that went to the state supreme court and held up the opening until June 23, 1929. The jail was at the top of the tower. Ernesto Miranda\'s first trial was held here, the case behind the "Miranda warning".',
  look='A tower between two wings, faced in molded terra cotta made to look like yellow sandstone, with chevrons, waves and stylized birds. The hipped roof has red clay tiles that were laid in seven shades. On the west side, where City Hall was, two terra-cotta phoenixes flank the door beside a wall of polished granite. The lobby has four kinds of marble.',
  hook='Two stubborn clients, two architects, one building, and a pair of phoenixes at the door.',
  accn='A working courthouse at 125 West Washington Street. The court gives its hours as Monday to Friday, 8 to 5. A small museum in a restored cellblock on the sixth floor, the Maricopa County Justice Museum, showed the same hours on its site; check before a special trip.',
  links=[W('Maricopa County Courthouse'), NF('48d9f0c5-ecd9-4d81-9a3b-5d03b5d95e1e'), ['SAH Archipedia: City and County Building','https://sah-archipedia.org/node/7912'], CO('2595'), ['Superior Court: Old Courthouse (hours)','https://superiorcourt.maricopa.gov/locations/och/'], ['Maricopa County Justice Museum','https://justicemuseum.org/'], NR('88003237','Maricopa County Courthouse')],
  brick='no', bcol='none', hours='Mon–Fri 8am–5pm', arch='Edward F. Neild; Lescher & Mahoney', builder='Edwards, Wildey and Dixon', archw='National Register form'),

N('santa-cruz-county-courthouse-nogales','Old Santa Cruz County Courthouse','Nogales','az','gov','standing',31.33640,-110.93781,'exact','open','drive','','1902–1904',
  'Nogales was barely twenty years old and the county three when Congress gave leave to borrow $35,000 for a courthouse on the hillside. The Tucson firm of Trost & Rust designed it, one of Henry Trost\'s early works before he moved to El Paso. It was finished in November 1903, with the jail and the sheriff in the basement, and served until the 1980s.',
  look='Rough-faced pale stone in the shape of a cross, with four columns under a carved pediment and a silver dome. Justice stands on top, covered in aluminum leaf. A curved staircase climbs the rotunda, and a terraced garden with grand steps was added later in front. One source calls the stone volcanic tufa and another limestone.',
  hook='A silver-domed temple on a hillside, a short walk from the border.',
  accn='At 21 East Court Street, at Morley Avenue. A free exhibition on the county\'s history, Beyond Fronteras, is open inside Monday to Friday, 8 to 5, on business days. The Arizona Rangers and the Cowbelles have museum rooms here too; their hours were not found.',
  links=[W('Santa Cruz County Courthouse (Arizona)'), ['SAH Archipedia: Historic Santa Cruz County Courthouse','https://sah-archipedia.org/node/24001'], NF('5c4e10c4-53e4-493c-8d62-95037772f595'), CO('2605'), ['Beyond Fronteras (hours)','https://beyondfronteras.org/contact-us'], NR('77000239','Santa Cruz County Courthouse')],
  conf='mixed', brick='no', bcol='none', hours='Mon–Fri 8am–5pm, business days', arch='Trost & Rust', builder='James Vandevort; Roy & Titcomb', archw='National Register form'),

N('yuma-county-courthouse-yuma','Yuma County Courthouse','Yuma','az','gov','standing',32.72388,-114.62247,'exact','view','drive','','1928–1929',
  'The courthouse before this one, on the same lot, burned on August 18, 1927. Two San Diego architects, Ralph Swearingen and G. A. Hanssen, designed its replacement, the county\'s third, for a little over $100,000.',
  look='A sandy-brown building among palms. The middle is taller than the wings, with giant pilasters, an arched door and a row of five small half-round windows across the top. The walls are finished in terrazzo, scored to look like stone blocks. The big justice center next door dates from 2003 to 2005. Interior not checked.',
  hook='Built the year after its predecessor burned on the same lot.',
  accn='County offices at 168 South 2nd Avenue; the grounds are public. The courts moved to the justice center next door. Visiting hours were not checked.',
  links=[W('Yuma County Courthouse'), NF('db6cb3bb-c0d7-43d4-b348-19a28f82246b'), CO('4108'), NR('82001661','Yuma County Courthouse')],
  brick='no', bcol='none', arch='Ralph Swearingen; G. A. Hanssen', builder='Frank M. Connor', archw='National Register form; Courthouses.co names the contractor'),

N('apache-county-courthouse-st-johns','Apache County Courthouse','St. Johns','az','gov','standing',34.50223,-109.36542,'exact','view','drive','','1917–1918',
  'The county seat had been moved from Snowflake to St. Johns to Springerville and back before this was built. Trost & Trost of El Paso designed it, and it was dedicated on April 2, 1918. The county accepted a bid of $36,367; the Trost firm\'s historians put the final cost at $45,000.',
  look='A two-story block of reddish-pink local stone. Two big stone columns stand in a recess at the door, with a pediment above and a lawn in front. A wing was added on the west in 1964 and others have followed on the east and north. Interior not checked.',
  hook='Pink stone and two big columns, in the town that won the county seat twice.',
  accn='A working county courthouse; the grounds are public. Visiting hours were not checked. 70 West 3rd South Street.',
  links=[['Henry Trost: St. Johns Courthouse and Jail','https://www.henrytrost.org/buildings/st-johns-courthouse-and-jail'], CO('2581'), ['US County Courthouses: Apache County','https://uscountycourthouses.org/?p=6874']],
  conf='mixed', brick='no', bcol='none', arch='Trost & Trost', builder='N. P. Olson Construction', archw='henrytrost.org; Courthouses.co names the contractor'),

N('coconino-county-courthouse-flagstaff','Coconino County Courthouse','Flagstaff','az','gov','standing',35.19927,-111.64667,'exact','view','drive','','1894–1895',
  'For its first three years the county held court over the Babbitt brothers\' store down the street. Then it built this, to a design by J. N. Preston, with H. Clements & Company of Los Angeles as contractors. It was enlarged in 1925 and later restored to the way it looked that year. Courthouses.co says no older courthouse in Arizona is still used as one.',
  look='Two stories of red sandstone with round arches, and a tower of four stories on the southwest corner with a working clock. A brick and concrete judicial center of 2001 and 2002 is joined to it. A copy of the Liberty Bell is inside.',
  hook='Red sandstone, a corner clock tower, and court still in session.',
  accn='A working county courthouse; the grounds are public. Visiting hours were not checked. 200 North San Francisco Street, at Birch Avenue.',
  links=[CO('2585'), ['Archiseek: Coconino County Court House','https://www.archiseek.com/1894-coconino-county-courthouse-flagstaff-arizona/'], ['US County Courthouses: Coconino County','https://uscountycourthouses.org/?p=6888'], ['Capitol Shots: Coconino County Courthouse','https://capitolshots.com/?p=7732'], ['Marker: the Babbitt store, where court met first','https://www.hmdb.org/m.asp?m=59504']],
  brick='no', bcol='none', arch='J. N. Preston', builder='H. Clements & Company', archw='Courthouses.co and Archiseek'),
]

PIN_NOTES={
'maricopa-county-courthouse-phoenix':'The coordinate comes from OpenStreetMap; the aerial shows the pin on the red tile roof of the middle block, between the two wings.',
'santa-cruz-county-courthouse-nogales':'The coordinate comes from Wikipedia; the aerial shows the pin on the dome.',
'yuma-county-courthouse-yuma':'The coordinate comes from the street address; the aerial shows the pin on the T-shaped building facing 2nd Avenue, with the newer justice center behind it.',
'apache-county-courthouse-st-johns':'The coordinate comes from the street address; on the aerial the pin was set on the middle block, where the front walk meets the building, between later wings.',
'coconino-county-courthouse-flagstaff':'The coordinate comes from the street address; the aerial shows the pin on the pitched roof of the old building, with the flat-roofed addition north of it.',
}
