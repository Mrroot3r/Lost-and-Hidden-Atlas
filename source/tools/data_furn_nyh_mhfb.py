# Iron furnaces of the Hudson Highlands and lower Hudson (Orange, Rockland, Putnam and Westchester counties), second pass:
# the Queensboro ironworks on Popolopen Brook, and the buildings round the West Point Foundry at Cold Spring that went with it
# (the workers' chapel, the foundry school, the house of Robert P. Parrott, who ran the foundry and the Greenwood furnaces),
# and the links of the Great Chain at West Point. Read from the Army's Queensboro Ironworks booklet, Wikipedia, the National
# Register record, the National Historic Landmark nomination of the West Point Foundry, HMdb, the Chapel Restoration, the
# Putnam History Museum, the Hudson River Valley National Heritage Area and the West Point garrison's visitor page.
from data_b import N
from data_ma import W

def NR(ref, label): return ['National Register record %s (%s)' % (ref, label), 'https://npgallery.nps.gov/AssetDetail/NRIS/' + ref]
QB_BOOK = ['Queensboro Ironworks (U.S. Army, West Point booklet, 1995)', 'https://home.army.mil/westpoint/index.php/download_file/f037a081-ca52-4a1b-be22-5bdc8eafcb16/765']
WPF_SITES = ['West Point Foundry sites (Hudson River Valley National Heritage Area)', 'https://www.hudsonrivervalley.org/west-point-foundry-sites']
WPF_NHL = ['West Point Foundry, National Historic Landmark nomination (2021)', 'https://home.nps.gov/subjects/nationalhistoriclandmarks/upload/West_Point_Foundry_NHL_WSecFinal_2021-08-03_Redacted.pdf']
WP_VISIT = ['Visitor information (U.S. Army Garrison West Point)', 'https://home.army.mil/westpoint/about/visitor-information']

BATCH={'key':'furn_nyh_mhfb','label':'Iron furnaces, Hudson Highlands and lower Hudson','added':'2026-12-11 12:03'}

