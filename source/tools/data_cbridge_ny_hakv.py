from data_b import N
from data_ma import W
BATCH={'key':'cbridge_ny_hakv','label':'Covered bridges, New York','added':'2026-12-22 17:40'}
def R(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
NOLOT=' No parking lot was found: pull well off the road and do not block the bridge.'
LNY=['Wikipedia, List of covered bridges in New York','https://en.wikipedia.org/wiki/List_of_covered_bridges_in_New_York']
PLACES=[
N('bendo-covered-bridge-rockland','Bendo Covered Bridge','Town of Rockland','cat','bridge','standing',41.906709,-74.699442,'exact','public','drive','','1860; moved 1913',
 'This bridge had a first life downstream. John Davidson built it in 1860 at Livingston Manor, and in 1913 it was taken up and set over the Willowemoc Creek here, in the hills to the east. It is also called the Willowemoc Covered Bridge.',
 look='A single 48-foot span with Town lattice trusses: planks crossed at a slant and pinned into one long wooden web.',
 hook='A bridge that changed villages in 1913.',
 accn='On Conklin Hill Road, which maps show as an unpaved track running on up the hill past the bridge. No source read gives a weight or height limit or says how the road is kept in winter, so look before you drive on.'+NOLOT,
 links=[W('Bendo Bridge'),LNY],builder='John Davidson',archw="Wikipedia's article, citing the New York State Covered Bridge Society: built by John Davidson in 1860",brick='?'),
N('ashokan-turnwood-covered-bridge-olivebridge','Ashokan-Turnwood Covered Bridge','Olivebridge','cat','bridge','standing',41.926593,-74.198922,'exact','ask','walk','','1885; moved 1939',
 'Built for the hamlet of Turnwood in 1885 and moved in 1939 to the Esopus Creek, where it stands on what is now the campus of the Ashokan Center. In between, the land was a field campus of the state college at New Paltz, so the bridge also goes by the name New Paltz Campus Bridge. One list of covered bridges gives 1889 as the date.',
 look='A single span under a gable roof. The National Register nomination makes it 72 feet 6 inches long and 16 feet 4 inches wide; the list of New York covered bridges says 62 feet.',
 accn='On the private grounds of the Ashokan Center, an outdoor education and retreat center at 477 Beaverkill Road. Maps mark the path over the bridge as private. Ask the center before you go; no visiting hours were found.',
 links=[W('Ashokan Bridge'),R('00000822'),W('Ashokan Center')],conf='mixed',builder='Nelson Tompkins',archw='National Register record, which lists Nelson Tompkins as architect; Wikipedia, from the nomination, lists Tompkins as the builder',brick='?'),
N('grants-mills-covered-bridge-hardenburgh','Grants Mills Covered Bridge (Millbrook Bridge)','Hardenburgh','cat','bridge','standing',42.080477,-74.636569,'exact','public','drive','','1902–',
 'A local carpenter, Edgar Marks, and his son Orrin cut the planks and hauled the stone for this bridge in 1902, for the few farmers and millers in the upper valley of the Mill Brook. When the road was shifted a little to the south in 1964 the bridge was left standing beside it. In the early 1990s the descendants of Edgar Marks restored it. The town gave it the official name Millbrook Bridge in 2002, because the mill it was popularly named for stood two miles away.',
 look='A 69-and-a-half-foot span on dry-laid fieldstone, with Town lattice trusses, upright boards and a wood shingle roof. Four shingled buttresses stick out from the sides, on timbers that run out from under the floor. Signs at the portal read "Millbrook 1902" and "Pedestrians only", and an old one warns "Safe load 6 tons".',
 hook='Built by a father and son, restored by their descendants.',
 accn='Open to walkers only, right beside Mill Brook Road at the corner of Davis Road. The town of Hardenburgh owns it, and its marker stands at the corner.'+NOLOT,
 links=[W('Grants Mills Bridge'),R('98001538'),['Historical marker (HMdb)','https://www.hmdb.org/m.asp?m=167259']],builder='Edgar Marks; Orrin B. Marks',archw='National Register record; the marker at the bridge says "Erected in 1902 by E.A. Marks and W. Alton"',brick='no'),
N('forge-covered-bridge-hardenburgh','Forge Covered Bridge','Hardenburgh','cat','bridge','standing',42.079313,-74.552684,'site','view','drive','','1906–',
 'At 27 feet, one of the shortest covered bridges in the state. It was built in 1906 to get across the Dry Brook, and the longer Tappan bridge went up the same year three quarters of a mile upstream.',
 look='A single short span under evergreens, a few yards from the road. No source read describes its trusses, and who built it is not known here.',
 accn='Look from Dry Brook Road (County Route 49), which passes about 10 yards from it. The bridge carries a side lane over the brook to land beyond. Whether that lane is public was not settled, so stay on the main road.'+NOLOT,
 links=[W('Forge Bridge'),LNY],conf='mixed',brick='?'),
N('tappan-covered-bridge-hardenburgh','Tappan Covered Bridge (Kittle Bridge)','Hardenburgh','cat','bridge','standing',42.068547,-74.547968,'exact','view','drive','','1906–',
 'The upper of two little covered bridges built over the Dry Brook in 1906. It has a second name, the Kittle Bridge. The Forge bridge is three quarters of a mile down the valley.',
 look='A single span given as 43 feet. It stands half hidden by trees on the edge of the brook. No source read names the builder or the kind of truss.',
 accn='Look from Dry Brook Road (County Route 49), which passes about 12 yards from it. The bridge carries Erickson Road over the brook. Whether that road is public past the bridge was not settled, so stay on the main road.'+NOLOT,
 links=[W('Tappan Bridge'),LNY],conf='mixed',brick='?'),
]
PIN_NOTES={
'bendo-covered-bridge-rockland':'Midpoint of the mapped bridge; the state aerial shows its reddish roof under the pin, across the creek.',
'ashokan-turnwood-covered-bridge-olivebridge':'Midpoint of the mapped bridge; the state aerial shows its red roof under the pin, across the creek.',
'grants-mills-covered-bridge-hardenburgh':'Midpoint of the mapped bridge; the state aerial shows its roof under the pin, just north of the road that now goes round it.',
'forge-covered-bridge-hardenburgh':'Midpoint of the mapped bridge; it is hidden under evergreens on the state aerial, so the roof itself was not seen and the spot is good to a few yards.',
'tappan-covered-bridge-hardenburgh':'Midpoint of the mapped bridge; the map names it Covered Bridge. Trees hide the roof on the state aerial; the pin is on the brook beside Dry Brook Road.',
}
