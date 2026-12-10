# December 10, 2026: leads from the queue (tools/leadq.py), settled one by one.
# Sources read: National Register records and forms (Pendergast headquarters, Tivoli Brewery, Johnson Cabin);
# Wikipedia; the Wisconsin Historical Society's property record and Urban Milwaukee (Wells Building); the Auraria
# Campus pages (Tivoli); Parks Canada's directory (Arvida); HistoricPlaces.ca (Georgetown); the Utica Free Academy
# alumni association and WIBX/96.1 The Eagle (Utica); the Blue Springs town page (Johnson Cabin).
from data_b import N
from data_ma import W
BATCH={'key':'leads_zmws','label':'Leads settled: Pendergast\'s headquarters, the Tivoli Brewery, Arvida and four more','added':'2026-12-10 19:53'}

PLACES=[
N('pendergast-headquarters-kc','Thomas J. Pendergast Headquarters (Jackson County Democratic Club)','Kansas City','kcmo','civic','standing',39.08995,-94.58406,'site','view','walk','','1926',
  'A small two-storey brick building at 1908 Main Street, put up in 1926 for $15,000 as the headquarters of the Jackson County Democratic Club, the political machine of the Kansas City boss Tom Pendergast. '
  'He ran the machine from his office upstairs until the late 1930s, with a door through to the Monroe Hotel next door, which he also owned. After he came out of prison for tax evasion a federal court had the door sealed and barred him from politics. '
  'Raymond H. Sanneman designed it and the Fleming-Gilcrist Construction Company built it. It was listed on the National Register in 2011.',
  look='A two-part commercial front on Main Street: buff brick laid all in stretchers, a shop window at street level, and two pairs of sash windows above, with limestone sills, a denticulated limestone stringcourse and stone accents at the corners (Register form, 2011). The storefront frame is modern aluminium. Interior not checked.',
  accn='A private building on Main Street in the Crossroads, just south of the Monroe Hotel: look from the street. Street parking nearby.',
  links=[['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/11000764'],['National Register nomination form (Missouri State Parks)','https://mostateparks.com/sites/g/files/zuston361/files/media/pdf/2025/02/pendergast-thomas-j-headquarters.pdf'],W('Monroe Hotel'),['Clio: Jackson County Democratic Club (Tom Pendergast Headquarters)','https://theclio.com/entry/156605']],
  conf='', brick='no', bcol='buff', hours='', arch='Raymond H. Sanneman', builder='Fleming-Gilcrist Construction Company', archw='National Register form: "designed by Kansas City architect Raymond H. Sanneman and constructed by the Fleming-Gilcrist Construction Company"'),

N('wells-building-milwaukee','Wells Building','Milwaukee','wi','civic','standing',43.03912,-87.90677,'exact','view','walk','','1901',
  'A fifteen-storey office tower at East Wisconsin Avenue and North Milwaukee Street, built for the real-estate man Daniel Wells Jr. and opened in 1901 as Milwaukee\'s largest office block. Henry C. Koch and Company designed it in the Beaux-Arts manner. '
  'The Milwaukee Athletic Club had rooms in it from 1902 until 1917. Its great terracotta cornice was taken off after the Second World War and the top was finished in plain brick, which is why the upper floors look so different from the lower ones. It stands in the East Side Commercial Historic District.',
  look='The first two storeys keep most of their copper and cast-bronze facing, and the floors above their pressed brick and terracotta. The arched entrance has inset tile, the vestibule a domed mosaic ceiling and the lobby white marble panelling (Wisconsin Historical Society). Whether the lobby may be visited was not checked.',
  accn='A private office building at 324 East Wisconsin Avenue: look from the street. Street parking and garages downtown.',
  links=[['Wisconsin Historical Society: property record, Wells Building','https://wisconsinhistory.org/Records/Property/HI16188'],['Urban Milwaukee: Wells Building','https://urbanmilwaukee.com/building/wells-building']],
  conf='', brick='no', bcol='buff', hours='', arch='Henry C. Koch and Company', archw='Wisconsin Historical Society property record: "Architect: Henry C. Koch And Co"'),

N('tivoli-brewery-denver','Tivoli Brewery (Tivoli Student Union)','Denver','co','industry','standing',39.74470,-105.00564,'site','open','walk','','1882–1969',
  'The old Tivoli brewery on the Auraria campus. Moritz Sigi founded a brewery here in 1864; Wikipedia gives that as the year the building went up, and the campus\'s own history says it was built in 1870 as part of Sigi\'s Colorado Brewery. '
  'The Register form dates the Turnhalle building, built for Vorkwaert\'s Turnhalle, to 1882, and the four-storey tower building to 1890–1891, when it housed the Milwaukee Brewery Company; in 1901 that company merged into the Tivoli-Union Brewery. Beer was made here, with a break for Prohibition, until the brewery closed in 1969 after the Platte River flood of 1965 and a strike. '
  'After years empty it became a shopping centre in the 1980s and, from 1994, the student union for the three schools on the campus. Wikipedia names Frederick C. Eberley as its architect; the Register record gives the architect as unknown.',
  look='The tower building with its central tower, the plainer two-storey Turnhalle beside it with its name and date carved in stone under the cornice, and the overpass that joins them (Register form, 1973, when the brick was painted white). Inside, the copper brewing kettles and a barrel lift seen from two levels are kept (Wikipedia).',
  accn='Owned by the Auraria campus; 900 Auraria Parkway. The building is open to the public in the hours its page gives; weekends are card access only, and it closes for campus breaks. Campus parking lots charge a fee.',
  hours='Monday to Thursday 6:30 a.m. to 8 p.m.; Friday 6:30 a.m. to 5 p.m.; weekends card access only',
  links=[W('Tivoli Brewery Company (building)'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/73000469'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/1773a917-d039-46ca-bb6c-60f7b344e7aa'],['Auraria Campus: History of the Tivoli','https://aurariacampus.edu/services-departments/tivoli-union/tivoli-history/'],['Auraria Campus: Tivoli Student Union','https://aurariacampus.edu/services-departments/tivoli-union/']],
  conf='mixed', brick='?'),

N('arvida-company-town-saguenay','Arvida','Saguenay','qc','town','standing',48.43058,-71.17729,'area','public','walk','','1926–1950',
  'A company town built for the workers of Canada\'s first aluminium works. Founded in 1926 to house the workers of the Alcoa aluminium plant, its first part, round Oersted Park, was called "the city built in 135 days": 270 houses went up in that time. '
  'The town was planned as a whole and built in three phases up to 1950, with wide tree-lined boulevards, curving streets and houses set back from them in many styles, some of them in a regional manner. It was made a National Historic Site of Canada in 2012.',
  look='Oersted Park and the streets round it, the first nucleus of the town, and the boulevards running northwest from the aluminium plant along the Saguenay River (Parks Canada). The houses are private homes.',
  accn='Public streets in the Arvida district of Jonquière, Saguenay. The houses are private homes: look from the street. The pin is on Rue Oersted, beside the park.',
  links=[['Parks Canada: Arvida National Historic Site of Canada','https://www.pc.gc.ca/apps/dfhd/page_nhs_eng.aspx?id=13336'],['Ville de Saguenay: Arvida, national recognition','https://arvida.saguenay.ca/en/heritage-recognition/various-heritage-statuses/national-recognition']],
  conf='', brick='?', hours=''),

N('utica-free-academy-kemble-street','Utica Free Academy (Kemble Street)','Utica','mohw','civic','standing',43.09317,-75.24155,'site','view','walk','burned','1899–1990',
  'Utica\'s high school on Kemble Street, built of light-coloured brick and limestone in a classical style. Fire gutted the nearly finished building on April 5, 1898; it was rebuilt and opened on September 11, 1899. Fire struck again on April 27, 1908, and the rebuilt school held 850; it was doubled in size in 1917. '
  'The school was renamed Utica Senior Academy in 1987 and closed about 1990 (the alumni association says it was sold at auction by 1993); the building became a senior care and nursing centre, opened in 1995.',
  look='A large school building with later wings, now a rehabilitation and nursing centre and a family medicine centre on Hobart Street; the old gymnasium was offered for sale by the city\'s urban renewal agency. Which parts are of 1899 and which of the later rebuilding was not checked. Interior not checked.',
  accn='A working nursing and rehabilitation centre on Kemble Street: look from the street and do not go in. Street parking nearby.',
  links=[['Utica Free Academy Alumni Association: Legacy','https://www.ufaalumni.org/legacy'],['96.1 The Eagle: the gym portion of the former Utica Free Academy is for sale','https://961theeagle.com/the-gym-portion-of-the-former-utica-free-academy-is-for-sale-for-200k/'],W('Utica Free Academy')],
  conf='mixed', brick='no', hours=''),

N('hebert-machine-shop-georgetown-pe','Francis Hebert Machine Shop (former glebe school)','Georgetown','pe','civic','standing',46.18398,-62.53060,'exact','view','walk','','c1845',
  'A one-and-a-half-storey wooden building put up about 1845 as a church hall near Holy Trinity Anglican Church. From 1847 it was the church\'s glebe school, the "Infant School", where James Easton, a lay reader, was master until 1903. '
  'When enrolment fell the church sold it, about 1930, to James Jardine, a mechanic, who moved it several hundred feet north to its present lot as his workshop; a later owner, from 1972, used it as a workshop too.',
  look='Wood frame and wood shingles with a weathered look, a gable roof with some of its bargeboard trim left, many-paned windows, the door in the gable end and a shed-roofed addition at the back. Old photographs show much more Gothic Revival detail, and the small entrance porch is gone. Inside, wooden pegs fix the braces to the rafters (HistoricPlaces.ca). Interior not checked.',
  accn='Private property at 45 Victoria Street: look from the street. Holy Trinity Church, where it first stood, is a short walk south.',
  links=[['HistoricPlaces.ca: Francis Hebert Machine Shop','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=11328']],
  conf='', brick='no', bcol='none', hours=''),

N('johnson-cabin-museum-blue-springs','Johnson Cabin Museum','Blue Springs','ne','landmark','standing',40.140662,-96.662267,'site','open','walk','','1855',
  'A split-log cabin of 1855, fourteen by sixteen feet with a loft, built by the Reverend James H. Johnson, a Methodist minister who came to preach to the Otoe-Missouria. '
  'A local Pioneer Club moved it a mile and a half into the Blue Springs City Park on February 22, 1949, set it on a concrete floor and gave it a new roof, and it opened as a local history museum in May 1950, an early case in Nebraska of a pioneer cabin made into a museum. It was listed on the National Register in 2015 and repaired again in 2019–2021.',
  look='The log walls with v-notch and half-dovetail corners; the roof, gable ends, windows and a chimney of bricks taken from the old Blue Springs Methodist Church all date from the 1949 move. A stone hitching post and an old iron plow stand in front (Register form). Inside are the museum\'s local history collections.',
  accn='In Blue Springs City Park, on the east side near the creek and the tennis courts, facing A Street; park in the town park. The town\'s page gives the open days and a number to call for a showing by appointment.',
  hours='Open days in 2026: Memorial Day 11 a.m. to 2 p.m., and Sam Wymore Days (June 13) noon to 4 p.m.; other times by appointment',
  links=[['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/15000488'],['National Register nomination form','https://npgallery.nps.gov/GetAsset/c08d519c-74a7-4614-951c-7c89067815eb'],['Blue Springs: Johnson Cabin Museum','https://www.bluespringsne.com/cabin']],
  conf='', brick='some', bcol='red'),
]

PIN_NOTES={
 'pendergast-headquarters-kc':'The address point for 1908 Main Street from the county geocoder; on the aerial it falls on the row of buildings on the west side of Main, south of the Monroe Hotel.',
 'wells-building-milwaukee':'The address point for 324 East Wisconsin Avenue, on the corner building at North Milwaukee Street.',
 'tivoli-brewery-denver':'The middle of the Tivoli Student Union building as OpenStreetMap maps it, about 100 m west of Wikipedia\'s coordinate, which fell on the open plaza beside it; on the aerial the pin is on the building\'s roofs.',
 'arvida-company-town-saguenay':'A point on Rue Oersted from OpenStreetMap, beside Oersted Park, the first part of the town; the district spreads well beyond it.',
 'utica-free-academy-kemble-street':'The address point for 1445 Kemble Street; on the aerial it falls on the large former school building, now the nursing centre.',
 'hebert-machine-shop-georgetown-pe':'The address point for 45 Victoria Street, which agrees with the Canadian Register\'s position.',
 'johnson-cabin-museum-blue-springs':'The National Register list\'s coordinate for the cabin, in Blue Springs City Park.',
}
