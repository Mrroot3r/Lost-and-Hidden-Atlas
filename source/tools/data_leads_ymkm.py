# December 7, 2026: leads from the queue (tools/leadq.py), settled one by one. Facts from the linked sources only,
# read when this was written: Wikipedia articles, National Register records and forms, the owners' own pages,
# SAH Archipedia and the Glover Park history site.
from data_b import N
from data_ma import W
BATCH={'key':'leads_ymkm','label':'Leads settled (December 7, 2026)','added':'2026-12-07 12:51'}
PLACES=[
N('equinox-house-manchester-vt','Equinox House','Manchester','vt','hotel','standing',43.16216,-73.07328,'site','open','drive','hotels','1853',
  "One of the last of Vermont's great nineteenth-century resort hotels. Its north building took in an earlier house and store and opened as the Equinox House in 1853; the south building grew out of Munson's Tavern, an early 1800s inn, and ran as the Taconic until the two were joined. The hotel itself traces its start to the Marsh Tavern of 1769. Mary Todd Lincoln, her son Robert and Ulysses S. Grant stayed here, and it still runs as a resort.",
  "Two long white clapboarded buildings, three storeys high, joined by an enclosed wooden bridge at the second floor, with a two-storey veranda running the length of the Main Street front: fluted round wooden columns on the south building, plain square ones on the north. A marble slab sidewalk and a row of maples run along the front, facing the village green and the courthouse. Inside, the National Register form describes a reception room on fluted wood and cast iron columns and a barrel-vaulted dining room; how much of that survives was not checked.",
  'A Vermont grand hotel of the railroad era that never closed.',
  'A working hotel, The Equinox Golf Resort and Spa, at 3567 Main Street (Route 7A), across from the village green; its restaurants and the Marsh Tavern bar are open to the public. Its own website calls it a four-season resort. The front and the veranda can be seen from the sidewalk at any time.',
  [W('Equinox House Historic District'),['National Register record 72000107','https://npgallery.nps.gov/AssetDetail/NRIS/72000107'],['The Equinox (owner)','https://www.equinoxresort.com/']],
  conf='', th=None, thn=None, brick='no', hours='Open all year (a working hotel)'),
N('herbert-c-hoover-building','Herbert C. Hoover Building (Department of Commerce)','Washington','dc','civic','standing',38.8943,-77.0328,'site','open','walk','',
  '1927–1932',
  "The headquarters of the United States Department of Commerce, on the block between Constitution and Pennsylvania avenues and 14th and 15th streets in the Federal Triangle. Work began on October 4, 1927, while Herbert Hoover was Secretary of Commerce, and the cornerstone was laid on July 10, 1929, early in his presidency. When it was finished in 1932 it was the largest office building in the world. It was named for Hoover in 1981. The National Aquarium was in its basement from 1932 until 2013.",
  "A Classical Revival block of Indiana limestone on a Vermont marble base, with a Doric colonnade on three sides, six interior courtyards and a red Ludowici tile roof. The 15th Street front runs almost three city blocks and has four pedimented pavilions with sculpture by James Earle Fraser, Haig Patigian, Joseph Kiselewski and Ulysses Ricci. The Great Hall at the north end, on Pennsylvania Avenue, keeps its limestone walls, bronze doors, marble floors and bronze chandeliers, restored in the 1990s; it holds the White House Visitor Center.",
  'The largest office building in the world in 1932, and a Doric colonnade blocks long.',
  'Owned by the General Services Administration and used as federal offices. The public may go into the White House Visitor Center in the Great Hall, 1450 Pennsylvania Avenue NW, run by the National Park Service: admission is free and there is airport-style security screening. The Park Service page points to its hours page, which gave no times when this was written. The outside can be seen from the surrounding streets at any time. The nearest Metro station is Federal Triangle.',
  [W('Herbert C. Hoover Building'),['White House Visitor Center (National Park Service)','https://www.nps.gov/whho/planyourvisit/white-house-visitor-center.htm']],
  conf='', th=None, thn=None, brick='no', hours='?', arch='Louis Ayres', archw='Wikipedia: Louis Ayres, a member of the Board of Architectural Consultants, was selected as the architect for the Department of Commerce Building'),
N('wetzell-archbold-farmstead','Wetzell-Archbold Farmstead','Washington','dc','landmark','standing',38.9134,-77.08226,'site','view','drive','','1843',
  "A stone and log farmhouse built by Lazarus Wetzell in 1843, in what was then farm country west of Georgetown. The Glover Park history site calls it the last of Washington's log houses from before the Civil War, and says it has survived to the present. The Historic American Buildings Survey photographed it in 1937, and it was listed on the National Register in 1991.",
  'A farmhouse of stone and log among later houses on Reservoir Road in the Foxhall neighbourhood. What it looks like today, and how much of the log work shows, was not checked. Interior not checked.',
  "One of Washington's last antebellum log houses, still a home.",
  'A private home at 4437 Reservoir Road NW. Not open to the public: look from the street only and do not go onto the property. Street parking only.',
  [W('Wetzell-Archbold Farmstead'),['National Register record 91000395','https://npgallery.nps.gov/AssetDetail/NRIS/91000395'],['Glover Park History: Lazarus Wetzel','https://gloverparkhistory.com/cemeteries/buried-in-holy-rood/lazarus-wetzel/']],
  conf='', th=None, thn=None, brick='no', arch='Lazarus Wetzell', archw='National Register record 91000395 names Wetzell, Lazarus as architect; Wikipedia: built by Lazarus Wetzell in 1843'),
N('charles-baber-cemetery-gatehouse','Charles Baber Cemetery gatehouse','Pottsville','pane','burial','standing',40.68042,-76.20815,'area','view','drive','cemeteries','1867',
  "Charles Baber Cemetery fills about 25 acres of central Pottsville between 12th and 16th streets, inside a stone wall built in the 1800s by the Madera family, stonemasons. SAH Archipedia dates the cemetery to 1867 and says the nurseryman Thomas Meehan presumably laid out its grounds. Its gatehouse, on the line of 14th Street, is in the Egyptian Revival style long tied to funeral architecture, flanked by stone cubes topped with cavetto cornices. A barn behind the Chapel of the Resurrection burned in 1898.",
  'The Egyptian Revival gatehouse with its flanking stone cubes, facing Market Street on the line of 14th Street, and the old stone wall round the grounds. The Chapel of the Resurrection is inside the cemetery. Interior not checked.',
  'An Egyptian Revival cemetery gate in the coal country.',
  'The gatehouse and the wall can be seen from Market Street at 14th Street. No page from the cemetery giving visiting hours was found when this was written, so the grounds are not marked as open. Street parking.',
  [W('Charles Baber Cemetery'),['SAH Archipedia: Charles Baber Cemetery (PA-02-SC11)','https://sah-archipedia.org/node/18719']],
  conf='', th=None, thn=None, brick='?'),
]
PIN_NOTES={
 'equinox-house-manchester-vt':'Coordinate from the Atlas lead row, near the Register form point (43 09 40 N, 73 04 23 W); the aerial shows it on the hotel buildings behind the Main Street front.',
 'herbert-c-hoover-building':'Wikipedia infobox coordinate, in the middle of the block; the aerial shows it on the building, in one of its courtyards.',
 'wetzell-archbold-farmstead':'ArcGIS address lookup for 4437 Reservoir Road NW; the aerial shows a house in the ring. The federal land map puts the point in National Capital Parks land, which the park next door may explain; the address is a private home.',
 'charles-baber-cemetery-gatehouse':'ArcGIS lookup of Market Street and 14th Street, where SAH Archipedia puts the gatehouse; the gatehouse itself was not picked out, so the pin marks the area; the aerial shows the cemetery grounds and gravestones just north of Market Street here.',
}
