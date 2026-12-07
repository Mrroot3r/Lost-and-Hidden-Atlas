# December 7, 2026: places from the leads queue (a scheduled leads session). Each began as a lead: a row in the
# leads list or an earlier note, or a name heard in a video; the lead and the video are tips only. Every fact below
# comes from the sources linked on each place, read when this batch was written.
from data_b import N
from data_ma import W

BATCH={'key':'leads_krso','label':'Leads, December 7 (krso)','added':'2026-12-07 04:50'}

PLACES=[
N('st-francis-hospital-1929-colorado-springs','Old St. Francis Hospital ("the 29 building")','Colorado Springs','co','inst','standing',38.83258,-104.80960,'site','view','drive','','1887–2010; 1929 building',
  'Colorado Springs\' first major hospital grew from an infirmary of about 1887, where Catholic sisters cared for railroad workers hurt building the line to Leadville; it later took tuberculosis patients. It filled nearly a block off East Pikes Peak Avenue between Institute and Prospect streets. The four-storey 1929 building, first of three connected blocks (the others of 1965 and 1973), was a tuberculosis sanatorium with sunrooms and porches. The hospital moved to a new site in 2008, the old one closed in 2010, and Norwood Development Group bought it in 2014; it has stood empty since.',
  'From the street: the 1929 building, four storeys of red brick with ornamented parapet gables over its banks of windows (a 2016 Commons photograph of the old building), the part a petition asked the owner to save. In 2013 a red-brick boiler-house chimney still stood on Colorado Avenue, joined to the hospital by a tunnel. By 2026 windows were broken and boarded and the site was ringed by a barbed-wire and electric fence. Interior closed.',
  'The 1929 sanatorium block of Colorado Springs\' first hospital, empty since 2010.',
  'Private: owned by Norwood Development Group and fenced, with no entry. Look from East Pikes Peak Avenue, Prospect Street and Institute Street; street parking. Hours not applicable.',
  [W('St. Francis Health Center (Colorado Springs, Colorado)'),
   ['Colorado Politics, November 8, 2026: high-voltage fence at derelict hospital','https://www.coloradopolitics.com/2026/11/08/high-voltage-fence-at-derelict-hospital-battles-squatters-explorers/'],
   ['The Gazette, November 24, 2013: At St. Francis, the walls do talk','https://gazette.com/2013/11/24/at-st-francis-the-walls-do-talk-fcb55f0e-bedb-5cc1-a62b-a60707e984eb/']],
  brick='yes',bcol='red'),

N('emma-willard-statue-troy','Emma Hart Willard monument, Russell Sage College','Troy','troy','curio','standing',42.72840,-73.69244,'site','view','walk','','1895',
  'A memorial statue of Emma Hart Willard on the Russell Sage College campus. Its inscription says she established on this spot in 1821 the first permanent seminary in America for the advanced education of women, and that her pupils and friends put it up in 1895.',
  'A seated figure on a tall stone pedestal (a 2021 Commons photograph of Robison Common) carrying the 1895 inscription, on 2nd Street between Congress and Ferry streets.',
  'Her pupils raised it in 1895 on the spot where her seminary began.',
  'On the Russell Sage College campus in downtown Troy; seen from 2nd Street between Congress and Ferry streets (HMdb). Street parking. Campus rules not checked.',
  [['HMdb: Emma Hart Willard','https://www.hmdb.org/m.asp?m=135211'],
   ['Wikimedia Commons: Emma Willard statue, Russell Sage','https://en.wikipedia.org/wiki/File:Emma_Willard_statue_Russell_Sage.jpg']],
  brick='no',bcol='none',stone='IN HONOR OF EMMA HART WILLARD WHO ON THIS SPOT ESTABLISHED AD 1821 THE FIRST PERMANENT SEMINARY IN AMERICA FOR THE ADVANCED EDUCATION OF WOMEN. ERECTED BY HER PUPILS AND FRIENDS AD 1895',
  stonew='The inscription as HMdb and the description of the Commons photograph quote it (capitals as cut not checked)'),

N('little-daisy-hotel-jerome','Little Daisy Hotel','Jerome','az','hotel','standing',34.754525,-112.114341,'site','view','drive','','1918–1938',
  'James "Rawhide" Douglas had the Little Daisy built near his Little Daisy mine as a dormitory for its miners, to designs by Royal Lescher and Leslie J. Mahoney. It was finished in 1918 and opened on January 1, 1919, and closed in 1938 when the mine shut. Douglas sold it in 1953 to William Earl Bell; it fell into disrepair, and owners from 1995 restored it over twelve years as a private house. It is part of the Jerome Historic District, a National Historic Landmark.',
  'The big concrete building on the hillside, seen from downtown Jerome and from Jerome State Historic Park above it. Interior private.',
  'The miners\' dormitory of the Little Daisy mine, now a private house on the hill.',
  'Private house (owned by the Grooms family, as of 2023), at 300 Upper Bell Road; no visits. Look from downtown Jerome or from the Douglas Mansion grounds in Jerome State Historic Park.',
  [W('Little Daisy Hotel'),W('Jerome State Historic Park'),
   ['Arizona State Parks: Jerome period history','https://azstateparks.com/jerome/about-the-mansion/period-history']],
  brick='?',arch='Royal Lescher; Leslie J. Mahoney',archw='Wikipedia, Little Daisy Hotel: Douglas commissioned local architects Royal Lescher and Leslie J. Mahoney (Lescher & Mahoney)'),

N('forge-farm-warwick','Forge Farm (birthplace of Nathanael Greene)','Warwick','ribay','landmark','standing',41.64137,-71.44683,'site','view','drive','','1684',
  'One of the oldest farms in Rhode Island, settled by the Greene family in the mid-1600s, with a family forge and grist mill on the stream. The core of the house was built in 1684 by James Greene, and the house was added to many times in the 1700s and 1800s. General Nathanael Greene was born here in 1742. Listed on the National Register in 1974.',
  'The farmhouse stands on high ground above Forge Road, up a gravel drive: a centre-chimney house of two and a half storeys on a low fieldstone basement, with mid-Victorian additions. Interior private.',
  'Where Nathanael Greene was born, still a family farm.',
  'Private: the 1974 Register form names it a private residence, and Archipedia says it is still owned by the Greene family. Look only from Old Forge Road; do not go up the drive. How much of the house shows from the road was not checked.',
  [W('Forge Farm'),['Register form (Rhode Island Historical Preservation and Heritage Commission)','https://preservation.ri.gov/pdfs_zips_downloads/national_pdfs/warwick/warw_forge-road-40_forge-farm.pdf'],
   ['SAH Archipedia: Greene House (Forge Farm)','https://archipediavm.upress.virginia.edu/buildings/RI-01-WA9']],
  brick='?'),
]

PIN_NOTES={
 'st-francis-hospital-1929-colorado-springs':'The address point for 825 East Pikes Peak Avenue fell on a small building at the street corner; moved about 80 m onto the main hospital complex seen on the aerial. Which block is the 1929 building was not settled from the aerial, so the pin marks the hospital site.',
 'emma-willard-statue-troy':'HMdb position for the Emma Hart Willard monument.',
 'little-daisy-hotel-jerome':'Wikipedia coordinate for the Little Daisy Hotel.',
 'forge-farm-warwick':'Wikipedia\'s coordinate (41.63861, -71.45167) fell in woods about 600 m away. The pin is the address point for 40 Old Forge Road (the Register form gives 40 Forge Road), which falls on a white house on rising ground about 100 m from the road on the aerial. Not confirmed on the ground that this is the 1684 house.',
}
