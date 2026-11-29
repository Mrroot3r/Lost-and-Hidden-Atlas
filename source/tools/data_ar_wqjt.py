# November 29, 2026: Logan County, Arkansas (Paris, Ratcliff, New Blaine, Magazine, Booneville and the national forest
# south of them). Region ar, drawn by tools/choose.py --thinnest (Arkansas had 81 places); county drawn from the
# National Register gaps list. Sources opened in this session: the Park Service records and nomination forms
# (tools/form.py), Wikipedia articles (tools/wiki_raw.py) and web search results for the museum's hours and the
# sanatorium's present use. No interior was seen by any source unless an entry says so.
from data_b import N
BATCH={'key':'ar_wqjt','label':'Arkansas: Logan County (Paris, Ratcliff, New Blaine, Magazine, Booneville)','added':'2026-11-29 13:34'}

def NR(ref,label):
    return [label+' (National Register nomination)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/%s_text'%ref]
NP='Parking was not checked on the ground.'

PLACES=[
N('logan-county-courthouse-eastern-district-paris','Logan County Courthouse, Eastern District','Paris','ar','civic','standing',35.29244,-93.73030,'site','view','drive','','1908',
  'One of the county\'s two courthouses (Logan County has two seats, Paris and Booneville), built in 1908 on the square in Paris, which became the county seat in 1874. The 1976 nomination calls it the most architecturally important building in town.',
  'A two-storey red brick building on a basement of gray cut stone, with brick quoins at the corners, classical porticos on three sides, paired windows under round arches with keystones, and a low hipped roof carrying an octagonal clock cupola. Interior not checked.',
  '',
  'Logan County runs it as a courthouse; it is on Courthouse Square in the middle of Paris. Public hours were not checked. Street parking round the square; '+NP,
  [NR('76000429','Logan County Courthouse, Eastern District'),['Wikipedia: Logan County Courthouse, Eastern District','https://en.wikipedia.org/wiki/Logan_County_Courthouse%2C_Eastern_District']],brick='yes',bcol='red',arch='A. Klingensmith',archw='National Register record'),
N('old-logan-county-jail-paris','Old Logan County Jail (Logan County Museum)','Paris','ar','civic','standing',35.29360,-93.73199,'area','open','drive','','1903',
  'A two-storey brick jail of 1903 on North Vine Street, the best example in Logan County and the Arkansas River valley of a jail built as a jail, with the jailer\'s quarters in front (1993 nomination). Wikipedia says the last legal hanging in Arkansas was carried out here on July 15, 1914. It is now the Logan County Museum.',
  'A restrained Italianate block with a hipped roof, a one-storey porch on turned posts, segmental-arched windows with strap-metal security bars, and a stone foundation that leaves the back almost three storeys high. The rear bathroom wing is later. Most of the original door and window trim of the jailer\'s quarters remains.',
  '',
  'Run as the Logan County Museum, at 202 North Vine Street, free to enter according to a web search result. Hours: Wednesday to Saturday, 12 to 5, from the museum\'s own site and the Paris chamber of commerce listing as quoted by a web search; the listings disagree in places, so call ahead. '+NP,
  [NR('93001254','Logan County Jail, Old'),['Wikipedia: Old Logan County Jail','https://en.wikipedia.org/wiki/Old_Logan_County_Jail'],['Logan County Museum','https://sites.google.com/logancountyarmuseum.org/logancountyarmuseum-org']],brick='?',hours='Wed–Sat 12–5',arch='Anthony Hall',archw='National Register record'),
N('smith-hospital-paris','Smith Hospital','Paris','ar','inst','standing',35.29802,-93.73071,'site','view','drive','','1913',
  'The first hospital in Logan County, founded by the brothers Dr. John James Smith and Dr. Arthur MacDaniel Smith and finished in 1913. Their Peoples Hospital Association, a pre-paid hospital insurance plan widened in 1926, is claimed in the nomination as the first of its kind in the United States. A web search result says the hospital closed in 1971.',
  'A brick hospital of 1913 with a later brick addition, both with flat roofs hidden behind brick parapets, six-over-six windows, and a four-storey brick elevator shaft under a gable with Craftsman brackets. The 1994 nomination calls it virtually unaltered. A Wikimedia Commons photograph shows red brick walls. Its present use and interior were not checked.',
  '',
  'At the north end of Express Street in Paris. Present owner, use and any opening were not checked: look from the street. '+NP,
  [NR('94000369','Smith Hospital')],brick='yes',bcol='red'),
N('st-anthonys-catholic-church-ratcliff','Saint Anthony\'s Catholic Church','Ratcliff','ar','worship','standing',35.31334,-93.88210,'area','view','drive','','1903',
  'A frame mission church of 1903 on a hill above the railroad town of Ratcliff, set up by Subiaco Abbey to serve the German Catholic settlers of the upper Arkansas valley.',
  'A weatherboard church on a native stone foundation, with a square front bell tower under a pyramid tin roof and cross, small gablets on each side, classical cornice trim, five four-over-four windows down each side and a hipped apse. The 1986 nomination says the interior was lined with fibreboard and the pews, altar and side altars replaced. It is at 470 North Wilson Avenue.',
  '',
  'Whether the church holds services or opens was not checked (no parish page was read), so it is marked look-from-the-road. '+NP,
  [NR('86001885','Saint Anthony\'s Catholic Church'),['Wikipedia: Saint Anthony\'s Catholic Church (Ratcliff)','https://en.wikipedia.org/wiki/Saint_Anthony%27s_Catholic_Church_%28Ratcliff%2C_Arkansas%29']],brick='no'),
N('anhalt-barn-new-blaine','Anhalt Barn','New Blaine','ar','landmark','standing',35.29892,-93.47972,'area','ask','drive','','1878',
  'A hay barn built in 1878 by the German immigrant George Henry Anhalt Sr. on the farm he settled near New Blaine, then called Shoal Creek. Wikipedia calls it the county\'s only known barn built on German barn-building principles; the farmhouse that faced it is gone.',
  'A one-and-a-half-storey double-crib barn: two almost square pens on either side of a central drive, under a metal roof, with plank walls on a tall fieldstone foundation and stone half-walls to the east pen. Interior not checked.',
  '',
  'Ownership was not checked and the nomination gives only County Road 68 (Wikipedia: near Old Military and Artesian Well Roads); treat it as private and look from the road, asking first before going onto the land. '+NP,
  [NR('93000087','Anhalt Barn'),['Wikipedia: Anhalt Barn','https://en.wikipedia.org/wiki/Anhalt_Barn']],brick='no',builder='George Henry Anhalt Sr.',archw='National Register record'),
N('cove-lake-bathhouse-corley','Cove Lake Bathhouse','Corley','ar','landmark','standing',35.22898,-93.62943,'area','public','drive','','1937',
  'A stone bathhouse of 1937 at the west end of Cove Lake, built by the Works Progress Administration for the small recreation area in the Ozark–St. Francis National Forest, nine miles south of Paris.',
  'A T-shaped native-stone building with a full-length porch on eight square stone columns, a gabled shingle roof, three vent dormers at the front and frame gable ends in weatherboard. The nomination (1994) calls it an unusual take on the Rustic style.',
  '',
  'In the Cove Lake Recreation Area off Arkansas Highway 309, in the national forest, so public land; opening dates and fees for the area were not checked. '+NP,
  [NR('94001617','Cove Lake Bathhouse'),['Wikipedia: Cove Lake Bathhouse','https://en.wikipedia.org/wiki/Cove_Lake_Bathhouse']],brick='no',bcol='none',builder='Works Progress Administration',archw='National Register record'),
N('jack-creek-bathhouse-sugar-grove','Jack Creek Bathhouse','Sugar Grove','ar','landmark','standing',35.03444,-93.84556,'area','public','drive','','1936',
  'A bathhouse of 1936 built by a Civilian Conservation Corps crew at the Jack Creek Recreation Area on Sugar Creek, in the Ouachita National Forest.',
  'A one-storey Rustic fieldstone building in three equal parts: two dressing rooms divided by an open breezeway, under a gable roof held on big log beams, with no chimney.',
  '',
  'In the Jack Creek Recreation Area on Forest Service Road 141, in the Ouachita National Forest (public land); whether the area is open and any fee were not checked. '+NP,
  [NR('93001093','Jack Creek Bathhouse'),['Wikipedia: Jack Creek Bathhouse','https://en.wikipedia.org/wiki/Jack_Creek_Bathhouse']],brick='no',bcol='none',builder='Civilian Conservation Corps',archw='National Register record'),
N('union-church-and-school-paris','Union Church and School','Paris','ar','worship','standing',35.32534,-93.66500,'area','view','drive','','c. 1895',
  'A two-room frame building put up about 1895 and added to about 1922, used as the Union School until 1948 and as the Union Cumberland Presbyterian Church until 1958, in a rural community north-east of Paris.',
  'An L-shaped wood-frame building with weatherboard walls, a sheet-metal gable roof and a fieldstone foundation; a bell tower came down in the early 1940s. The 2005 nomination says the setting is still rural. Interior not checked.',
  '',
  'At 2158 Union Road. Present ownership and use were not checked: look from the road. '+NP,
  [NR('05000497','Union Church and School')],brick='no'),
N('magazine-city-hall-and-jail','Magazine City Hall and Jail','Magazine','ar','civic','standing',35.15046,-93.80909,'area','view','walk','','1934–1935',
  'A tiny combined city hall and jail built in 1934–35 in the middle of Magazine, at the corner of State Highways 10 and 109. The nomination (1993) calls it the best surviving local example of formed concrete block construction.',
  'A one-storey Plain Traditional building: a front office of formed concrete block under a gable roof, and behind it a lower one-room jail of fieldstone with a flat concrete roof. The traces of a brick flue show in the back wall of the front section. Interior not checked.',
  '',
  'In the middle of town, seen from the street. Whether it is still used or opened was not checked. '+NP,
  [NR('93000483','Magazine City Hall--Jail')],brick='?'),
N('arkansas-tuberculosis-sanatorium-booneville','Arkansas Tuberculosis Sanatorium','Booneville','ar','inst','standing',35.09960,-93.91139,'area','view','drive','','1909–1973',
  'The state\'s tuberculosis sanatorium for white patients, founded in 1909 on a ridge south of Booneville and closed in 1973; Wikipedia says it treated over 70,000 patients and at one time held more people than the town below. The big Nyberg Building was finished in 1941. The campus later became the Booneville Human Development Center.',
  'A campus of brick and stone hospital buildings in Colonial Revival, Craftsman and Art Deco styles, with frame staff houses; the main Nyberg Building is 528 feet long (2006 nomination). Wikipedia calls it one of the largest and best-preserved complexes of its kind in the country.',
  '',
  'Much of the campus is used by a state agency (a web search result names the Arkansas Department of Human Services); a sanatorium museum on the grounds and walking tours by a local preservation society were mentioned in results, but no current hours were found. Look from the public roads and ask the museum before going onto the grounds. '+NP,
  [NR('06000414','Arkansas Tuberculosis Sanatorium Historic District'),['Wikipedia: Arkansas Tuberculosis Sanatorium Historic District','https://en.wikipedia.org/wiki/Arkansas_Tuberculosis_Sanatorium_Historic_District']],brick='?'),
]