PLACES=[
N('queensboro-ironworks-popolopen-ny','Queensboro Furnace and Forge (Queensboro Ironworks)','Town of Highlands, West Point','midh','industry','ruins',41.3140,-74.0210,'area','permit','hike','','about 1788 to the 1840s',
  'A charcoal iron furnace and a finery forge on Popolopen Brook, built about 1788 to replace the Forest of Dean furnace upstream, which had stopped when the British took Forts Clinton and Montgomery in 1777. The owners were mostly New York City merchants; the Army\'s booklet thinks Samuel Leonard and Josiah Dean, of ironworking families in southeastern Massachusetts, designed and built it. The furnace went out of blast in the first decade of the 1800s, and the forge, which had two fires in 1799 and 1810, ran into the 1840s. An 1851 county map already marks both as ruins.',
  'The stone furnace stack is the main thing left; it was stabilized in 1908, when a plaque was put on it, and its inside is largely filled in. Nothing of the furnace building shows above ground, and roadwork quarried away part of the old charging bank. Downstream on the north bank the forge site is plain on the ground: a large bank of forge waste, a working floor, a stone retaining wall and the wheel pit in the brook (all from the Army\'s 1995 booklet).',
  'A colonial-era stone furnace stack hidden on Army land beside a busy gorge trail.',
  'On the West Point Military Reservation, along the north bank of Popolopen Brook just above where Queensboro Brook comes in. The Army\'s booklet says access is limited: visits are by appointment with the Military Academy\'s Cultural Affairs Office, and digging, collecting or disturbing anything is against federal law. The public Popolopen Gorge trails turn up the Queensboro Brook valley to go round the Army land (Wikipedia). No hours.',
  [QB_BOOK, W('Popolopen')],
  conf='mixed', brick='?', hours='?'),

N('chapel-of-our-lady-cold-spring-ny','Chapel of Our Lady Restoration (the West Point Foundry workers\' chapel)','Cold Spring','midh','worship','standing',41.41449,-73.95831,'exact','open','walk','','1833',
  'A small Greek Revival chapel built in 1833 for the Irish immigrants who worked at the West Point Foundry and their families, on land given by the foundry\'s Gouverneur Kemble, who also paid toward it; it was the first Roman Catholic church in the Hudson Valley. The architect was Thomas Kelah Wharton, a 19-year-old from England. The parish left it in 1906 and fire damaged it in 1927. A group bought it from the Archdiocese in 1971, restored it, and dedicated it in 1977 as a place of no one faith.',
  'A temple-fronted chapel on a bluff above the Hudson, with Tuscan columns (a plain, unfluted kind of Doric). Its walls are locally made red brick under stucco, so no brick shows. It is used for a Sunday music series, readings, weddings and other gatherings; interior not checked.',
  'The chapel the foundry built for its Irish ironworkers, saved from ruin in the 1970s.',
  'Run by the Chapel Restoration, a nonprofit, at 45 Market Street by the Cold Spring waterfront. Its own history page gives no open hours for visitors; it opens for its scheduled concerts, readings and events (see its calendar). The street and the riverside walk outside are public.',
  [['About the Chapel (The Chapel Restoration)','https://chapelrestoration.org/about-the-chapel/'], WPF_SITES],
  conf=None, brick='no', hours='?',
  arch='Thomas Kelah Wharton', archw='The Chapel Restoration\'s history page: designed by Thomas Kelah Wharton, a 19-year-old immigrant from England'),

N('foundry-school-cold-spring-ny','West Point Foundry School (Putnam History Museum)','Cold Spring','midh','civic','standing',41.41688,-73.95027,'exact','open','walk','','1830',
  'The West Point Foundry built this school in 1830 for its immigrant apprentices; it was enlarged in 1867 for the workers\' children and was part of the Philipstown schools until 1891. William H. Taylor, a former foundry superintendent, bought it as his house in 1914. The Putnam County Historical Society bought it in 1960, and a renovation in 2006 brought back the 1867 design and added galleries and archive rooms. It is now the Putnam History Museum.',
  'The old schoolhouse, with a 19th-century schoolroom kept inside. The collections include cannon and tools from the foundry, things the foundry made, and John Ferguson Weir\'s 1866 painting The Gun Foundry (Hudson River Valley Heritage Area).',
  'The school an ironworks built for its apprentices, now the museum of the foundry.',
  'Putnam History Museum, 63 Chestnut Street, Cold Spring; hours from the museum\'s own page, which does not give the season\'s dates or any fee. The Heritage Area\'s page gives other hours (Tuesday to Thursday 10 to 4 and weekends 2 to 5, March 9 to December 16), so check before going. The West Point Foundry Preserve is a short walk away.',
  [['The West Point Foundry School (HMdb)','https://www.hmdb.org/m.asp?m=71315'], ['Hours (Putnam History Museum)','https://www.putnamhistorymuseum.org/visit-2/hours-admission'], WPF_SITES, WPF_NHL],
  conf='mixed', brick='?', hours='Wednesday to Sunday 12 to 4 p.m. (museum page; season dates not given)'),

N('plumbush-cold-spring-ny','Plumbush (Robert P. Parrott\'s house)','Philipstown, south of Cold Spring','midh','landmark','standing',41.41891,-73.94187,'site','view','drive','','1865',
  'Plumbush was the house and farm of Robert Parker Parrott, who ran the West Point Foundry and invented the Parrott gun; he and his brother Peter also owned the Greenwood Iron Works at Arden, whose Greenwood and Clove furnaces made iron for the foundry. The local architect George Edward Harney built the house for him in 1865, after patterns of Andrew Jackson Downing. Parrott died in 1877. It became a restaurant in 1971, and since 2014 the main house and one outbuilding have been used by the Manitou School, a private elementary school.',
  'An irregular Gothic Revival house in three blocks under a hipped roof of patterned slate, with a veranda curving round the south and west sides and chimneys carrying medieval crosses; much of the original window work and ornament is left. Three other buildings share the 9-acre lot, which backs onto the Cold Spring Cemetery. Interior not checked.',
  'Where the man behind the Parrott gun lived, among the iron towns of the Highlands.',
  'Private: a school (Wikipedia). At the junction of Route 9D and Peekskill Road south of Cold Spring; whether the house can be seen well from the road was not checked. Do not go onto the school grounds.',
  [NR('82005386','Plumbush'), W('Plumbush'), W('Clove Furnace Ruin')],
  conf=None, brick='?', hours='?',
  arch='George Edward Harney', archw='National Register record 82005386 (architect George E. Harney) and Wikipedia: built for Parrott by local architect George Edward Harney in 1865'),

N('great-chain-links-trophy-point-ny','Great Chain links at Trophy Point','West Point','midh','curio','standing',41.39500,-73.95636,'site','permit','walk','','1778',
  'In 1778 the Americans stretched the Great Chain across the Hudson from West Point to Constitution Island to stop British ships; it was about 600 yards long, weighed some 65 tons, and the Royal Navy never tried to run it. Its links were made at the Sterling Iron Works in Warwick, Orange County, and at Long Pond in New Jersey (HMdb\'s marker on Constitution Island). Thirteen links, one for each of the first states, are kept at West Point.',
  'A section of thirteen great iron links laid out at Trophy Point on the Military Academy grounds, among the old cannon above the river (HMdb\'s photograph caption puts them there). A replica of the chain lies on Constitution Island by its marker, and a piece of the wooden boom that held it up is at Washington\'s Headquarters in Newburgh.',
  'Iron from the Highlands furnaces that kept the British fleet out of the Hudson.',
  'Trophy Point is inside the West Point Military Reservation. Visitors without a military ID must get a local credential at the Visitor Control Center (2107 New South Post Road, Highland Falls), open every day 6 a.m. to 6 p.m., with a REAL ID or passport; foreign visitors must be escorted, and scheduled bus tours go with a guide (garrison visitor page). Whether a given tour stops at Trophy Point was not checked.',
  [['The Great Chain (HMdb)','https://www.hmdb.org/m.asp?m=89095'], WP_VISIT, W('Sterling Iron Works')],
  conf='mixed', brick='no', hours='Visitor Control Center every day 6 a.m. to 6 p.m. (garrison page)'),
]

