from data_b import N
from data_ma import W
BATCH={'key':'cbridge_wa_wagr','label':'Covered bridges, Washington','added':'2026-12-22 22:07'}
def R(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def F(n): return ['National Bridge Inventory row (US Department of Transportation)','https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_National_Bridge_Inventory/FeatureServer/0/query?where=STRUCTURE_NUMBER_008%3D%27'+n+'%27+AND+STATE_CODE_001%3D%2753%27&outFields=*&returnGeometry=false&f=html']
S=['Covered bridge society map','https://www.arcgis.com/home/item.html?id=053330c6a0ec40f89cb03f0094423d98']
PLACES=[
N('grays-river-covered-bridge','Grays River Covered Bridge','Grays River','wa','bridge','standing',46.354926,-123.581164,'exact','public','drive','','1905; covered 1908; rebuilt 1989',
 "Hans Ahlberg's dairy farm lay on both sides of the river, and he talked the county into a bridge to get across it. A firm from Astoria, Ferguson & Huston, built it in 1905 as an open wooden bridge, and it was roofed in 1908 to keep the rain off its costly timbers. It is the only covered bridge in Washington that still carries a public road. By the 1980s it was close to being torn down, so neighbors raised money and it was rebuilt and opened again on September 30, 1989.",
 look='A tall, one-lane bridge about 156 feet long and 14 wide, covered in cedar shingles. Steel beams were added in the rebuilding, some hidden under wood.',
 hook='The last covered bridge on a public road in Washington.',
 accn='On Covered Bridge Road, off Highway 4 about 1.5 miles east of Grays River. County owned and open to cars when inspected in 2024, with a weight limit posted and about 11 and a half feet of headroom. Read the sign before driving on. The ground around it is Ahlberg Park, looked after by the local Grange. The aerial picture shows a gravel clearing by the south end, but whether it is for visitors was not confirmed. Do not block the bridge.',
 links=[W('Grays River Covered Bridge'),R('71000880'),['Grays River Covered Bridge, Gribblenation (2024)','https://www.gribblenation.org/2024/01/grays-river-covered-bridge-wahkiakum.html?m=1'],F('085724000000000'),S],brick='?',builder='Ferguson & Huston',archw='Named in the Wikipedia article and on the 1905 plans'),
]
PIN_NOTES={
'grays-river-covered-bridge':'Pin is the mapped line of the covered bridge on Covered Bridge Road; the aerial pictures show its roof there.',
}
