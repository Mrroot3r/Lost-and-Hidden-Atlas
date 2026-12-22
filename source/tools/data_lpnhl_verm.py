# National Historic Landmarks, Vermont: rows of Wikipedia's state list of Landmarks that the Atlas lacked.
# Read from Wikipedia, the Landmark and National Register forms, and the pages of whoever runs each place.
from data_b import N
from data_ma import W

def NF(n, t): return ['National Register form: ' + t, 'https://npgallery.nps.gov/NRHP/GetAsset/NRHP/' + n + '_text']
def NL(n, t): return ['National Historic Landmark form: ' + t, 'https://npgallery.nps.gov/NRHP/GetAsset/NHLS/' + n + '_text']

BATCH={'key':'lpnhl_verm','label':'National Historic Landmarks, Vermont','added':'2026-12-22 17:42'}

PLACES=[
N('coolidge-homestead-plymouth','Coolidge Homestead and Plymouth Notch','Plymouth','vt','town','standing',43.53583,-72.72222,'site','open','drive','','c1830–1927',
  'Calvin Coolidge was born in a house attached to the village store and moved across the street at four, in 1876, when his father bought the plain farmhouse now called the Homestead. He was on a visit there when President Harding died, and on the morning of August 3, 1923 his father swore him in as President in the parlor. The house was never modernized. The state was given it in 1957 and now keeps most of the hamlet round it.',
  look='A white farm hamlet in a mountain notch: the Homestead with its two-story bay and front porch, the Union Christian Church of 1840, the general store with the office Coolidge used in the summer of 1924 above it, the Wilder House, once a tavern, the schoolhouse and the cheese factory of 1890, a big barn and a row of tourist cabins from 1927. The oath room is kept as it was and seen from behind glass.',
  hook='A President sworn in by his own father, in a farmhouse parlor.',
  accn='State historic site off Vermont Route 100A, closed in winter. $12 for adults and $4 for ages 6 to 14 in 2025, under 6 free. The hours are the 2025 season\'s, from the Coolidge Foundation; a news report gave May 22 as the opening day in 2026. Check before you go. Coolidge is buried in the village cemetery.',
  hours='Late May to mid-October, Tue–Sun 10 am–5 pm (2025 season)',
  links=[W('Coolidge Homestead'),['Vermont State Historic Sites','https://historicsites.vermont.gov/calvin-coolidge'],['Coolidge Foundation: the season','https://coolidgefoundation.org/events/president-calvin-coolidge-state-historic-site-season-begins/']],
  brick='?'),

N('marsh-billings-rockefeller-mansion-woodstock','Marsh-Billings-Rockefeller Mansion','Woodstock','vt','mansion','standing',43.63016,-72.51820,'exact','open','drive','','1805–1885',
  'Charles Marsh began this as a square brick house in 1805. His son George Perkins Marsh grew up in it and went on to write Man and Nature, the 1864 book that warned what cutting down forests does to land. Frederick Billings, who ran the Northern Pacific Railroad, bought it in 1869, planted the bare hills and enlarged the house twice. Mary and Laurance Rockefeller gave it to the nation in 1992.',
  look='A rambling brick house of three and a half stories, about 78 by 129 feet, with gables, bay windows, tall chimneys in ornamental brickwork and wide porches trimmed with lattice and spindles. The brick of the first house can still be traced on the front and sides up to the second-story windows. Inside are Tiffany-tiled fireplaces and stained glass.',
  hook='Two of the first Americans to worry about forests lived in the same house, one after the other.',
  accn='National Park Service. The grounds and the forest\'s carriage roads are open all year, sunrise to sunset. The mansion is seen only with a ranger, late May to October 31; reserve on Recreation.gov. Park in the lot shared with Billings Farm & Museum, across Elm Street (Route 12), and walk over.',
  hours='Grounds sunrise–sunset all year; mansion by ranger tour, late May–Oct 31',
  th=[43.63230,-72.51628], thn='Lot shared with Billings Farm & Museum, across Route 12',
  links=[W('George Perkins Marsh Boyhood Home'),NF('67000023','George Perkins Marsh Boyhood Home'),['National Park Service: basic information','https://www.nps.gov/mabi/planyourvisit/basicinfo.htm']],
  brick='yes',
  arch='Henry Hudson Holly', archw='National Register form: the 1885 Queen Anne remodelling was by Henry Hudson Holly; no architect is named for the house of 1805'),

N('justin-morrill-homestead-strafford','Justin Smith Morrill Homestead','Strafford','vtc','house','standing',43.86341,-72.37514,'exact','view','drive','','1848–1851',
  'Justin Morrill drew this Gothic cottage himself, oversaw the building of it, and married the year it was finished. He became a senator, and the Land-Grant Acts of 1862 and 1890 that carry his name gave the states land and money for their universities. In the Second World War the house was sold for a boarding school that never opened. The state has had it since 1969, and it was one of the first National Historic Landmarks, named in 1960.',
  look='A wooden Gothic Revival cottage painted a reddish color, with a steep slate roof, carved bargeboards, finials, and little battlements along the parapets. The barns and outbuildings behind are painted to match, and the fence has granite posts.',
  hook='The senator behind the land-grant colleges was his own architect.',
  accn='State historic site at 214 Justin Morrill Memorial Highway. The Friends\' page says the house and grounds are closed to the public for major repairs, with tours expected back in the summer of 2027. Until then look from the road. When it is open, tours were $7 and parking was free.',
  links=[W('Justin Smith Morrill Homestead'),['Friends of the Morrill Homestead: visiting','https://www.morrillhomestead.org/visiting']],
  brick='no',
  arch='Justin Smith Morrill', archw='National Register record names Justin Smith Morrill as architect; Wikipedia says he designed it himself'),

N('naulakha-dummerston','Naulakha','Dummerston','vt','house','standing',42.89824,-72.56427,'exact','open','drive','','1893',
  'Rudyard Kipling came to Vermont on his honeymoon to meet his wife\'s family, bought this hillside from her brother and built a house on it. He wrote The Jungle Book and Captains Courageous here, and Arthur Conan Doyle came to visit in 1894 and played golf with him. The Kiplings left in 1896 after a quarrel with that same brother-in-law went to court. They set out to come back in 1899, but fell ill on the crossing. The Landmark Trust USA bought it in 1992.',
  look='A long, narrow shingled house, 70 by 22 feet, set across the hillside like a ship, on a rough stone foundation under a slate roof. There are stone gateposts Kipling watched being built, a carriage house, a greenhouse and a pergola on six concrete columns.',
  hook='The Jungle Book was written on a hillside in Vermont.',
  accn='Owned by the Landmark Trust USA, 707 Kipling Road, and let to overnight guests; at other times it is not open. The trust holds one public tour weekend a year, when the rhododendrons are in flower ($25, with the main house), next on June 4 to 6, 2027. Do not go up the drive without a booking.',
  hours='Overnight rental; one public tour weekend a year, next June 4–6, 2027',
  links=[W('Naulakha (Rudyard Kipling House)'),NF('79000231','Naulakha'),['Landmark Trust USA: rhododendron tour','https://landmarktrustusa.org/rhododendron-tour']],
  brick='no',
  arch='Henry Rutgers Marshall', archw='National Register form: designed by the New York architect Henry Rutgers Marshall, who also altered it about 1915'),

N('robbins-lawrence-armory-windsor','Robbins & Lawrence Armory (American Precision Museum)','Windsor','vt','industry','standing',43.47476,-72.38949,'exact','open','drive','','1846',
  'Three partners put up this mill to fill an Army order for 10,000 rifles and finished a year and a half early. It is said to be the first American factory to make parts so exactly that they could be swapped from one gun to another, and in 1854 the British ordered its machines. It was later a cotton mill, and then belonged to a power company, which meant to pull it down in 1964. Edwin Battison, a Smithsonian curator who lived in the town, made it a museum of machine tools instead.',
  look='A long brick mill of three and a half stories, about 100 by 45 feet, on a rough stone basement beside Mill Brook. It has stone lintels, a slate roof with low eyebrow dormers and an open six-sided wooden cupola. Inside is the biggest collection of historic machine tools in the country, by Wikipedia\'s account.',
  hook='Rifles, sewing machines and typewriters all owe something to this mill.',
  accn='Museum at 196 Main Street. Last entry is 45 minutes before closing. $12, less for seniors and students. Free parking on the site, off Main Street or Maple Street.',
  hours='May 1–Oct 31 daily 10 am–5 pm; Nov 1–Apr 30 weekdays 10 am–4 pm',
  links=[W('American Precision Museum'),NF('66000796','Robbins and Lawrence Armory and Machine Shop'),['American Precision Museum: visit','https://americanprecision.org/category/visit_page/']],
  brick='yes'),

N('rockingham-meeting-house-rockingham','Rockingham Meeting House','Rockingham','vt','worship','standing',43.18776,-72.48617,'exact','open','drive','','1787–1801',
  'The town began this big plain hall in 1787 or 1788 for both its church and its town meetings, and took until about 1800 to finish it. Services stopped around 1839 and town meetings in 1869. In April 1908 a fire burned much of the village beside it. The meeting house, restored and rededicated only the summer before, was left alone on its hill.',
  look='A big, plain two-story clapboard building with a gabled stair wing at each end and a pedimented front door. Inside are the first box pews with their turned spindles, a gallery on three sides, and a high pulpit under a sounding board. The burying ground beside it has carved stones from 1776 on.',
  hook='Most of the village it was built for burned in 1908; the meeting house did not.',
  accn='Owned by the Town of Rockingham and cared for with the Rockingham Meeting House Association, on Meeting House Road. It can be rented for weddings and events. No open hours were found, so ask the town before a trip to see the inside. The outside shows from the road and the burying ground.',
  hours='?',
  links=[W('Rockingham Meeting House'),NL('79000232','Rockingham Meeting House'),['Rockingham Meeting House Association','https://www.rmha-vt.org']],
  brick='no',
  builder='General John Fuller', archw='Landmark form: the building went up under the direction of General John Fuller'),

N('old-round-church-richmond','Old Round Church','Richmond','vtn','worship','standing',44.39925,-72.99884,'exact','open','drive','','1812–1813',
  'Five Protestant congregations and the town shared this building, and the sale of pews paid for it. William Rhodes, a blacksmith, ran the job; his account book shows him and seventeen men at work for 922 days, at a cost of $2,305.42. One by one the churches closed or moved to buildings of their own, but town meetings went on here until 1973. The Richmond Historical Society restored it in 1980 and 1981.',
  look='A two-story clapboard building with sixteen sides, about 50 feet across, under a sixteen-sided roof with an eight-sided belfry in two stages. Inside are the first box pews and pulpit and a horseshoe gallery.',
  hook='Not round at all: it has sixteen sides, and five congregations shared it.',
  accn='Cared for by the Richmond Historical Society, beside a green a short way south of the Winooski River. Free; donations welcome. The hours depend on volunteers, so ring first, and other visits are by appointment. The grounds are open all year.',
  hours='Late May–October, 10 am–4 pm when guides are available; or by appointment',
  links=[W('Round Church (Richmond, Vermont)'),NL('74000355','Old Round Church'),['Richmond Historical Society: visitor information','https://wedge-fife-bnse.squarespace.com/visitor-info']],
  brick='no',
  builder='William Rhodes', archw='Landmark form: William Rhodes, a blacksmith, was head carpenter; his ledger of the work survives'),

N('st-johnsbury-athenaeum-st-johnsbury','St. Johnsbury Athenaeum','St. Johnsbury','vtn','library','standing',44.41841,-72.02148,'exact','open','drive','','1868–1873',
  'Horace Fairbanks, whose family made platform scales, gave the town this library in 1871 and then built an art gallery on the back of it. The gallery was made round one painting, Albert Bierstadt\'s Domes of the Yosemite, 10 feet by 15. The inside is little changed, with about a hundred pictures in gilt frames under the skylight.',
  look='A two-story Second Empire building with a mansard roof of slate, brick above and rough granite below. The reading rooms are finished in ash and walnut with spiral stairs, and the gallery behind is a black walnut room lit from above.',
  hook='A room built round a ten-foot painting of Yosemite, and still a working library.',
  accn='Library and gallery at 1171 Main Street. $5, or $10 for a family; free for residents and card holders. Closed December 24 and 25 and January 1. Longer Wednesdays, to 7 pm, start in January 2027.',
  hours='Mon–Fri 10 am–5 pm, Sat 10 am–3 pm; Wednesdays to 7 pm from January 2027',
  links=[W('St. Johnsbury Athenaeum'),NL('96000970','St. Johnsbury Athenaeum'),['St. Johnsbury Athenaeum','https://www.stjathenaeum.org'],['SAH Archipedia','https://sah-archipedia.org/node/20615']],
  brick='?',
  arch='John Davis Hatch III', archw='Landmark form and SAH Archipedia: John Davis Hatch III of New York; Lambert Packard worked on the interior'),

N('stellafane-observatory-springfield','Stellafane Observatory','Springfield','vt','landmark','standing',43.27802,-72.51900,'exact','ask','drive','','1923–1931',
  'In 1920 Russell Porter, once an arctic explorer, taught a class of Springfield machine-tool workers to build their own telescopes. They built this clubhouse on his hilltop and called it Stellafane, the shrine to the stars. Other amateurs were asked up in 1926, and the gathering has been held nearly every year since. Porter left in 1928 to work on the giant Palomar telescope in California.',
  look='A small pink wooden clubhouse with a verse cut into the boards of its gable, an ox yoke, the club\'s emblem, hanging over the door, and a big sundial painted on the south wall. Beside it is the turret telescope of 1930: a concrete dome with the tube bolted to the outside, so that the observer sits indoors in the warm.',
  hook='A pink clubhouse where backyard astronomy began.',
  accn='Private ground of the Springfield Telescope Makers, on Breezy Hill. The club says it is not open except at its public events, and the gates are usually locked. Most monthly meetings take visitors if you write first, and there is a yearly convention. Look for dates on its site.',
  links=[W('Stellafane'),NF('77000107','Stellafane Observatory'),['Springfield Telescope Makers: about','https://stellafane.org/about/']],
  brick='no',
  arch='Russell W. Porter', archw='National Register form: the clubhouse and the turret telescope were designed by Russell W. Porter',
  stone='THE HEAVENS DECLARE THE GLORY OF GOD', stonew='National Register form: the words are incised on the bargeboards of the clubhouse'),

N('emma-willard-house-middlebury','Emma Willard House','Middlebury','vtn','house','standing',44.00774,-73.17405,'exact','view','drive','','1809',
  'This house was built in 1809 for Dr. John Willard, who was 50, and Emma Hart, 22, who married him that year. In 1814 she opened a school for girls in it to bring in some money. She sent New York\'s legislature a plan for a model women\'s school in 1818 and was refused, but the people of Troy offered her a building. The school there still carries her name.',
  look='A brick house with a hipped roof, granite lintels and a two-story brick wing with its own front door, facing the college. In 1974 the brick was painted cream with white trim.',
  hook='A famous girls\' school began in this house.',
  accn='Middlebury College has owned it since 1959 and used it for admissions; 131 South Main Street. Look from the sidewalk. The 1974 form says visitors were let in on request, so ask the college.',
  links=[W('Emma Willard House'),NF('66000798','Emma Willard House')],
  brick='?'),
]

