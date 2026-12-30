# December 30, 2026: two places finished from the leads queue (Monticello, Arkansas; Marrowbone, West Virginia). Sources: the
# university's own pages, the West Virginia survey form WA-0363 (a scan, read as pictures of its two pages) and a line history.
# Pins looked at on the aerial. Nothing was visited.
from data_b import N
from data_ma import W          # W('Article title') makes a Wikipedia link; give it the title as it is written
def L(t,u): return [t,u]       # L('Whose page: what it is','https://...') makes any other link
BATCH={'key':'drew_ar_bxqz','label':'Finished leads: a college hall and a railroad tunnel','added':'2026-12-30 18:04'}      # added is UTC, from the clock. Before publishing:  python3 tools/new_batch.py --now data_drew_ar_bxqz
PLACES=[
N('uam-science-building-monticello','UAM Science Building (Memorial Classroom Building)','Monticello','ar','school','standing',33.59153,-91.81385,'exact','view','walk','','1940',
  'The college at Monticello, then Arkansas A&M, completed its Science Building in 1940. The building is on the National Register of Historic Places and is now called the Memorial Classroom Building.',
  'A long three-story building of tan-brown brick with rows of windows in groups, a wide central doorway under a pale stone panel, and the words Memorial Classroom Building on the front. Interior not checked.',
  'One of the Depression years buildings of the old campus.',
  'On the University of Arkansas at Monticello campus, at 562 University Drive. The grounds can be walked; go into the building only when it is open to the public, and use visitor parking.',
  [L('University of Arkansas at Monticello: history of the university','https://www.uamont.edu/about/history.html'),L('University of Arkansas at Monticello: award for preserving its historic buildings','https://uamont.edu/news/uam-receives-diamond-award-for-preservation-efforts.html'),L('National Register listing 100006534: address','https://historypointer.com/nris/resource/100006534')],
  stars=2,brick='no',bcol='buff'),
N('norfolk-western-tunnel-3-marrowbone','Norfolk & Western Tunnel 3 at Marrowbone','Marrowbone','wv','rail','standing',37.85688,-82.41363,'exact','view','drive','','about 1900',
  'A single-track tunnel of the old Norfolk & Western main line, built to carry coal out of the Tug Fork country toward the coal docks at Hampton Roads. A state survey of 2017 calls it Tunnel 3 and dates it about 1900. The line along the river between Naugatuck and Ceredo opened in December 1904. Norfolk Southern still runs trains through it.',
  'A dark arched mouth in a concrete portal cut into a wooded hillside, with the track running into it, right beside US 52.',
  'A working railroad tunnel mouth you can see from the road.',
  'Norfolk Southern owns it and trains use it. Look only from the public road by the crossing of Marrowbone Creek Road, south of the mouth. Stay off the tracks and out of the tunnel.',
  [L('West Virginia historic property survey form WA-0363: Tunnel 3','https://mapwv.gov/shpo/docs/PDFs/ArchitecturalSites/WA-0363.pdf'),L('Bridges and Tunnels: the Norfolk & Western tunnels in Wayne County','https://bridgestunnels.com/2023/12/03/the-lost-tunnels-of-the-norfolk-western-railway-in-wayne-county-west-virginia/')],
  stars=2,brick='no',bcol='none',th=[37.85664,-82.41391],thn='The gravel pull-off beside US 52 at Marrowbone Creek Road'),
]
PIN_NOTES={
'uam-science-building-monticello':'On the building at the listed position on the campus, on the aerial.',
'norfolk-western-tunnel-3-marrowbone':'Where the track enters the trees just north of the road crossing on the aerial, which agrees with the state survey position. The mouth itself is hidden by leaves.',
}
