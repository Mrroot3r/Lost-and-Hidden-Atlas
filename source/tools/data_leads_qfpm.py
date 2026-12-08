# December 8, 2026: a leads session. Five places from the leads queue (tools/leadq.py), in five states and one province.
# Each lead's row (or the video that named it) was a tip only: every fact below comes from a page opened in this session,
# named in the place's links.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
ST='Street parking only; no lot was looked for.'

BATCH={'key':'leads_qfpm','label':'Leads: New Haven, Grafton, Calgary, Mesilla, West Allis','added':'2026-12-08 10:53'}

PLACES=[
N('old-yale-library-dwight-hall','Dwight Hall, the old Yale College Library','New Haven','ctsw','civic','standing',41.30897,-72.92926,'site','view','walk','','1842–1847',
  'Yale College\'s first library building of its own, designed by Henry Austin (with Town and Davis, by SAH Archipedia) in the Gothic Revival style and built of Portland, Connecticut brownstone. Wikipedia gives 1842–1846 for the building and SAH Archipedia 1842–1847. It was built to resist fire, with brownstone walls, tin roofs, brick-vaulted cellar ceilings and masonry firewalls between its five halls. It stayed the main library until the later libraries took over, and after Sterling Memorial Library opened in 1930 Charles Z. Klauder remodelled it in 1930–1931 for Yale\'s student Christian association, Dwight Hall; its central reading room became Dwight Memorial Chapel. The first Dwight Hall, a brownstone of 1886 nearby, was pulled down in 1926.',
  'A brownstone front on the Old Campus with two octagonal towers with domed tops and a tall pointed-arch window over the door; each alcove inside has a matching window outside. The leaded glass with Gothic tracery was put in later. Inside, the old reading room is the chapel, used for services of several faiths; its painted decoration was conserved in 2015 (Wikipedia). Interior hours not checked.',
  '',
  'Owned by Yale University, at 67 High Street; it houses the Dwight Hall student service organization and the University Chaplain\'s Office. See it from High Street and the Old Campus. '+ST,
  [W('Dwight Hall at Yale'),L('SAH Archipedia: Dwight Hall','https://sah-archipedia.org/buildings/CT-01-009-0027')],
  conf='mixed',brick='no',arch='Henry Austin; Town and Davis; Charles Z. Klauder',archw='SAH Archipedia: built 1842-1847 by Henry Austin with Town and Davis, renovated 1930-1931 by Charles Zeller Klauder; Wikipedia names Henry Austin'),
N('paris-mason-building-grafton','Paris Mason Building','Grafton','il','landmark','standing',38.97071,-90.45015,'area','view','walk','','c. 1840',
  'A small house and warehouse built about 1840 for Paris Mason, brother of Grafton\'s founder James Mason; when it was built it stood on the riverfront. It is a four-room hall-and-parlor house of rock-faced limestone, plain but for its limestone lintels and sills, and is an early example of the local limestone building that boomed round Grafton in the 1850s. It went on the National Register in 1994.',
  'The rock-faced limestone walls with dressed lintels and sills over the windows. Interior not checked.',
  '',
  'A private building at 100 N. Springfield Street: see it from the street. '+ST,
  [W('Paris Mason Building'),L('National Register record 94000017','https://npgallery.nps.gov/AssetDetail/NRIS/94000017')],
  brick='no'),
N('reader-rock-garden-calgary','Reader Rock Garden','Calgary','ab','inst','standing',51.03007,-114.05647,'site','public','walk','','1913–1943',
  'An Arts and Crafts alpine rock garden built into a steep hillside beside Union Cemetery by William Roland Reader, Calgary\'s superintendent of parks and cemeteries from 1913 to 1942, round the superintendent\'s house of 1912. Its rock paths, steps, retaining walls, pools and a stream made beds for thousands of native and imported plants, and it served as a testing ground for what would grow here. It was neglected and revived several times between 1950 and 1990; the garden and a reconstruction of the superintendent\'s cottage (2005, on the site of the original) reopened in 2006. It is a provincial historic resource and was made a National Historic Site of Canada in 2018.',
  'The stone pathways, steps and retaining walls of the high rockery, the pools, stream and small bridge of the west garden, and the gazebo by the house. The house is a reconstruction, not the original, and holds a café.',
  '',
  'A City of Calgary park, 325 25 Avenue S.E., within Union Cemetery; free parking (City of Calgary page). Used for weddings and events, which are booked through the city.',
  [L('City of Calgary: Reader Rock Garden','https://www.calgary.ca/parks/reader-rock-garden.html'),L('Parks Canada: Reader Rock Garden National Historic Site','https://www.pc.gc.ca/apps/DFHD/page_nhs_eng.aspx?id=15652'),L('Canada\'s Historic Places: Reader Rock Garden','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=7915')],
  brick='?',hours='Sunrise to sunset (City of Calgary page)'),
N('mesilla-plaza-nm','Mesilla Plaza','Mesilla','nm','town','standing',32.27431,-106.79546,'site','public','walk','','1848–',
  'The square at the heart of Mesilla, a town made by Mexican decree in 1848 for Mexican citizens who wanted to stay on Mexican soil after the war. The Gadsden Purchase took it into the United States, and on November 18, 1854 the United States flag was raised on the plaza. The town was a stop of the Butterfield Overland Mail and a military post for each side in turn in the Civil War, and on August 27, 1871 two rival political rallies here turned into a riot in which nine people were killed. The plaza and the buildings round it were made a National Historic Landmark in 1961.',
  'The plaza, once bare earth, is now grass with brick walks and a bandstand of the 1970s. The Basilica of San Albino (1906) is on the north side; buildings of the 1850s in the Territorial style line the east and west sides, among them the old Butterfield stage ticket office and waiting room. Many were houses and are now shops and restaurants.',
  '',
  'Public plaza owned by the town of Mesilla. Parking lots are mapped beside it on Calle de Guadalupe and Calle de Parian; who owns them was not checked.',
  [W('Mesilla Plaza')],
  brick='?'),
N('allis-chalmers-tractor-offices-west-allis','Allis-Chalmers tractor division offices','West Allis','wi','industry','standing',43.01972,-88.00025,'site','view','walk','','1928; 1931',
  'Two brick office buildings that survive from the Allis-Chalmers West Allis Works, once among the largest manufacturing plants in the country. The two-storey building at 1139 S. 70th Street was built in 1928 as the first office of the company\'s tractor division and became a showroom for tractors and farm machinery in 1931, when the five-storey building beside it, 1135 S. 70th Street, was built with a machinery showroom on its ground floor and the tractor and farm machinery offices above. That division was sold in 1985, and the company went bankrupt in 1987. Much of the works has been pulled down, and the five-storey main office block across the street (1902–1965) was demolished in 2020. Both survivors are now used by the West Allis-West Milwaukee School District.',
  'The five-storey building has a shaped, crenellated parapet over corbelled brick and a limestone band under the fourth-floor windows; the windows are modern replacements. The two-storey 1928 building beside it has corner pilasters with raised brick boxes, corbelled brick and a shaped parapet. Other works buildings survive nearby along W. Washington Street, used by businesses. Interior not checked.',
  '',
  'School district buildings on S. 70th Street: see them from the street. '+ST,
  [L('Wisconsin Historical Society, Architecture and History Inventory 145103: New Tractor Division Office Building','https://www.wisconsinhistory.org/Records/Property/HI145103'),L('Wisconsin Historical Society, Architecture and History Inventory 232217: Tractor Division Office Building','https://wisconsinhistory.org/Records/Property/HI232217'),L('Wisconsin Historical Society, Architecture and History Inventory 9203: Office Building (demolished 2020)','https://www.wisconsinhistory.org/Records/Property/HI9203')],
  brick='?'),
]

PIN_NOTES={
 'old-yale-library-dwight-hall':'Address lookup point for 67 High Street, on a towered building on the west side of the Old Campus on the aerial.',
 'paris-mason-building-grafton':'Address lookup point for 100 N. Springfield Street; the aerial shows trees there and the house could not be picked out, so the pin marks the area. Wikipedia gives a point about 75 m north.',
 'reader-rock-garden-calgary':'OpenStreetMap point for the Reader Rock Garden park, on the wooded hillside above Union Cemetery; the house is the building about 70 m east.',
 'mesilla-plaza-nm':'Wikipedia coordinate, on the plaza and its bandstand on the aerial.',
 'allis-chalmers-tractor-offices-west-allis':'Address lookup point for 1135 S. 70th Street, on a tall building on the west side of the street on the aerial.',
}
