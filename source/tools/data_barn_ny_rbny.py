from data_b import N
from data_ma import W
BATCH={'key':'barn_ny_rbny','label':'Round barns, New York','added':'2026-12-23 03:47'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
TR=['Dale Travis: round barns of New York','https://www.dalejtravis.com/rblist/rbny.htm']
GF=['National Register: central plan dairy barns of New York (group record)','https://npgallery.nps.gov/AssetDetail/NRIS/64000542']
PLACES=[
N('lattin-crandall-octagon-barn-catharine','Lattin-Crandall Octagon Barn','Catharine','wny','landmark','standing',42.31197,-76.76787,'exact','ask','drive','',
 '1893–',
 "Nothing holds up the middle of this roof. Elliot Stewart worked out in the 1870s how eight sides could carry a wide roof by themselves, and this barn of 1893 follows his pattern. The cows stood in straight rows on the stone-walled ground floor, as in an ordinary barn.",
 'A wooden eight-sided barn with a brown roof, a cupola and a long pale-roofed wing on the east side, by a pond.',
 'A wide roof with no posts.',
 'About 80 yards south of County Route 14, in the town of Catharine. Private farm. Whether it shows from the public road was not checked.',
 [W('Lattin-Crandall Octagon Barn'),NR('84002970'),GF],
 brick='?'),
N('nine-sided-barn-belvidere-angelica','Nine-Sided Brick Barn, Belvidere','Angelica (near Belmont)','wny','landmark','standing',42.26589,-78.04819,'exact','ask','drive','',
 'c1815–',
 "A six-sided tea house of 1806 and this nine-sided brick barn share the grounds of Belvidere. The estate belonged to John Barker Church, once a member of the English Parliament and brother-in-law of Alexander Hamilton. The barn is dated about 1815.",
 'A small nine-sided brick barn about 40 feet across, a short walk northeast of the big house.',
 'Nine sides, and brick.',
 'On the Belvidere estate, near Camp Road and Gibson Hill Road. Private home and grounds. Whether the barn shows from the public road was not checked.',
 [TR,W('Belvidere (Belmont, New York)')],
 brick='?',apart='belvidere-church-mansion-belmont: that entry is the mansion; this is the nine-sided barn about 100 yards northeast of it'),
N('schultz-fifteen-sided-barn-cochecton','Fifteen-Sided Barn (Schultz Barn)','Cochecton','cat','landmark','ruins',41.69760,-75.05347,'exact','ask','drive','',
 'c1918; fallen in',
 "In 1984 a survey of New York's round dairy barns picked this one out for its cone of a roof on fifteen walls and dated it 1918; another list says 1929. The roof has since come down and the walls with it.",
 'A round heap of grey timbers in brush, seen from above.',
 'Fallen in.',
 'West of NY 97, about a mile south of NY 371, on private farm land. It is a collapsed wooden building: keep out. Whether anything shows from the highway was not checked.',
 [GF,TR],
 conf='mixed',brick='?'),
]
PIN_NOTES={
 'lattin-crandall-octagon-barn-catharine':"Published coordinate, moved about 10 m west to the middle of the eight-sided roof on the state's leaf-off aerial.",
 'nine-sided-barn-belvidere-angelica':"Published coordinate; the many-sided roof shows at the pin beside the estate drive on the state's leaf-off aerial.",
 'schultz-fifteen-sided-barn-cochecton':"Published coordinate; on the state's leaf-off aerial the pin is on a round heap of fallen timbers, with no roof left.",
}
