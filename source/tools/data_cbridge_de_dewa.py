from data_b import N
from data_ma import W
BATCH={'key':'cbridge_de_dewa','label':'Covered bridges, Delaware','added':'2026-12-22 22:07'}
M=['Covered bridge society map','https://www.arcgis.com/home/item.html?id=053330c6a0ec40f89cb03f0094423d98']
def F(n): return ['National Bridge Inventory row (US Department of Transportation)','https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_National_Bridge_Inventory/FeatureServer/0/query?where=STRUCTURE_NUMBER_008%3D%27'+n+'%27+AND+STATE_CODE_001%3D%2710%27&outFields=*&returnGeometry=false&f=html']
PLACES=[
N('smiths-covered-bridge-granogue',"Smith's Covered Bridge",'Granogue','de','bridge','standing',39.83775,-75.579089,'exact','public','drive','','1839; burned 1961; rebuilt 2002',
 'Halloween 1961 was the end of the first one: somebody set it on fire. It had stood since 1839, and only a few years earlier a state engineer had talked Delaware out of tearing it down. For four decades the road crossed on a bare deck, until neighbors campaigned for a cover and got one in 2002. The timber they chose is Bongossi, an African hardwood that resists fire.',
 look='A 143-foot bridge in one lane over the Brandywine, almost on the Pennsylvania line. The Burr arches are for show now, because steel beams do the work; the two stone piers in the river were put in for the old bridge in the 1950s.',
 hook='The new one is made of wood that is hard to burn.',
 accn='On Smith Bridge Road at Granogue. State owned and open to cars at its inspection of February 2023, with about 12 feet 9 inches of headroom. It is busy, more than 3,000 vehicles a day by the federal count, so do not stop on it. No lot was found at the bridge; the nearest is the Beaver Valley one on Brandywine Creek Road, about a third of a mile to the southeast, along a busy road.',
 links=[["SAH Archipedia, Smith's Bridge",'https://sah-archipedia.org/buildings/DE-01-BR37'],['CoveredBridges.net, page on the bridge','https://coveredbridges.net/state/delaware/smiths'],F('1009+221'),M],brick='no'),
N('wooddale-covered-bridge-wooddale','Wooddale Covered Bridge','Wooddale','de','bridge','standing',39.765924,-75.636815,'exact','public','drive','','about 1850; destroyed 2003; rebuilt 2008',
 'Thirteen bridges crossed Red Clay Creek on a map of 1868, and by 2003 two were left, this one and its near twin at Ashland. That September the flood of Tropical Storm Henri carried this one off. The state built it again five feet higher, with wider openings for the water, and opened it on December 15, 2008.',
 look='A short bridge of about 60 feet with a Town lattice, walls of crossed planks like a garden trellis, in a deep wooded bend of the creek. The new one is of Bongossi, a very hard African wood. North of it are remains of the Delaware Iron Works, which rolled sheet iron until about 1890.',
 hook='Rebuilt five feet higher, just in case.',
 accn='On Foxhill Lane, off Lancaster Pike (Route 48). State owned and open to cars at its inspection of April 2023, with 13 feet of headroom. No parking lot was found close by, and the lane is narrow: do not block it. What is left of the iron works was not checked for access.',
 links=[W('Wooddale Bridge'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/73000552'],['SAH Archipedia, Wooddale','https://sah-archipedia.org/buildings/DE-01-CH32'],F('1137+263A'),M],brick='?'),
]
PIN_NOTES={
'smiths-covered-bridge-granogue':'The covered bridge as mapped on Smithbridge Road; the aerial shows the roof under the pin.',
'wooddale-covered-bridge-wooddale':'The covered bridge as mapped on Foxhill Lane; the aerial shows the roof under the pin.',
}