PIN_NOTES={
 'queensboro-ironworks-popolopen-ny':'Placed by the Army booklet\'s words (north bank of Popolopen Brook, just above the mouth of Queensboro Brook) on the north bank of the creek just north of where OpenStreetMap ends Queensboro Brook; the leaf-on aerial shows only woods and the creek, the bare-ground picture could not be fetched, and the federal land map puts this spot in state parkland, so the pin is only the area and the stack may lie a little away on Army land.',
 'chapel-of-our-lady-cold-spring-ny':'Address point for 45 Market Street from the ArcGIS geocoder, which falls on OpenStreetMap\'s Chapel of Our Lady Restoration building at the water\'s edge; the aerial shows the small building there.',
 'foundry-school-cold-spring-ny':'OpenStreetMap\'s Putnam History Museum building at 63 Chestnut Street (the geocoder\'s address point is 18 m away); the aerial shows the house there.',
 'plumbush-cold-spring-ny':'Moved from Wikipedia\'s coordinate, which is on the road junction of Route 9D and Peekskill Road, to the school buildings OpenStreetMap maps on the lot northeast of it, which the aerial shows as a cluster of buildings; which one is the 1865 house was not settled.',
 'great-chain-links-trophy-point-ny':'HMdb\'s position for the cannon markers at Trophy Point, on the paths of the point above the river on the aerial; the chain is shown on the point, its own spot not mapped.',
}