PIN_NOTES={
 'logan-county-courthouse-eastern-district-paris':'National Register list point; the aerial shows the courthouse with its cross-shaped roof at the pin.',
 'old-logan-county-jail-paris':'National Register list point. The aerial shows a small building among trees and houses at the pin on North Vine Street; the jail could not be told apart from its neighbours, so the pin marks the area.',
 'smith-hospital-paris':'National Register list point; the aerial shows a large white-roofed building in a clearing at the pin.',
 'st-anthonys-catholic-church-ratcliff':'National Register list point. The aerial shows the pin on the edge of woods; a white-roofed building stands a few tens of metres north on the same lane, which may be the church, so the pin marks the area.',
 'anhalt-barn-new-blaine':'National Register list point. The aerial shows only trees at the pin, so the pin marks the area, not the barn.',
 'cove-lake-bathhouse-corley':'National Register list point (Wikipedia gives the same). The aerial shows only forest canopy at the pin, so the pin marks the area, not the building.',
 'jack-creek-bathhouse-sugar-grove':'National Register list point (Wikipedia gives the same), beside Sugar Creek with a recreation-area track and clearing nearby; the bathhouse itself could not be picked out, so the pin marks the area.',
 'union-church-and-school-paris':'National Register list point. The aerial shows an open field at the pin and no building, so the pin marks the area.',
 'magazine-city-hall-and-jail':'National Register list point. The aerial shows a lawn with a tree at the pin among small town lots; the building could not be picked out, so the pin marks the area.',
 'arkansas-tuberculosis-sanatorium-booneville':'National Register list point for the district; the aerial shows hospital buildings among trees at the pin. The pin marks the campus, not one building.',
}