PIN_NOTES={
'coolidge-homestead-plymouth':'Coordinate from Wikipedia. The aerial puts it on the road in the middle of the hamlet, between the church and the farmhouses across from it; the Homestead itself is not marked separately.',
'marsh-billings-rockefeller-mansion-woodstock':"Placed on the mansion on the aerial, which agrees with the building outline named on OpenStreetMap; Wikipedia's coordinate is about 900 m off, up the mountain.",
'justin-morrill-homestead-strafford':'Coordinate from the building outline on OpenStreetMap; the aerial shows the house and its barns there.',
'naulakha-dummerston':"Moved about 40 m from Wikipedia's coordinate onto the long narrow house seen on the aerial.",
'robbins-lawrence-armory-windsor':'Coordinate from the building outline on OpenStreetMap; the aerial shows the mill beside the brook there.',
'rockingham-meeting-house-rockingham':"Moved about 60 m from Wikipedia's coordinate, which is in the burying ground, onto the meeting house seen on the aerial.",
'old-round-church-richmond':"Moved about 57 m from Wikipedia's coordinate, which is on the green, onto the round roof seen on the aerial.",
'st-johnsbury-athenaeum-st-johnsbury':'Coordinate from the building outline on OpenStreetMap; the aerial shows the building there.',
'stellafane-observatory-springfield':"Placed on the clubhouse on the aerial: a small building with an ell in a hilltop clearing, with a round white dome just north of it, as the Register form describes. The Register list's own coordinate is in the woods about 200 m south.",
'emma-willard-house-middlebury':'Coordinate from the building outline on OpenStreetMap; the aerial shows the house there, across the street from the college.',
}
