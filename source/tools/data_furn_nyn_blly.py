# Iron furnaces and forges of New York's northern iron district: the Saranac and Ausable valleys of Clinton County, the
# Champlain shore at Westport, the Lyon Mountain mines, and the Clifton Iron Company's furnace on the Grasse River in
# St. Lawrence County. Read from the New York State Museum's "Iron in New York" (Record 8, 2018, chapter 1 by Gordon C.
# Pollard), the New York State Geological Association field trip guides of 1988 (eastern Adirondacks) and 2014 (western
# Adirondacks), the town and Pomeroy Foundation marker texts as the Historical Marker Database and the foundation give them,
# Lakes to Locks Passage, the Adirondack History Center Museum, the Center for Land Use Interpretation, Adirondack Life
# and Wikipedia.
from data_b import N
from data_ma import W

def HM(n, title): return ['Historical Marker Database: "%s" (marker %s)' % (title, n), 'https://www.hmdb.org/m.asp?m=%s' % n]
NYSM8 = ['Iron in New York, New York State Museum Record 8 (2018), chapter 1 by Gordon C. Pollard', 'https://www.nysm.nysed.gov/sites/default/files/nysm_rec_8_ironworks.pdf']
NYSGA88 = ['Iron industry of the eastern Adirondack region (NYSGA field trip guide, 1988)', 'https://ottohmuller.com/nysga2ge/Files/1988/NYSGA%201988%20A7%20-%20Iron%20Industry%20Of%20The%20Eastern%20Adirondack%20Region.pdf']
NYSGA14 = ['Magnetic iron mining in the western Adirondacks (NYSGA field trip guide, 2014)', 'https://ottohmuller.com/nysga2ge/Files/2014/NYSGA%202014%20B6%20-%20History%20and%20Geology%20Review%20of%20Magnetic%20Iron%20Mining%20in%20the%20Western%20Adirondacks.pdf']

BATCH={'key':'furn_nyn_blly','label':'Iron furnaces, northern New York','added':'2026-12-11 12:07'}

