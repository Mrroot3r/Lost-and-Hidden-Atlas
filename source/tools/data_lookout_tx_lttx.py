from data_b import N
from data_ma import W
BATCH={'key':'lookout_tx_lttx','label':'Fire lookouts, Texas','added':'2026-12-23 00:20'}
FL=['Forest Fire Lookout Association: Texas towers (PDF)','https://firelookout.org/wp-content/uploads/2025/07/TX-expanded.pdf']
TE=['Texas Escapes: fire towers of East Texas','https://texasescapes.com/BobBowman/Fire-lookout-towers.htm']
PLACES=[
N('siecke-state-forest-fire-tower-kirbyville','Siecke State Forest Fire Tower','Kirbyville','tx','landmark','standing',30.63296,-93.82885,'exact','public','drive','',
 'site 1926–; tower dated 1926 and 1937',
 'A lookout in Texas used to be a cab nailed up in a tall tree, at $200 apiece. Here, in 1926, the state put up its first permanent one, 80 feet of steel for $1,200, and paid a man $50 a month to sit in it if he brought his own horse. The Texas forest service says that first tower is still standing. The lookout association\'s list says otherwise: the tower of 1926 came down in 1948 and a taller one of 1937 was moved here from Sheffield\'s Ferry.',
 'A tall steel tower behind the forest office.',
 'Where Texas put up its first fire tower.',
 'E. O. Siecke State Forest, southeast of Kirbyville, open in daylight all year. The tower is not open for climbing.',
 [['Texas A&M Forest Service: E. O. Siecke State Forest','https://tfsweb.tamu.edu/about/state-forests-and-arboretums/eo-siecke-state-forest'],['Texas A&M Forest Service: the first lookout tower','https://tfsweb.tamu.edu/history/Single-Article.aspx?id=19538'],FL],
 conf='mixed',brick='no'),
N('texas-forestry-museum-fire-tower-lufkin','Texas Forestry Museum Fire Tower','Lufkin','tx','landmark','standing',31.35069,-94.70506,'exact','open','walk','',
 'dated 1936 and 1938; at the museum since the 1970s',
 'It has moved at least once, and the accounts do not agree on how. Texas writers say the Civilian Conservation Corps built it near Conroe in 1936 and that it came here in 1976. The lookout association traces it to Humble in 1938, then East River in 1949, then the museum in 1974. The lower part was altered so that nobody can climb it.',
 'A 100-foot steel tower rising out of the trees behind the museum. The cab of another tower is indoors, where you can look inside.',
 '',
 'Texas Forestry Museum, 1905 Atkinson Drive, Lufkin. The tower stands in the grounds and cannot be climbed. The museum\'s hours were not checked.',
 [['Texas Highways: a forestry museum grows','https://texashighways.com/culture/history/a-forestry-museum-grows-in-east-texas/'],TE,FL],
 conf='mixed',hours='?',brick='no'),
N('loves-lookout-fire-tower-jacksonville','Love\'s Lookout Fire Tower','Jacksonville','tx','landmark','standing',32.03015,-95.28060,'exact','public','drive','',
 '1936–',
 'Six hundred acres of peach trees once covered this ridge. They were J. Wesley Love\'s, and after he died in 1925 his family gave 22 acres of the hilltop to the state for a park. The fire tower came in 1936, on a ridge 713 feet high from which the eye reaches 30 miles or more.',
 'A 100-foot Aermotor steel tower inside a small fence at the park\'s edge, above the highway.',
 'A fire tower in a peach grower\'s park.',
 'Love\'s Lookout park, on Highway 69 about four miles north of Jacksonville. The land came from the Love family\'s gift to the state and a purchase by the city; who runs the park today was not checked. The tower is fenced: look from the lawn.',
 [['Texas Historical Commission: Love\'s Lookout marker','https://atlas.thc.texas.gov/Details/5073006965'],FL,TE],
 brick='no',builder='Aermotor Company (steel)',archw='Forest Fire Lookout Association list of Texas towers'),
N('kirby-state-forest-fire-tower-warren','Kirby State Forest Fire Tower','Warren','tx','landmark','standing',30.57435,-94.40708,'exact','ask','drive','',
 '1934–',
 'John Henry Kirby, the lumber king they called the Prince of the Pines, gave 600 acres for this forest in 1929. The Civilian Conservation Corps built the 100-foot tower on it in the 1930s, 1934 by the lookout association\'s list.',
 'A steel tower with small buildings beside it, in a strip of pines beside open, cleared ground.',
 '',
 'John Henry Kirby Memorial State Forest, south of Warren. The forest service lets people in on foot in business hours, and asks them to call the district office first. The tower is not open to the public.',
 [['Texas A&M Forest Service: John Henry Kirby Memorial State Forest','https://tfsweb.tamu.edu/about/state-forests-and-arboretums/john-henry-kirby-memorial-state-forest/'],FL],
 brick='no',builder='Civilian Conservation Corps',archw='Texas A&M Forest Service page on the forest'),
]
PIN_NOTES={
 'siecke-state-forest-fire-tower-kirbyville':'Position from the open map; the tower\'s long shadow starts at the pin, behind the forest office.',
 'texas-forestry-museum-fire-tower-lufkin':'Position from the open map; steelwork and its shadow show at the pin among the trees behind the museum.',
 'loves-lookout-fire-tower-jacksonville':'Position from the open map; the tower\'s legs show inside a small fence at the pin.',
 'kirby-state-forest-fire-tower-warren':'Position from the open map; pale steelwork shows beside the pin, by a small building.',
}
