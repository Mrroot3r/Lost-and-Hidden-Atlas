# Washington County, New York: places the Atlas did not yet have round Cambridge, Fort Edward, Whitehall, Granville and
# the Champlain Canal: the four Barge Canal locks of the county's land cut (C7 and C8 at Fort Edward, C11 at Comstock,
# C12 at Whitehall, the canal's end), the Fort Edward D&H depot and St. James church, Jane McCrea's grave in Union
# Cemetery, the Cambridge Hotel (pie a la mode), the Coila Presbyterian church, the Town-Hollister Farm at North
# Granville, a Great Northern Turnpike milepost in Hebron and the Simonds log cabin near Clemons.
# Read from Wikipedia, the National Register records and the New York State Barge Canal nomination (Park Service copy),
# the Historical Marker Database, the Glens Falls Business Journal, WGNA and the Canal Corporation's notices.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
BARGE = ['National Register form: New York State Barge Canal historic district', 'https://npgallery.nps.gov/GetAsset/1afeca8b-d95c-4f94-b281-2c4c4a8d3139']
SEASON = ['New York State Canals: 2026 navigation season notice', 'https://www.canals.ny.gov/Boating-Information/Canal-Alerts/Message?id=9183311']
LOCKACC = ' Locks are run by the New York State Canal Corporation; its notice of April 29, 2026 gave the boating season as May 15 to mid-October. When the public may walk the lock grounds was not checked, so look from the public road.'

BATCH={'key':'wash_ulfp','label':'Washington County, New York','added':'2026-12-17 18:42'}