PLACES=[
N('clifton-iron-furnace-twin-falls-ny','Clifton Iron Company furnace ruins, Twin Falls','Clarksboro','nny','industry','ruins',44.33314,-75.02531,'site','public','walk','','1866–1870s',
  'The Clifton Iron Company, formed in 1863 by Zebulon T. Benton, John B. Morgan, Samuel B. Smith and Charles G. Myers, mined magnetite about two miles southwest of Clarksboro and built a charcoal furnace at Twin Falls on the Grasse River, worked by water from the sluiceway beside it. The 2014 field guide gives 1866 for the Twin Falls furnace in its history but also calls the ruin the furnace of 1863; a second furnace, with a brick chimney 160 feet high, was built at the mine in 1868. The mine gave the Town of Clifton its name, and the town\'s first meeting was held in the mine office.',
  'What is left of the stone furnace stands at Twin Falls beside the sluiceway, with piles of ore and charcoal around it (the 2014 field guide photographed it in 2013). Part of the works is on an island in the river; the field party reached it over a fallen log, which the guide left as a choice. Height and condition of the stack were not checked.',
  'A charcoal iron furnace in the woods at a double waterfall on the Grasse River.',
  'The ruin is beside Tooley Pond Road at Twin Falls, on Forest Preserve land of the state Department of Environmental Conservation (Grass River Wild Forest on the federal land map). There is a small pull-off lot on the road. Take care at the sluiceway and the river. The Clifton mine itself, two miles southwest of Clarksboro, belongs to a hunting club that allows no entry.',
  [NYSGA14, W('Clifton, New York')],
  conf='mixed', th=[44.33286,-75.0252], thn='Pull-off on Tooley Pond Road at Twin Falls', brick='?', hours=''),

N('standish-catalan-forge-furnace-ny','Standish: Chateaugay Ore and Iron Company forge and furnace site','Standish','adk','industry','marker',44.69285,-73.95328,'area','view','drive','','1881–1907',
  'Standish, first called Williamstown, was the smelting village of the Chateaugay Ore and Iron Company, on the Saranac River below the Lyon Mountain mines. A town marker dates its Catalan forge to 1881 and says it made brick-like blooms; the 1988 field guide says the company had an eight-fire bloomery there by 1883, enlarged several times and shut in 1907. A blast furnace came next: built in 1885 by the field guide, first blown in on February 8, 1887 by the State Museum\'s history, and burning Lyon Mountain ore. Republic Steel bought the works in 1943.',
  'A small marker at the corner of Standish Road and Depot Road says what stood here. Whether any of the forge or the furnace can still be seen was not checked.',
  'The forge village that turned Lyon Mountain ore into blooms.',
  'Marker at a road corner in the hamlet; look from the road. The land round it is not known to be public.',
  [HM(57311,'Catalan Forge Furnace - 1881'), NYSGA88, NYSM8],
  conf='mixed', brick='?'),

N('saranac-iron-works-marker-ny','Saranac Iron Works marker','Saranac','adk','industry','marker',44.64892,-73.74675,'area','view','drive','','1826–1887',
  'A Catalan forge and rolling mill on the Saranac River, which the Town of Saranac\'s marker calls the first forge on the river, in 1826. Under the names Baker, Hull and Hopper it made iron the marker calls the world\'s best quality, used in ironclads of the Civil War; the last firm, Bowen and Signor, closed it in 1887.',
  'A town marker on the shoulder of Route 3. No source read says what is left of the forge.',
  'Iron for Civil War ironclads from a forge on the Saranac.',
  'Marker on New York Route 3 just north of Hardscrabble Road, put up by the Town of Saranac; read it from the road.',
  [HM(108145,'Saranac Iron Works')],
  conf=None, brick='?'),

N('caldwell-mine-forges-clayburg-ny','Caldwell (Cadwell) mine and forge settlement, Clayburg','Clayburg','adk','industry','marker',44.59535,-73.83886,'area','view','drive','','1841–1881',
  'The town marker gives 1841 for the Caldwell mine, which sent ore to forges along the Saranac and to Standish, and names Bowen and Williams in 1863 and A. Williams and the Chateaugay Ore and Iron Company in 1871. The 1988 field guide spells it Cadwell: Leander Cadwell and Lawrence Myers built four forges and a separator in 1844, there were six forges, two separators and trip hammers by 1846, Myers became sole owner in 1855, and the works closed in 1881.',
  'A marker at Silver Lake Road and Route 3. Gordon Pollard\'s survey mapped the mine, the ore works, charcoal sheds, houses and the company store over about eleven acres, but no source read says what can be seen today.',
  'A whole iron settlement with its own forges and store, mapped by archaeologists.',
  'Marker at the corner of Silver Lake Road and Route 3; the site itself was not checked and its owner is not known.',
  [HM(108144,'Caldwell Mine Site'), NYSGA88],
  conf='mixed', brick='?'),

N('keith-blast-furnace-salmon-river-ny','Keith\'s blast furnace marker, Salmon River','Plattsburgh','adk','industry','marker',44.62789,-73.44765,'area','view','drive','','1809–1830',
  'Alfred Keith built a blast furnace here in 1809, the first on Lake Champlain in northern New York by the Town of Plattsburgh\'s marker. Keith ran it until 1822 and Jacob Sax after him, until the flood of 1830 destroyed it.',
  'A town marker on Route 9 where it crosses the Salmon River. Nothing of the furnace is described as left.',
  'The first blast furnace on the New York side of Lake Champlain, washed away in 1830.',
  'Marker on New York Route 9 just north of South Junction Road; read it from the road shoulder.',
  [HM(108644,'Blast Furnace')],
  conf=None, brick='?'),

N('clintonville-bloomery-forge-ny','Clintonville bloomery forge site (Peru Steel and Iron Company)','Clintonville','adk','industry','traces',44.4655,-73.575,'area','view','drive','','1833–1890',
  'Clintonville on the Ausable River was the village of the Peru Iron Company, later the Peru Steel and Iron Company, which ran one of the largest bloomery forges in the region: sixteen charcoal fires making wrought iron from Palmer Hill and Arnold Hill ore, with a separator, a rolling mill and, by 1845, 1,800 tons of horse nails a year. The Pomeroy Foundation markers give 1833 to 1890; the State Museum\'s history says the mason Solomon Townsend built the stone forge in 1836 and that work ended in 1890. Archaeologists dug the site between 1994 and 2001.',
  'The marker on Lower Road stands at the nearest paved road to the forge, which was half a mile downstream. The State Museum says most of the forge\'s stone was carted off in the 1920s; what can still be made out is the shallow line of the tailraces, a few stubs of the separator house walls and the eroded U-shaped ore-roasting pits. A second marker on Route 9N tells the hamlet\'s story.',
  'Sixteen fires and a mile of iron works on the Ausable, now a few pits in the woods.',
  'Markers on Lower Road and on Route 9N, read from the road. Who owns the forge ground downstream was not found: treat it as private and do not go onto it without leave.',
  [['Bloomery Forge (William G. Pomeroy Foundation marker, 2019)','https://wgpfoundation.org/historic-markers/bloomery-forge'], HM(137824,'Clintonville'), NYSM8, NYSGA88,
   ['Waterpower, Iron, and Horse Nails (Clinton County Historical Association)','https://www.clintoncountyhistorical.org/news/hc-horsenails']],
  conf='mixed', brick='no', bcol='none', builder='Solomon Townsend', archw='New York State Museum Record 8: the mason Solomon Townsend built the stone forge and the separator house in 1836'),

N('sisco-furnace-westport-ny','Sisco furnace (Jacksonville) foundation, Westport','Westport','adk','industry','traces',44.19201,-73.42602,'area','ask','drive','','1840s–1862',
  'Francis H. Jackson of Boston, called in about 1842 to advise on a furnace for the Adirondack works of David Henderson and Archibald McIntyre, bought the Sisco Farm north of Westport and built an iron works there that took the name Jacksonville. Lakes to Locks Passage says the furnace was built on the dock in 1846, ran on steam with charcoal until 1853 and then on anthracite, passed to George W. Goff of Port Henry in 1857 and ran now and then until 1862; the Adirondack History Center Museum says it cost $100,000 and was in 1840 the most expensive and advanced furnace of its day. Jay Cooke\'s banking interests are said to have bought it later; the workers\' houses were razed and the furnace taken down.',
  'The furnace\'s large foundation now carries the tennis courts of a lakeside resort.',
  'The costliest furnace of its day now holds up a tennis court.',
  'On the grounds of a private resort (Normandie Beach) on Furnace Point Lane; ask the resort before going onto the grounds.',
  [['Sysco Blast Furnace (Lakes to Locks Passage)','https://passageport.org/places-to-go/sysco-blast-furnace/'], ['Westport (Adirondack History Center Museum)','https://adkhistorycenter.org/westport.html']],
  conf='mixed', brick='?', builder='Francis H. Jackson', archw='Adirondack History Center Museum: Jackson built the Sisco furnace, at a cost of $100,000'),

N('lyon-mountain-mines-ny','Lyon Mountain iron mines','Lyon Mountain','adk','industry','ruins',44.72386,-73.90532,'area','view','drive','','late 1800s–1967',
  'Lyon Mountain was the company town of the Chateaugay Ore and Iron Company, whose underground mines were among the deepest iron mines in the country, with stopes as much as 3,500 feet down by Wikipedia\'s count. Its low-phosphorus ore was chosen by John Roebling and Sons for the Brooklyn Bridge. Republic Steel ran the company from 1939 to 1967, when the mines closed; the town, about 3,000 people after the Second World War, fell to about 300.',
  'On the hill behind the hamlet a few abandoned mine buildings remain, fenced and overgrown (Center for Land Use Interpretation). Piles of ore sand and slag lie about the town, and a hoist tower over another shaft about a mile away now stands in an RV park. The railroad station in the hamlet is a museum of the mines.',
  'The mine that fed the Brooklyn Bridge, 3,500 feet down.',
  'The mine buildings are fenced: look from the public road only. The hoist tower is on private campground land. The Lyon Mountain Mining and Railroad Museum in the depot tells the story.',
  [['Lyon Mountain Mine Main Shaft Site (Center for Land Use Interpretation)','https://clui.org/projects/adirondack/explore-adirondack_park/lyon-mountain-mine-main-shaft-site'], W('Lyon Mountain, New York')],
  conf=None, brick='?', apart='lyon-mountain-station: the mine on the hill and the railroad depot in the hamlet are separate places'),

N('au-sable-forks-rogers-iron-town-ny','Au Sable Forks, the J. and J. Rogers iron town','Au Sable Forks','adk','town','standing',44.44124,-73.67583,'area','view','drive','','1834–1889',
  'Au Sable Forks grew round a four-fire forge that the Sable Iron Works bought from George Burt and Isaac Vanderwarker in 1834 and added a rolling mill and nail factory to. James and John Rogers bought it in 1837, joined it to their Black Brook forges and built the J. and J. Rogers Company (the Iron Company from 1870) into Clinton County\'s main iron works, with Catalan forges, ore from Palmer Hill and, in the 1870s, about 7,500 tons of iron a year and some 2,000 workers. Iron making stopped in 1889 and the company turned to pulp and paper; more than a hundred company houses were sold in 1955.',
  'The hamlet at the fork of the Ausable River, with the company\'s pulp and paper mill sites by the river and, in 1995, the old company store working again as the Au Sable Supply Store. Which company buildings still stand was not checked.',
  'A whole village that belonged to one iron family.',
  'A hamlet on public roads; the buildings are private.',
  [['Rise and Fall of a Company Town, Anne Mackinnon (Adirondack Life, 1995, reprinted 2019)','https://www.adirondacklife.com/2019/07/02/rise-fall-company-town/'], NYSM8, W('Au Sable Forks, New York')],
  conf='mixed', brick='?'),
]

