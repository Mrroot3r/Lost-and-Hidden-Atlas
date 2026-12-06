# December 6, 2026: a "leads" session (PROMPTS.md job 3) from the queue (tools/leadq.py). Four leads stood up as places.
# Sources read: the National Register records and forms (form.py), Wikipedia read as raw text, Clio, a Doors Open Lowell
# building sheet, HMdb marker pages and a page about the Cuba stable. Pins are address points, each looked at on the aerial.
from data_b import N
from data_ma import W

BATCH={'key':'leads_wgfp','label':'Leads: Commerce Trust in Kansas City, the Tavern at Eufaula, the Block Barn at Cuba, Lowell\'s Masonic Temple','added':'2026-12-06 10:50'}

PLACES=[
N('commerce-trust-building-kansas-city-mo','Commerce Trust Building (National Bank of Commerce Building), 922 Walnut','Kansas City','kcmo','civic','standing',39.10272,-94.58230,'exact','view','walk','','1907–1908',
  'Built in 1907 and 1908 as the shared headquarters of the National Bank of Commerce and the Commerce Trust Company, which merged in 1921; Chicago architect Jarvis Hunt designed it and the George A. Fuller Company built it. Wikipedia calls it a 15-storey tower and Missouri\'s tallest building when it opened; the National Register form for the Commerce Trust Company Historic District counts sixteen storeys. Commerce Bank still uses it beside its 1960s Commerce Tower, and a renovation of about 2004 filled in the old light court.',
  look='A Beaux-Arts office tower in three parts: polished red granite on the base, stone on the shaft and an elaborate cornice with scrolled brackets. The main entrance on Walnut Street is a recess of three two-storey arches under a granite balcony. Clio says the ornate banking lobby is now used for special events; Wikipedia says its glass ceiling is lit to look like daylight. Interior not checked.',
  accn='A working bank and office building owned by Commerce Bank: look from the sidewalk on Walnut and 10th Streets. Whether the public may go in outside banking business was not checked. Downtown street and garage parking.',
  links=[W('Commerce Trust Building'),['National Register: Commerce Trust Company Historic District (15000772)','https://npgallery.nps.gov/AssetDetail/NRIS/15000772'],['Clio: Commerce Trust Building','https://www.theclio.com/web/entry?id=39889']],
  conf='mixed',brick='?',arch='Jarvis Hunt',builder='George A. Fuller Company',
  archw='National Register form for the Commerce Trust Company Historic District (2015): "Jarvis Hunt (Architect) 1908, George A. Fuller & Company (Builder)"; Clio says the same'),

N('the-tavern-eufaula','The Tavern (River Tavern)','Eufaula','al','hotel','standing',31.89289,-85.13509,'site','view','walk','','1836',
  'A two-storey frame house on the bluff over the Chattahoochee, built in 1836 by Edward Williams as an inn for steamboat travellers and named by its Register form the first permanent building in Irwinton, the town that became Eufaula. It was later a home, in 1844 a temporary Episcopal church, and in the Civil War a Confederate hospital; the Cowikee Mills Foundation bought and restored it. One older account quoted by Alabama Pioneers says a Williams brother built it in 1827 as a home; the form and the Register give 1836.',
  look='Double galleries across the front: square columns below and slender round columns above, with balusters on the upper porch. Large end chimneys of hand-made brick, plastered over, and a steep gabled roof. A United Daughters of the Confederacy marker in front calls it a Confederate hospital "built for a river tavern 1836". Interior not checked.',
  accn='Who owns and uses it now was not checked (in 1970 the Cowikee Mills Foundation owned it and let the lower floor): look from Riverside Drive only. Street parking. The pin is the address point for 105 Riverside Drive; the Register\'s own point lies about 600 m to the west.',
  links=[W('The Tavern (Eufaula, Alabama)'),['National Register: The Tavern (70000098)','https://npgallery.nps.gov/AssetDetail/NRIS/70000098'],['HMdb: Confederate Hospital marker','https://www.hmdb.org/m.asp?m=27986'],['Alabama Pioneers: the first home built in Eufaula','https://www.alabamapioneers.com/?p=2671']],
  conf='mixed',brick='no',arch='Edward Williams',
  archw='National Register record and form (1970): "Built in 1836 by Edward Williams"'),

N('mckinney-stables-cuba-ny','McKinney Stables of Empire City Farms (the Block Barn)','Cuba','wny','landmark','standing',42.21050,-78.27405,'exact','view','drive','','1907–1909',
  'A huge horse barn of concrete block and terra cotta, built from 1907 to 1909 for William Simpson to house his prize trotter McKinney and McKinney\'s offspring; a page about the barn says the trotter Axworthy lived there too. It is 347 feet long and 50 feet wide: a three-storey centre between two 150-foot wings that end in cross-gabled pavilions. It stands on about 100 acres beside the South Street Historic District and was listed on the National Register in 1999.',
  look='The long, low concrete barn with its taller middle and end pavilions, from South Street. Interior not checked.',
  accn='Private property: look from South Street and do not go onto the farm. Village street parking.',
  links=[W('McKinney Stables of Empire City Farms'),['National Register: McKinney Stables of Empire City Farms (99001000)','https://npgallery.nps.gov/AssetDetail/NRIS/99001000'],['McKinney Stables of Empire City Farms (bionicwomanfiles.com)','https://bionicwomanfiles.com/ecf/empirecityfarms.htm']],
  brick='no',bcol='none',arch='John H. Coxhead',
  archw='National Register record (99001000): architect "Coxhead, John H."'),

N('masonic-temple-lowell','Masonic Temple, 79 Dutton Street','Lowell','nshore','civic','standing',42.64655,-71.31270,'exact','view','walk','','1928',
  'Lowell\'s Masons built this temple in 1928 on ground that had held Merrimack Manufacturing Company housing, and moved in from the Hosford Building on Merrimack Street; it has served them ever since. The Doors Open Lowell sheet says it was built in 1928 and also shows it still under construction on December 14, 1928.',
  look='A Neoclassical Revival front of sandstone on Dutton Street, with a staircase the width of the building and eight engaged Doric columns dividing it into seven bays, and the Masonic emblem in the arch above the middle windows; the sides and rear are yellow brick. Inside are panelled rooms and the Grecian and Egyptian Halls; the Grecian Hall\'s day-and-night sky lighting no longer works.',
  accn='A working Masonic hall: look from Dutton Street. It has opened to visitors during Doors Open Lowell (2024); other times not checked.',
  links=[['Doors Open Lowell: Masonic Temple (2024)','https://doorsopenlowell.org/s/Masonic-Temple-DOL-2024.pdf']],
  conf='mixed',brick='no',bcol='buff'),
]

PIN_NOTES={
 'commerce-trust-building-kansas-city-mo':'Address point for 922 Walnut Street, looked at on the aerial.',
 'the-tavern-eufaula':'Address point for 105 Riverside Drive, looked at on the aerial; the Register point is about 600 m west.',
 'mckinney-stables-cuba-ny':'Address point for 105 South Street was on a small shed; moved 80 m south onto the middle of the long barn seen on the leaf-off aerial (the Wikipedia point, 42.21039, -78.27408, agrees).',
 'masonic-temple-lowell':'Address point for 79 Dutton Street, looked at on the aerial.',
}
