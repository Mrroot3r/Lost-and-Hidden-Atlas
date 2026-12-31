# December 31, 2026: Lincoln County, Mississippi. One place from the leads queue (the Paxton House, left by the county
# batch). Read: the state inventory record and its April 2013 photographs, the National Register form of 1996, and USDA
# aerial pictures of 2012 to 2025 for what still has a roof. Pin set on the July 2025 picture. Not checked: anything on
# the ground, and whether the house shows from the road.
from data_b import N
from data_ma import W          # W('Article title') makes a Wikipedia link; give it the title as it is written
def L(t,u): return [t,u]       # L('Whose page: what it is','https://...') makes any other link
BATCH={'key':'lincoln_ms_zhen','label':'Mississippi: Lincoln County','added':'2026-12-31 01:58'}      # added is UTC, from the clock. Before publishing:  python3 tools/new_batch.py --now data_lincoln_ms_zhen
PLACES=[
N('paxton-house-brookhaven',
  'Paxton House','Brookhaven','ms',
  'house','ruins',
  31.62052,-90.57402,'site',
  'ask','drive',
  '','c. 1831; enlarged about 1858',
  'Benjamin Paxton is believed to have built this as a log dogtrot, two log rooms with an open passage between them, about 1831. About 1858 the logs were covered with weatherboard and a rear wing was added. The National Register form of 1996 called it an intact dogtrot, one of very few known in the county. In April 2013 the state found it collapsing: the front dogtrot almost entirely down and the rear wing standing but badly worn.',
  'USDA aerial pictures show part of the house still under a roof in July 2025. It is most likely the rear wing, but that has not been confirmed. State photographs of April 2013 show that wing with weatherboard walls, a long porch with a railing, a metal roof and a brick chimney. Its present condition and inside are not checked.',
  'What is left of an 1830s dogtrot farmhouse.',
  'Private property off Bouie Mill Road NW, west of Brookhaven (the Register address is number 2661). There is no public access and no parking: ask the owner before going onto the land, and do not go into or under the damaged house. It stands about 90 m south of the road; whether it shows from there is not checked.',
  [L('Mississippi Department of Archives and History: the inventory record, with photographs','https://www.apps.mdah.ms.gov/Public/prop.aspx?id=32789&view=facts&y=1'),L('National Register nomination, 1996','https://www.apps.mdah.ms.gov/nom/prop/32789.pdf')],
  stars=2,
  brick='some',bcol='red',
  conf='mixed'),
]
PIN_NOTES={
 'paxton-house-brookhaven':'Set on the roof seen on the USDA aerial picture of July 6, 2025, a few metres east of the state inventory point.',
}
