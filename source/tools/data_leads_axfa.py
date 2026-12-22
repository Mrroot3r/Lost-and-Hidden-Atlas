# December 22, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: the Manhattan Building, Muskogee; the Blair Flats (Angus Hotel), Saint Paul;
# Bassett's Lock (old Champlain Canal Lock 12), Greenwich, New York; the First Congregational
# Church and Cemetery, Lewis, New York; Bonnie Blink, the Maryland Masonic Homes, Cockeysville.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_axfa','label':'Leads settled: a Muskogee skyscraper, the Angus Hotel, a Champlain Canal lock, a Lewis church and Bonnie Blink','added':'2026-12-22 09:54'}

PLACES=[
N('manhattan-building-muskogee','Manhattan Building (Phoenix-Manhattan Building)','Muskogee','ok','civic','standing',35.74962,-95.37208,'site','view','drive','','1911',
  'An eight-storey office block put up in 1911 by the Manhattan Construction Company for $165,000, one of five tall buildings of 1910 to 1912 that the National Register lists together as Muskogee\'s early skyscrapers. The Phoenix Clothing Company had the first two floors and the construction company, founded in Muskogee in 1890, kept its head office upstairs for some 70 years. Wikipedia says Charles H. Sudhaelter and Co. designed it in the manner of Louis Sullivan, with a reinforced concrete frame clad in grey brick; a penthouse was added in 1957. Citizens National Bank later had its home here.',
  'An eight-storey Chicago-school front on West Broadway: the two lower floors as a base with tall columns at the entrance, banded windows above and a cornice at the top. A 2008 news story said the building was mostly empty and proposed for senior apartments; what it is used for now was not confirmed. Interior not checked.',
  'Muskogee built five skyscrapers in three years; the builders of this one went on to build across the Southwest.',
  'Private building at 325 W. Broadway in downtown Muskogee (the news story gives 323); look from the sidewalk. Street parking downtown. Whether the public may go in was not checked.',
  [W('Manhattan Building (Muskogee, Oklahoma)'),L('National Register record 83002095','https://npgallery.nps.gov/AssetDetail/NRIS/83002095'),
   L('National Register: Pre-Depression Muskogee Skyscrapers thematic nomination (64000677)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/64000677_text'),
   L('Muskogee Phoenix via Security Info Watch: Developers plan to turn high-rise into apartments (July 2008)','https://www.securityinfowatch.com/home/news/10554100/developers-plan-to-turn-high-rise-into-apartments')],
  conf='mixed',brick='no',arch='Charles H. Sudhaelter and Co.',builder='Manhattan Construction Company',
  archw='Wikipedia: designed by Charles H. Sudhaelter and Co.; the thematic Register nomination: constructed in 1911 by the Manhattan Construction Company'),

N('blair-flats-angus-hotel-saint-paul','Blair Flats (Albion Hotel, Angus Hotel)','Saint Paul','mn','hotel','standing',44.94627,-93.11623,'exact','view','walk','','1887',
  'A five-storey block of flats over a row of shops, built in 1887 for $300,000 for Frank P. Blair and designed by Hermann Kretz and William H. Thomas, at the corner of Selby and Western avenues. It became a residential hotel, the Albion, in 1893; in 1911 Thomas Lowry, head of the street railway company whose Selby Avenue cars passed the door, bought it and renamed it the Angus Hotel. After he sold it in 1918 it went slowly downhill and closed in 1971. New owners restored it, gave it back the Blair name and reopened it as apartments.',
  'A long Victorian front of sandstone and brick on two streets: shopfronts along the ground floor broken by round-arched stone entrances, and pressed-metal three-sided bay windows running from above the shops to the top floor. Ramsey County History calls it a massive stone landmark of Cathedral Hill. Interior not checked.',
  'The grand hotel of a streetcar king, boarded up for years and brought back.',
  'Private apartments (the Placeography page lists apartments and condominiums) at 165 Western Avenue North, on the corner of Selby Avenue; look from the street. Street parking in the neighbourhood. The shops on the ground floor were not checked.',
  [L('Ramsey County History, Fall 1995: What\'s Historic about this Site: the Blair Flats','https://rchs.com/wp-content/uploads/2015/11/RCHS_Fall1995_Whats_Historic_about_this_Site.pdf'),
   L('Placeography (Minnesota Historical Society): Blair Flats, 165 Western Avenue','https://placeography.net/Blair_Flats,_165_Western_Avenue,_Saint_Paul,_Minnesota'),
   L('National Register record 75001006 (Blair Flats)','https://npgallery.nps.gov/AssetDetail/NRIS/75001006')],
  brick='yes',bcol='red',arch='Hermann Kretz; William H. Thomas',
  archw='National Register record 75001006 and Placeography: designed by Hermann Kretz and William H. Thomas'),

N('bassetts-lock-old-champlain-lock-12','Bassett\'s Lock (Old Champlain Canal Lock 12)','Greenwich','wash','canal','ruins',43.14864,-73.57783,'site','view','drive','canal','1822–1917',
  'Lock 12 of the first Champlain Canal, called Bassett\'s, lifted boats about 9.6 feet on their way north beside what is now Route 4 between Schuylerville and Fort Miller. The canal here was given up when the present canal opened in 1917. About 450 m north the old canal crossed a stream on Fort Miller Aqueduct No. 2, a single span of 17 feet, also beside Route 4; what is left of the aqueduct is not said.',
  'The Nature Conservancy says that about 0.7 mile north of its Denton Sanctuary entrance, on the right going north, you can see from the road the granite blocks that lined one of the old locks; the American Canal Society\'s index puts Bassett\'s Lock there, next to Route 4. Not checked on the ground.',
  'Granite lock blocks you can see from a car window on Route 4.',
  'Look from the side of US Route 4, a fast highway: who owns the strip between the road and the lock was not found, so stay on the road shoulder. The nearest place to pull off is the Denton Sanctuary entrance on Route 4, 0.7 mile south (a few spaces on the shoulder; the preserve is open dawn to dusk).',
  [L('The Nature Conservancy: Denton Sanctuary','https://www.nature.org/en-us/get-involved/how-to-help/places-we-protect/denton-sanctuary/'),
   L('American Canal Society: Champlain Canal index sheet (locks, condition, coordinates)','https://americancanalsociety.org/wp-content/uploads/2019/08/Champlain-Canal2.pdf')],
  conf='mixed',brick='no',th=[43.13675,-73.58445],thn='Denton Sanctuary entrance, Route 4 shoulder'),

N('first-congregational-church-lewis-ny','First Congregational Church and Cemetery, Lewis','Lewis','adk','worship','standing',44.27569,-73.56582,'area','view','drive','','1823–1834',
  'A Congregational church was gathered at Elizabethtown on June 12, 1812, the church historian Mrs. Milford Lee records. Its meeting house at Lewis was built between 1823 and 1834 and changed a little late in the nineteenth century; the church joined the United Church of Christ in 1961. Beside it is the 7.6-acre village cemetery, begun in the 1820s and still used, where the suffragist Inez Milholland is buried.',
  'A plain rectangular clapboarded meeting house with a gable roof and a big central bell tower with a Federal belfry under a bell-shaped roof, and the cemetery next to it. Interior not checked.',
  'An 1820s Adirondack meeting house, and the grave of a suffragist.',
  'On US Route 9 at the Elizabethtown-Lewis Road in Lewis. Look at the church from the road; whether services are held or it opens was not checked. The cemetery is the village burying ground, still in use: its visiting rules were not checked.',
  [W('First Congregational Church and Cemetery'),L('National Register record 04001457','https://npgallery.nps.gov/AssetDetail/NRIS/04001457')],
  brick='no'),

N('bonnie-blink-maryland-masonic-homes','Bonnie Blink (Maryland Masonic Homes)','Cockeysville','md','inst','standing',39.5003,-76.6603,'area','view','drive','','1934–1935',
  'In 1858 a Baltimore tobacco merchant, John Jacob Wight, bought a 600-acre tract over the Hunt Valley and named his summer place Bonnie Blink, after a part of Scotland his family came from. The Masonic Grand Lodge of Maryland bought the land in 1927 for a home for its members, pulled down the Wight mansion in 1935 and put up the stone building that stands there now, the Maryland Center for History and Culture says; the Masons date the home\'s opening as an infirmary and dormitory to 1934. It is still a working retirement community, and the Grand Lodge built its own new headquarters beside it in the 1990s.',
  'The Masons describe historic stone buildings on 250 acres of landscaped grounds on a hillside above Hunt Valley. Interior not checked.',
  'A Masonic home on a Scottish-named hill.',
  'A private, working retirement community (Maryland Masonic Homes), which calls its campus secure: not open to sightseers. The nearest public road is International Circle; the drives inside the campus are private. The pin marks the main buildings of the campus; which of them is the 1935 stone building, and how much of it shows from the public road, was not checked.',
  [L('Maryland Center for History and Culture: Bonnie Blink (collection note)','https://mdhistory.libraryhost.com/repositories/2/archival_objects/255954'),
   L('Grand Lodge of Maryland: Maryland Masonic Homes','https://mdmasons.org/?p=1513'),
   L('George Washington Masonic Memorial: the Grand Lodge of Maryland','https://gwmemorial.org/blogs/gl-of-the-month/the-grand-lodge-of-maryland')],
  conf='mixed',brick='no'),
]

PIN_NOTES={
 'manhattan-building-muskogee':'Address lookup of 325 W. Broadway, Muskogee.',
 'blair-flats-angus-hotel-saint-paul':'Address lookup of 165 Western Avenue North, Saint Paul.',
 'bassetts-lock-old-champlain-lock-12':'The American Canal Society index sheet\'s coordinate for Lock 12. The bare-ground LiDAR shows the old canal bed running beside Route 4 and a short walled cut at the pin; the leaf-off aerial shows only brush.',
 'first-congregational-church-lewis-ny':'Wikipedia\'s coordinate falls in woods about 250 m north-west of the hamlet; the pin was moved to the west side of Route 9 near the Elizabethtown-Lewis Road in the hamlet of Lewis. The church itself was not picked out, so the pin marks the area.',
 'bonnie-blink-maryland-masonic-homes':'Address lookup of 300 International Circle, the Masonic campus; the old stone building was not picked out.',
}
