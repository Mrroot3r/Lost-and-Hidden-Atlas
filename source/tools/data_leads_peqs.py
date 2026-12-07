# Leads queue, December 7, 2026: eight places from the leads list, the notes and the video records, each from sources read for it.
from data_b import N
from data_ma import W

BATCH={'key':'leads_peqs','label':'Leads: a Brooklyn skyscraper, a moved mansion, a hat-shaped diner, two New England meeting places and more','added':'2026-12-07 19:55'}

PLACES=[
N('temple-bar-building-brooklyn','Temple Bar Building','Brooklyn (Downtown)','nyc','civic','standing',40.69267,-73.99110,'exact','view','walk','','1899–1901',
  'A 13-storey office building on the northwest corner of Court and Joralemon Streets, begun in 1899 and opened in 1901 on the site of the old Hamilton Building. It was the last and largest of the skyscrapers designed by the Brooklyn architect George L. Morse, and for a time the tallest building in Brooklyn. It was built as a home for lawyers near the courts, hence the name.',
  look='Look up: three copper-clad cupolas, gone green, with sculpted female faces and cresting along the top, rows of lion heads, bands of cornices and a balcony on the upper floors. Interior not checked.',
  accn='A private office building at 44 Court Street; look from the public sidewalks of Court and Joralemon Streets, across from Borough Hall. The Borough Hall subway station is a block away.',
  links=[['Brownstoner: Building of the Day, 44 Court Street','https://www.brownstoner.com/architecture/building-of-the-47'],
         ['Old First Reformed Church: George L. Morse fact sheet (PDF)','https://oldfirstbrooklyn.org/wp-content/uploads/2021/03/OF-Architect_George-L-Morse_factsheet_rev-2021.pdf']],
  brick='?',arch='George L. Morse',archw='Brownstoner (Building of the Day, 44 Court Street) and the Old First Reformed Church fact sheet on George L. Morse both name him as architect'),

N('wesley-building-philadelphia','Wesley Building (Robert Morris Hotel)','Philadelphia','pae','hotel','standing',39.95529,-75.16820,'exact','view','walk','','1914–1922',
  'Built for the Methodist Church\'s Board of Home Missions as offices and a hotel, at the corner of 17th and Arch Streets. The first six storeys went up in 1914 and 1915 and eight more were added in 1921 and 1922, when it became the Robert Morris Hotel; the old cornice still shows above the sixth floor. Ballinger & Perot designed it in the Gothic Revival style. It was turned into apartments in 2012.',
  look='Gothic Revival terra cotta detail over the whole front, the old cornice line above the sixth floor, and the hotel\'s carved terra cotta entrance on Arch Street. Interior not checked.',
  accn='A private apartment building at 1705 Arch Street; look from the public sidewalks of Arch and 17th Streets, across from the Comcast Center.',
  links=[W('Wesley Building (Philadelphia)'),
         ['National Register record 84003581','https://npgallery.nps.gov/AssetDetail/NRIS/84003581'],
         ['Philadelphia Public Art: the Robert Morris entrance','https://www.philart.net/art/The_Robert_Morris_Entrance/326.html']],
  brick='?',arch='Ballinger & Perot',archw='Wikipedia (Wesley Building): designed by Ballinger & Perot; the National Register record lists the Ballinger Co. and Horace W. Castor'),

N('kensington-town-house-nh','Kensington Town House','Kensington','nhl','civic','standing',42.93167,-70.94528,'site','open','drive','','1846',
  'Kensington\'s only town hall built for the purpose, put up in 1846 after the town\'s second meeting house of 1770–71 was taken down; stones from the old foundation went into the new one, and it may hold old timbers too. It was enlarged in the 1880s, and a two-storey addition with a stage was made in 1918. Town meetings, dances and balls were held in its hall until the 1970s.',
  look='A one-and-a-half-storey clapboarded Greek Revival hall with two front doors framed by pilasters and peaked entablatures, corner pilasters, and a flag flown from the gable. It stands in a small cluster at the town centre with two Greek Revival churches. The town offices are in the basement. Interior not checked.',
  accn='Town of Kensington, at 95 Amesbury Road (Route 150) at Osgood Road. The town offices are open on weekdays; the town\'s front page gave no regular hours when read, so call or check before going in. The outside can be seen from the road.',
  hours='?',
  links=[W('Kensington Town House'),
         ['National Register record 13000155','https://npgallery.nps.gov/AssetDetail/NRIS/13000155'],
         ['Town of Kensington','https://www.kensingtonnh.gov']],
  brick='no',bcol='none'),

N('union-meetinghouse-kensington-nh','Union Meetinghouse (Universalist Church)','Kensington','nhl','worship','standing',42.93132,-70.94528,'area','view','drive','','1839–1840',
  'Built in 1839 and dedicated in 1840 as a meeting house shared by several Protestant groups, at a time when Baptists and Quakers were growing and the Congregationalists had split. By 1865 the others had folded or built their own churches and the Universalists had it to themselves; the town deeded them the land in 1915. It was restored in 2024 and still holds summer services.',
  look='A clapboarded Greek Revival church with a pedimented front, two doors with sidelights, and a two-stage tower with Gothic pinnacles at the corners (added later). Wikipedia says the inside keeps its original layout, pulpit and fittings. Open for summer services; no times were found.',
  accn='The Universalist Society\'s church at 97 Amesbury Road (Route 150), at the south end of the town centre beside the Town House. Seen from the road; no page of its own with service times was found.',
  links=[W('Union Meetinghouse-Universalist Church'),
         ['National Register record 13000008','https://npgallery.nps.gov/AssetDetail/NRIS/13000008']],
  brick='no',bcol='none'),

N('miners-hat-kellogg','Miner\'s Hat','Kellogg','id','landmark','standing',47.5362,-116.1134,'site','view','drive','','1940',
  'A diner and drive-in built in 1940 in the shape of a miner\'s helmet, opened by Mary Etta Page and her two daughters on the eastern edge of Kellogg, on what was then U.S. Highway 10, to feed travellers, locals and miners. It was sold in 1967 and became the office of Miner\'s Hat Realty, when a flat-roofed addition with a carport was built. It was listed on the National Register in 2021 as a rare piece of roadside architecture built to look like what it stood for.',
  look='The round hat, 20 feet across and about 20 feet tall, with a shingled dome, a flat brim round its foot, a brick chimney on top, and a steel copy of a carbide headlamp over the door that still lights. Windows and wall cladding have been replaced.',
  accn='Private offices at 300 East Cameron Avenue; look from the street.',
  links=[W("Miner's Hat"),
         ['National Register nomination (Idaho State Historical Society, PDF)','https://history.idaho.gov/wp-content/uploads/Miners_Hat_100007007.pdf']],
  brick='?'),

N('gustaf-adolph-lutheran-church-new-sweden','Gustaf Adolph Lutheran Church','New Sweden','men','worship','standing',46.93862,-68.12000,'site','view','drive','','1879–1881',
  'The church of the Swedish settlers whom Maine recruited to Aroostook County in 1870. They held Lutheran services from 1871, began planning a church in 1874, finished the main building in 1880 and dedicated it in 1881 as the First Swedish Evangelical Church in Maine; it took the name of King Gustavus Adolphus in 1896. Svea Hall, the parish hall, was added in 1911–12, and in 1930 the inside was renovated and the clapboards covered in stucco.',
  look='A stuccoed church with lancet windows, a two-stage tower with a belfry and an octagonal steeple, and a stained-glass window over the double front door. Wikipedia describes white plastered walls, dark pews, painted woodwork, a carved oval altar rail and a large painting of Christ at Gethsemane behind the altar; Svea Hall has pressed-metal walls and ceilings. Interior seen only at services; no times were found.',
  accn='An active Lutheran church at 29 Capitol Hill Road, about half a mile north of Route 161. Seen from the road; the church\'s old web address now leads to an unrelated site, and no service times were found.',
  links=[W('Gustaf Adolph Lutheran Church'),
         ['National Register record 97000608','https://npgallery.nps.gov/AssetDetail/NRIS/97000608']],
  brick='no',bcol='none'),

N('warder-totten-house-dc','Warder-Totten House (Warder Mansion)','Washington','dc','landmark','standing',38.92404,-77.03602,'exact','view','walk','','1885–1925',
  'Benjamin H. Warder, a farm machinery maker, had H. H. Richardson\'s firm design his house at K Street in 1885; Richardson died in 1886 and his firm finished it. In 1923 it was to be torn down for offices, and the architect George Oakley Totten Jr. bought the stone and much of the woodwork and rebuilt it on 16th Street by 1925 as apartments. It later housed the National Lutheran Council and a law school, stood empty and burned-out after 1986, and was restored in 2001–02 as the front of an apartment complex.',
  look='Smooth sandstone, not the rough granite of most Richardson work: a round tower with the entrance, round-arched doorway, stone mullions, egg-and-dart bands, a red tile roof with copper work, and a low arcaded wall Totten added along the front. The front door is a cast of the original, which went to the Smithsonian. A nine-storey addition rises behind. It is the only building by Richardson\'s firm left in Washington.',
  accn='Private apartments at 2633 16th Street NW, between Euclid and Fuller Streets; look from the sidewalk. Meridian Hill Park is across 16th Street.',
  links=[W('Warder Mansion'),
         ['National Register nomination (PDF)','https://npgallery.nps.gov/GetAsset/2492f022-d359-430b-aaf7-9047089546ce']],
  brick='no',bcol='none',arch='H. H. Richardson; Shepley, Rutan and Coolidge',builder='George Oakley Totten Jr. (rebuilt it, 1923–25)',archw='National Register nomination: commissioned from the firm of H. H. Richardson in 1885, the design owed more to his assistants George F. Shepley and Charles A. Coolidge; rebuilt on this site by Major George Oakley Totten Jr. in 1925'),

N('madison-county-courthouse-canton-ms','Madison County Courthouse','Canton','ms','civic','standing',32.61330,-90.03563,'exact','view','walk','','c. 1857',
  'The Greek Revival courthouse in the middle of Canton\'s square, about 1857, by the architect Joseph Willis. The square was laid out in the 1830s when Canton became the county seat. The Register form of 1982 calls it one of seven courthouses left in Mississippi from before the Civil War, and the best kept of them, largely unaltered.',
  look='A two-storey building of red brick (as photographs on Wikimedia Commons show) with white-painted columns and trim, with a big central cupola and lantern, Doric porticos of four columns on the east and west fronts, two columns set in the north and south entrances, and tall pilasters between the bays; the second floor holds the courtroom. A cast iron fence of 1858, made by T. T. Baker of Cincinnati, rings the square, and turn-of-the-century store blocks face it on four sides. Interior not checked.',
  accn='Madison County\'s courthouse square, bounded by Center, Liberty, Peace and Union Streets; the square and its paths are open ground. Whether the building is still used as a courthouse and when it opens was not checked.',
  links=[['National Register record 82004895 (Canton Courthouse Square Historic District)','https://npgallery.nps.gov/AssetDetail/NRIS/82004895'],
         ['National Register nomination (PDF)','https://npgallery.nps.gov/GetAsset/4eff13b5-5967-410a-8f5c-cb97ec7b5378']],
  brick='yes',bcol='red',arch='Joseph Willis',archw='National Register nomination of the Canton Courthouse Square Historic District (1982): "Madison County Courthouse. Ca. 1857. Greek Revival. Joseph Willis, Architect."'),
]

PIN_NOTES={
 'temple-bar-building-brooklyn':'Address lookup for 44 Court Street, looked at on the aerial.',
 'wesley-building-philadelphia':'Address lookup for 1705 Arch Street, looked at on the aerial.',
 'kensington-town-house-nh':'Wikipedia\'s coordinate, looked at on the aerial.',
 'union-meetinghouse-kensington-nh':'Wikipedia\'s coordinate; on the aerial it falls on trees about 40 m south of the Town House, not on a building, so the pin marks the town centre only.',
 'miners-hat-kellogg':'Wikipedia\'s coordinate, looked at on the aerial.',
 'gustaf-adolph-lutheran-church-new-sweden':'Wikipedia\'s coordinate fell in trees on the west side of Capitol Hill Road; moved 43 m east onto the building with a rear ell on the east side, where Wikipedia puts the church.',
 'warder-totten-house-dc':'Address lookup for 2633 16th Street NW, looked at on the aerial.',
 'madison-county-courthouse-canton-ms':'Put on the building in the middle of the courthouse square, seen on the aerial, between the address points for Union Street and Peace Street.',
}
