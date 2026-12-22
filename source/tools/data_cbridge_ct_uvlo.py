from data_b import N
from data_ma import W
BATCH={'key':'cbridge_ct_uvlo','label':'Covered bridges, Connecticut','added':'2026-12-22 18:35'}
def R(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
NOLOT=' No parking lot was found: pull well off the road and do not block the bridge.'
PLACES=[
N('bulls-covered-bridge-kent',"Bull's Bridge",'Kent','ct','bridge','standing',41.675728,-73.509231,'exact','public','drive','','1842–',
 'Jacob and Isaac Bull bridged this gorge in 1760, at the narrowest point of the river, to haul pig iron from their works. Several bridges came and went before the present one. It is usually dated 1842, but another account says 1858, for $3,000, and the National Register papers thought it could be as late as the 1870s. A local account says that people in trouble under the Blue Laws of Connecticut used it to slip over toward New York, where the state would not chase them.',
 look='A one-lane bridge 109 feet long, high above rapids and falls, with Town lattice trusses inside and queen posts added later. Upright boards, their seams covered with battens, hide the steel girders that have carried the traffic since 1969.',
 hook='Half a mile from the state line, and once an escape route.',
 accn='On Bulls Bridge Road, just off Route 7 and about half a mile from New York State. Open to cars, one lane, and people walking share it with them, so take care. Parking is mapped on the west side, about 95 yards from the bridge; from the air it looks like a wide shoulder. Whose it is was not checked, so read any signs. The river below is swift.',
 links=[W("Bull's Bridge"),R('72001314')],conf='mixed',th=[41.67557,-73.51023],thn='Roadside parking, west of the bridge',brick='?'),
N('west-cornwall-covered-bridge-cornwall','West Cornwall Covered Bridge','Cornwall','ct','bridge','standing',41.871575,-73.36378,'exact','public','drive','','about 1864',
 'For years this was called an 1841 bridge, put up under the eye of Ithiel Town himself. Research for the Cornwall Historical Society moved it to about 1864, standing on a pier left from the older one. It has had narrow escapes: the floods of 1938 and 1955, an ice jam in 1961 that was broken up with dynamite, and a 20-ton oil truck that went through the floor in 1945. When the state wanted to replace it in 1968, a local committee talked it into repairs, and the hidden steel deck of 1973 won a federal prize for preservation.',
 look='A red bridge 172 feet long in two unequal spans, about 64 and 81 feet, that meet on a pier in the river. The lattice is red spruce fixed with wooden pegs, with a second set of queen post trusses laid over it. It was not red until 1957.',
 hook='An oil truck fell through it, and it is still in use.',
 accn='Carries Route 128 over the Housatonic River at West Cornwall. One lane, open to cars, kept by the state.'+NOLOT,
 links=[W('West Cornwall Covered Bridge'),R('75001923')],conf='mixed',brick='?'),
]
PIN_NOTES={
'bulls-covered-bridge-kent':'Midpoint of the mapped bridge; the state aerial shows its roof under the pin, across the gorge. The parking point is mapped parking that looks like a widened shoulder.',
'west-cornwall-covered-bridge-cornwall':'Midpoint of the mapped bridge; the state aerial shows its roof under the pin, across the river.',
}