PLACES=[
N('champlain-lock-c12-whitehall','Champlain Canal Lock C12, Whitehall','Whitehall','wash','canal','standing',43.55719,-73.40096,'exact','view','walk','canal','1907–1912',
  'The last lock of the Barge Canal\'s Champlain branch, where boats step down about 15 feet into Lake Champlain (the Register form gives a 15.3-foot lift, Wikipedia 15.5). It was built under Contract 15, which the form says the Atlantic, Gulf and Pacific Company held for the 6.8 miles from Lock C11 to the lake; boats began using the half-finished lock in May 1910, working its gates and valves by hand, and it ran on its own hydroelectric power by 1912. To spare blasting in hard rock on the west side, it was given culverts and valves on the east side only, unlike every other lock on the system.',
  'The concrete chamber (relined, with recessed mooring rails), the upstream approach wall, a dam with one of the largest Taintor gates on the system and a siphon spillway, the low powerhouse tucked under the Clinton Street crossing (its machinery removed) and a 1961 block lockhouse. The steel truss bridge over the dam, whose span had been closed in as the "Bridge Theatre", was taken down in 2014. Skene Manor stands on the hill above, and the old canal walls and the Skenesborough Museum are a short walk south (other entries).',
  hook='The end of the Champlain Canal, where a cinema once stood on the bridge over the dam.',
  accn='On the west bank at 21 Main Street in the village of Whitehall, beside the Main Street business blocks.'+LOCKACC,
  links=[W('Champlain Canal'), BARGE, SEASON],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  builder='Atlantic, Gulf and Pacific Company', archw='National Register form, New York State Barge Canal district: Contract 15, held by the Atlantic, Gulf and Pacific Company, covered locks C11 and C12'),

N('champlain-lock-c11-comstock','Champlain Canal Lock C11, Comstock','Comstock','wash','canal','standing',43.46822,-73.43495,'site','view','drive','canal','1909–1912',
  'A Barge Canal lock with a 12-foot lift on the land cut between Fort Edward and Whitehall, built with Lock C12 by the Atlantic, Gulf and Pacific Company under Contract 15; much of its concrete was in place by 1909, the approach walls by 1910, and D\'Olier Engineering Company of Philadelphia fitted its hydroelectric plant in 1911. The cut for the lock made an artificial island, and a concrete overflow dam closes the old Wood Creek channel on its east side. The chamber was rebuilt in 1968 with new gates and machinery.',
  'The lock chamber with its approach walls, the dam, a powerhouse at the west end of the dam that still holds its bridge crane (the generators and controls are gone), and a frame lockhouse built into the bank that shows one storey to the lock and a full walk-out basement at its far end.',
  accn='At 1678 North Old Route 4 in the Town of Fort Ann, near the hamlet of Comstock.'+LOCKACC,
  links=[W('Champlain Canal'), BARGE, SEASON],
  conf=None, th=None, thn=None, brick='?', hours='',
  builder='Atlantic, Gulf and Pacific Company', archw='National Register form, New York State Barge Canal district (Lock C11 history: built by the Atlantic, Gulf and Pacific Company under Contract 15)'),

N('champlain-lock-c8-fort-edward','Champlain Canal Lock C8, Fort Edward','Fort Edward','wash','canal','standing',43.28200,-73.55913,'site','view','drive','canal','1906–1912',
  'The lock that lifts boats 11 feet to the canal\'s summit level, the divide between the Hudson and the Lake Champlain and St. Lawrence waters. Work on Locks C7 and C8 began under a contract awarded in 1906; after a landslide at C7 in December 1908 the contract was let again, to Holler & Shepherd, and C8 went faster than its neighbour: gates and valves were in by May 1910, most of the concrete by 1911 and the electric equipment by the end of 1912. The Register form says it may have been the only lock with its power plant at the upstream end, perhaps because of the bad ground found here and at C7.',
  'The chamber, patched but never refaced, still worked by its original DC electro-mechanical gate operators and chain valve hoists; a 1961 concrete-block lockhouse, a frame storehouse in shiplap siding, and a piece of the old powerhouse floor slab at ground level at the upstream end, west side.',
  accn='At 1 East Road, Town of Fort Edward, east of the village.'+LOCKACC,
  links=[W('Champlain Canal'), BARGE, SEASON],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  builder='Holler & Shepherd', archw='National Register form, New York State Barge Canal district: Contract 27, re-let as 27A, awarded to Holler & Shepherd after the 1908 landslide'),

N('champlain-lock-c7-fort-edward','Champlain Canal Lock C7, Fort Edward','Fort Edward','wash','canal','standing',43.25650,-73.58445,'site','view','drive','canal','1909–1912',
  'The first lock of the Champlain land cut, where the Barge Canal leaves the Hudson with a 10-foot lift. It was meant to stand 1,000 feet farther north, but a landslide in December 1908 and an "unsatisfactory foundation" there forced a new design; Scott Brothers of Rome restarted it here under a contract of December 1909, the ground kept moving, and the Hunkin-Conkey Construction Company of Cleveland, which took over in 1911, had the upper approach wall done by October that year before the cofferdam round the lock collapsed. The walls were repaired in 1924 and refaced in 1964.',
  'The chamber and approach walls with its original DC electro-mechanical gate and valve machinery, a footbridge across the lower end below the downstream gates, and a one-storey clapboard lockhouse with an overhead door to its shop.',
  accn='Off US 4 where the canal leaves the Hudson, in the Town of Fort Edward south of the village.'+LOCKACC,
  links=[W('Champlain Canal'), BARGE, SEASON],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  builder='Hunkin-Conkey Construction Company', archw='National Register form, New York State Barge Canal district: Scott Brothers of Rome began Contract 54 at this site; Hunkin-Conkey Construction Company of Cleveland took it over in 1911'),

N('jane-mccrea-grave-fort-edward','Graves of Jane McCrea and Duncan Campbell, Union Cemetery','Fort Edward','wash','burial','standing',43.28747,-73.58601,'site','public','walk','cemeteries','1852',
  'Jane McCrea was killed on July 27, 1777, during Burgoyne\'s campaign, by Indians allied with the British, while on her way to her fiancé, a loyalist serving with Burgoyne\'s army; her story was retold for a century in songs, prints and souvenirs. She was first buried on the east bank of the Hudson, moved in 1822 when the Champlain Canal was dug to the McNeil lot in the State Street burying ground, and about 1852 to this cemetery. Opened again in 2003 and 2005, the grave held two women, her and Sara McNeil (who died in 1799), with her skull missing; the two were reburied apart. Major Duncan Campbell of the old Highland Regiment, who died of wounds from the attack on Fort Carillon (Ticonderoga) on July 8, 1758, lies beside her.',
  'The two graves are just inside the Broadway gateway, to the left, as the 1932 state marker at the gate says; a newer marker by the Rogers Island Visitors Center, the Old Fort House Museum and the Fort Edward Historical Association stands near them and tells the story of her remains. The wording of the gravestones was not checked.',
  hook='The most retold death of the Saratoga campaign, and a grave that held the wrong woman too.',
  accn='Union Cemetery is on Broadway (US 4) between Fort Edward and Hudson Falls; go in by the gateway with the state marker. It is cared for by Sandy Hill & Fort Edward Union, a not-for-profit of Hudson Falls whose stated mission is to perform burials and care for the cemetery grounds (GuideStar). Hours were not checked: visit in daylight and keep to the paths.',
  links=[W('Jane McCrea'), ['Historical Marker Database: The Grave of Duncan Campbell & Jane McCrea','https://www.hmdb.org/m.asp?m=9343'], ['Historical Marker Database: Jane McCrea (Union Cemetery)','https://www.hmdb.org/m.asp?m=136212'], ['GuideStar: Sandy Hill & Fort Edward Union','https://www.guidestar.org/profile/141032900']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('fort-edward-dh-station','Fort Edward D&H station (Fort Edward–Glens Falls)','Fort Edward','wash','rail','standing',43.26973,-73.58044,'exact','view','walk','stations','1900',
  'The Delaware and Hudson built this depot in 1900, the third on the line here: the first, of 1840, became a store in 1880, when a second depot went up on this site. It was listed on the National Register in 2000. Amtrak\'s Adirondack and Ethan Allen Express still stop at the platform beside it; both were cut back in March 2020, the Ethan Allen came back in July 2021 and the Adirondack in April 2023.',
  'A late Victorian depot (the Register record\'s style) on the west side of the single track, with one low platform. Wikipedia says Evergreen Bicycle Works occupied the building in June 2020; its use today and the inside were not checked.',
  accn='71 East Street at Wing Street. The platform serves train passengers; the building itself was not checked for opening times.',
  links=[W('Fort Edward station'), NR('00001527','Fort Edward D&H Train Station')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Delaware and Hudson Railroad', archw='National Register record (architect field: Delaware & Hudson Railroad)'),

N('st-james-bible-fellowship-fort-edward','St. James Church (St. James Bible Fellowship)','Fort Edward','wash','worship','standing',43.26777,-73.58473,'exact','view','walk','','1849',
  'Built in 1849 as St. James Episcopal Church, a Gothic Revival church, and altered in three stages, in 1880, 1896 and 1914–15 (Wikipedia; the Register record gives 1846, 1880 and 1896 as its significant years). It was listed on the National Register in 1998 and is now St. James Bible Fellowship.',
  'A Gothic Revival church with a bell tower set at the north-west corner. The inside and service times were not checked.',
  accn='112 Broadway in the village; an active church, so look from the sidewalk.',
  links=[W('St. James Bible Fellowship'), NR('97001617','St. James Episcopal Church')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('cambridge-hotel-cambridge','The Cambridge Hotel (pie à la mode)','Cambridge','wash','hotel','standing',43.02826,-73.38143,'exact','view','walk','hotels','1855',
  'A village hotel built in 1855 (Glens Falls Business Journal) that claims the invention of pie à la mode: the story, as Wikipedia gives it, is that Charles Watson Townsend ordered apple pie with ice cream here in the 1890s (later accounts say 1896) and named it, and the New York Times repeated it in his obituary in 1936; a hotel in Duluth served "pie à la mode" in 1885, more than ten years earlier. The hotel struggled, was on television\'s "Hotel Hell", and went to a bank at a foreclosure auction in 2012. ICC Management and Consulting bought it (in 2013 by WGNA\'s account, 2014 by the Business Journal\'s) and in 2016 it was open as an assisted-living residence, The Cambridge.',
  'A three-storey building on West Main Street; the 2016 article says the owners renovated it to honour the period and character of the building, adding an elevator. It is a residence: not open to look round.',
  hook='Where pie met ice cream, maybe.',
  accn='4 West Main Street, in the middle of the village; private residence, so look from the street. Hubbard Hall and the Rice Seed buildings are a short walk (other entries).',
  links=[W('Pie à la Mode'), ['Glens Falls Business Journal: former Cambridge Hotel now an assisted living facility (2016)','https://www.glensfalls.com/glensfallsbusinessjournal/2016/04/former-cambridge-hotel-fully-renovated-is-now-operating-as-an-assisted-living-facility/'], ['WGNA: Repurposing another local building (2015)','https://wgna.com/repurposing-another-local-building']],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('coila-presbyterian-church-cambridge','Coila United Presbyterian Church','Coila','wash','worship','standing',43.03472,-73.40056,'exact','view','drive','','1833',
  'The Associate Presbyterian Congregation of Cambridge was organized on August 13, 1785, and put up its first meeting house here in 1786 on land Jonathan French deeded to its trustees; the present church was built in 1833. Its first pastor was Thomas Beveridge, and in its first 150 years it had only six pastors (state marker, 1938).',
  'The 1833 church and the 1938 state marker beside NY 372. The inside and whether services are still held were not checked.',
  accn='On NY 372 just south of Content Farm Road in the hamlet of Coila, west of Cambridge village; look from the road.',
  links=[['Historical Marker Database: The Coila United Presbyterian Church','https://www.hmdb.org/m.asp?m=156240']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('town-hollister-farm-north-granville','Town–Hollister Farm','North Granville','wash','landmark','standing',43.45013,-73.34933,'site','view','drive','','about 1810',
  'Salem Town, a schoolteacher who founded the Fairvale Academy, a teachers\' training school for girls in North Granville, bought the land in the first decade of the 1800s and is believed to have built the house about 1810; here he wrote his "System of Speculative Masonry", which sought to mend the split between the "Ancient" and "Modern" Freemasons and is still in print. He sold it in 1833 to Captain Isaac Hollister, a joiner from Glastonbury, Connecticut, and Hollister\'s descendants have farmed it since. It was listed on the National Register in 2008.',
  'A two-storey, centre-entrance Federal farmhouse of plank construction, with a Palladian window over the door, a frontispiece and a reeded mantel thought to be Hollister\'s work, and a full front porch of the 1890s; mid-1800s timber-framed barns with pegged hand-hewn timbers and roofs of local slate, one an English barn with its door in the side. The farm is 275 acres.',
  accn='A private working farm on the west side of North Granville (the Register record gives NY 22); look from the road.',
  links=[W('Town–Hollister Farm'), NR('08000516','Town–Hollister Farm')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('simonds-adirondack-cabin-clemons','L. C. Simonds Adirondack Cabin (Breezy Bluff Cottage)','Clemons','wash','landmark','standing',43.61556,-73.42417,'area','view','drive','','1910',
  'A rustic log cottage built in 1910 for Leon C. Simonds, named Breezy Bluff Cottage, in the Adirondack Park above Lake Champlain\'s South Bay; the Register record names P. H. Barber as architect. It was listed on the National Register in 2010.',
  'A one-and-a-half-storey cabin of spruce logs with a kitchen addition, a gable roof with pent-roofed dormers, a verandah that once ran all round, and a pink granite fireplace (Wikipedia). Whether it shows from the road was not checked.',
  accn='A private house at 130 Cat Den Road near Clemons. Do not go onto the property.',
  links=[W('L. C. Simonds Adirondack Cabin'), NR('10000941','Simonds, L.C., Adirondack Cabin')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  arch='P. H. Barber', archw='National Register record (architect field: Barber, P.H.)'),

N('northern-turnpike-milepost-hebron','Great Northern Turnpike milepost, Hebron','Hebron','wash','curio','standing',43.29426,-73.27677,'area','view','drive','','',
  'Route 22 through Hebron was once the Great Northern Turnpike. Wikipedia says two of its mileposts are left in the town, one at 7047 State Route 22 and another just north of Chamberlin Mills Road, with a third just south of the town line in Salem.',
  'A roadside milepost. Its wording, material and exact spot were not checked: the pin is the house number it stands by.',
  accn='Beside NY 22, a fast road, in front of a private property; look from the shoulder.',
  links=[W('Hebron, New York')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),
]

PIN_NOTES={
 'champlain-lock-c12-whitehall':'Converted from the UTM point in the Barge Canal nomination (E629152 N4823935); OpenStreetMap maps the lock gate 40 m south. The leaf-off aerial shows the pin on the lock chamber, with the dam and its spillway to the east.',
 'champlain-lock-c11-comstock':'Converted from the UTM point in the Barge Canal nomination (E626593 N4814002); the aerial shows it on the lock chamber beside the island, with the overflow dam to the south-east.',
 'champlain-lock-c8-fort-edward':'Converted from the UTM point in the Barge Canal nomination (E616905 N4793139); the aerial shows it on the lock chamber in the land cut, lockhouse to the north-west.',
 'champlain-lock-c7-fort-edward':'Converted from the UTM point in the Barge Canal nomination (E614899 N4790272); the aerial shows it on the lock chamber where the cut leaves the river.',
 'jane-mccrea-grave-fort-edward':'Historical Marker Database position of the Jane McCrea marker inside Union Cemetery, near the graves; the aerial shows it among the graves near the Broadway side of the cemetery.',
 'fort-edward-dh-station':'ArcGIS PointAddress for 71 East Street, 2 m from the Wikipedia point; the aerial shows it on the long depot roof beside the track and platform.',
 'st-james-bible-fellowship-fort-edward':'ArcGIS PointAddress for 112 Broadway, 9 m from the OpenStreetMap point for Saint James Episcopal Church; on the aerial it falls on a long dark gabled building behind the street, between a large white-roofed commercial building and the street; the tower was not picked out.',
 'cambridge-hotel-cambridge':'ArcGIS PointAddress for 4 West Main Street; on the aerial it is on a large flat-roofed building on the north side of Main Street.',
 'coila-presbyterian-church-cambridge':'OpenStreetMap place of worship "Coila Church", 29 m from the state marker; the aerial shows a gabled building there beside NY 372 with a paved lot to its west.',
 'town-hollister-farm-north-granville':'Wikipedia coordinate for the farm; the aerial shows it on a house south of the road with barns behind; which building is the 1810 house was not confirmed, hence site.',
 'simonds-adirondack-cabin-clemons':'Wikipedia coordinate; the geocoder could not place 130 Cat Den Road. The aerial shows wooded bluff above the water with no building plain under the ring, so it is an area pin.',
 'northern-turnpike-milepost-hebron':'ArcGIS PointAddress for 7047 State Route 22 fell on the house; moved 37 m east to the shoulder of NY 22 in front of it. The post itself was not located on the aerial.',
}