PIN_NOTES={
 'clifton-iron-furnace-twin-falls-ny':'The 2014 field guide\'s coordinate for its Twin Falls stop; the aerial shows woods beside Tooley Pond Road just above the falls, with no stack to be seen through the trees (no LiDAR picture could be fetched).',
 'standish-catalan-forge-furnace-ny':'The marker\'s position from the Historical Marker Database; the aerial shows a road corner or shoulder there, which fits a roadside marker.',
 'saranac-iron-works-marker-ny':'The marker\'s position from the Historical Marker Database; the aerial shows a road corner or shoulder there, which fits a roadside marker.',
 'caldwell-mine-forges-clayburg-ny':'The marker\'s position from the Historical Marker Database; the aerial shows a road corner or shoulder there, which fits a roadside marker.',
 'keith-blast-furnace-salmon-river-ny':'The marker\'s position from the Historical Marker Database; the aerial shows a road corner or shoulder there, which fits a roadside marker.',
 'clintonville-bloomery-forge-ny':'The Pomeroy Foundation\'s coordinate for the Bloomery Forge marker; the aerial shows a road corner above the river there, which fits a roadside marker.',
 'sisco-furnace-westport-ny':'Lakes to Locks Passage\'s coordinate fell on a resort building; moved about 80 m to the tip of Furnace Point, the resort ground the source names; the tennis courts said to sit on the foundation could not be picked out on the aerial.',
 'lyon-mountain-mines-ny':'Placed on the aerial between two large buildings standing in woods on the hill east of the grey ore-sand pile behind the hamlet, which fits the source\'s fenced mine buildings on the hill behind town; not confirmed by name.',
 'au-sable-forks-rogers-iron-town-ny':'Wikipedia\'s coordinate for the hamlet fell in woods north of the village; moved onto the Main Street bridge over the river in the village centre, seen on the aerial.',
}
