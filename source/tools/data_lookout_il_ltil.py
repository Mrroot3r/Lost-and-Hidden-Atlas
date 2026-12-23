from data_b import N
from data_ma import W
BATCH={'key':'lookout_il_ltil','label':'Fire lookouts, Illinois','added':'2026-12-23 00:20'}
def R(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
OI=['Outdoor Illinois: fire towers (1994)','https://www.lib.niu.edu/1994/ip941148.html']
IC=['Illinois Country Living: a towering piece of history','https://icl.coop/a-towering-piece-of-history/']
FR=['Forest Fire Lookout Association: Indiana and Illinois report, 2025 (PDF)','https://firelookout.org/wp-content/uploads/2026/01/cr-in-2025.pdf']
PLACES=[
N('union-lookout-trail-of-tears-state-forest','Union Lookout','Jonesboro','il','landmark','standing',37.47872,-89.35788,'site','view','hike','',
 'dated 1934 and 1936–1938; used through the 1960s',
 'The first flights of stairs are gone, so this tower keeps everybody out by itself. It was built by the Civilian Conservation Corps, in 1934 by the National Register\'s record and a few years later by other accounts, and lost its job in the 1960s when aircraft took over. The man who runs the forest hopes to steady it before it gets worse.',
 'A steel tower of 80 feet with a cab seven feet square, by a forest road among big trees.',
 'On the National Register, and missing its bottom stairs.',
 'Trail of Tears State Forest, northwest of Jonesboro. A steep walk of about seven minutes from the lot at the CCC trail, says the lookout association\'s 2025 report; the road from the south is gated. Closed to climbing and in poor repair: keep back from it.',
 [R('02001759'),FR,OI,IC,W('Union Lookout')],
 conf='mixed',brick='no',arch='Conrad Fischer',builder='Civilian Conservation Corps',archw='National Register record names Conrad Fischer as architect; the CCC as builders in Wikipedia and Outdoor Illinois'),
N('big-river-fire-tower-keithsburg','Big River State Forest Fire Tower','Keithsburg','il','landmark','standing',41.04672,-90.93093,'exact','ask','drive','',
 '1941–',
 'Check in at the forest office and you may go up. It is one of the few fire towers left in Illinois. The state put it up in 1941, scouts have been taught from it, and the superintendent has talked of hanging it with holiday lights.',
 'A steel tower of 60 feet on a mown lawn among planted trees.',
 'Ask at the office and climb it.',
 'Big River State Forest, south of Keithsburg. Visitors must check in at the forestry office before climbing.',
 [IC,OI,W('Big River State Forest')],
 brick='no'),
N('trigg-tower-simpson-shawnee','Trigg Tower','Simpson','il','landmark','standing',37.48775,-88.73606,'exact','public','drive','',
 'wooden 1934; steel 1938–1939; cut down 1973',
 'It is half the tower it was. A 60-foot wooden lookout of 1934 gave way in 1938 and 1939 to a steel one of 100 feet; in 1973 the Forest Service took off the upper 50 feet and put an open platform on what was left. Sixteen towers once watched the Shawnee National Forest. This is the only one still there.',
 'A short, wide-legged steel tower with an open deck, in a mown clearing.',
 'A fire tower cut in half.',
 'Shawnee National Forest, two miles north of Simpson on Trigg Tower Road, with a small lot at the foot. In 2026 the Forest Service closed it for repairs that were due to take up to 90 days from May 11, and its page still showed the closure in November. Check first.',
 [['US Forest Service: Trigg Observation Tower','https://www.fs.usda.gov/r09/shawnee/recreation/trigg-observation-tower'],OI,FR],
 brick='no'),
]
PIN_NOTES={
 'union-lookout-trail-of-tears-state-forest':'Position from the open map, beside the forest road; a clearing shows there, and the tower itself cannot be told for certain among the trees.',
 'big-river-fire-tower-keithsburg':'Position from the open map; the tower and its shadow show at the pin.',
 'trigg-tower-simpson-shawnee':'Position from the open map; the tower shows at the pin in its clearing.',
}
