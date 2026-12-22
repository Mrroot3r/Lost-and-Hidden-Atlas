# December 22, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Four places added: the Ferndale School (Sullivan County, New York), the Waddell House museum at Wevertown (Warren County,
# New York), Sharon Lodge No. 28 IOOF in Parkersburg, West Virginia, and the West Coast Grocery (Tacoma Grocery) building in Tacoma.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_jqpc','label':'Leads settled: a one-room school, a lumberman\'s house museum, an Odd Fellows hall and a Tacoma grocery','added':'2026-12-22 10:52'}

PLACES=[
N('ferndale-school-district-6','Ferndale School (District 6 School)','Ferndale, Town of Liberty','cat','school','standing',41.77685,-74.74109,'site','view','drive','','about 1850 to the 1950s',
  "A one-room district schoolhouse built about 1850 and used as a school into the 1950s, Wikipedia says. It is a one-storey wood-frame building with clapboard siding and a gable roof with exposed rafters, three bays wide and five deep; a small wing was added in the early 1900s, and a woodshed stands on the lot. It was listed on the National Register of Historic Places in 2005.",
  look="The small clapboard schoolhouse with its gable roof and the later wing, and the woodshed beside it. What it is used for now was not checked; interior not checked.",
  hook='',
  accn="At Upper Ferndale Road and Ferndale-Loomis Road, the National Register record says. Who owns it now was not checked: look from the road and do not go onto the lot. Manion's General Store, also on the Register, is about 350 m away.",
  links=[W('Ferndale School'),L('National Register record 04001437','https://npgallery.nps.gov/AssetDetail/NRIS/04001437')],
  brick='no'),

N('waddell-house-wevertown','Waddell House (Johnsburg Historical Society museum)','Wevertown, Johnsburg','adk','mansion','standing',43.63366,-73.94183,'site','open','drive','','about 1869–1870',
  "A tall, square fourteen-room house with a belvedere on the roof, built by the lumberman Robert Waddell and his wife Electa from planks cut at the sawmill he ran on Mill Creek. Stories from Open Space gives 1870 as the year it was built; the historical marker in front gives about 1869. The Johnsburg Historical Society bought it in 2021, a donation of stock by Glenn Pearsall making the purchase possible, and after two years of work opened it as its museum, the Waddell Museum, over a Fourth of July weekend.",
  look="The square house with its rooftop belvedere at the Route 28 and Route 8 corner, and inside, the historical society's collections on the history of Johnsburg. Which original fittings survive inside was not checked.",
  hook='A lumberman\'s house built of his own sawmill\'s planks, now the town museum.',
  accn="Owned by the Johnsburg Historical Society, 2363 State Route 28 at the Route 8 intersection, Wevertown. When it opened, the society said it aimed to open the museum on Fridays and Saturdays through Columbus Day (Stories from Open Space); the Town of Johnsburg's visitor list names the Waddell House among its museums. Days and times were not confirmed from the society's own page: check before going.",
  links=[L('Stories from Open Space: A new home for Johnsburg history','https://stories-from-open-space.org/trip-reports/a-new-home-for-johsburg-history'),L('Town of Johnsburg: rainy day activities','https://johnsburgny.gov/rainy-day-activities/')],
  brick='no',hours='?'),

N('sharon-lodge-28-ioof-parkersburg','Sharon Lodge No. 28 IOOF (Odd Fellows Lodge Hall)','Parkersburg','wv','lodge','standing',39.26533,-81.56031,'exact','view','walk','','1897',
  "An Odd Fellows lodge hall of 1897, the first known work of the West Virginia architect H. Rus Warne. Wikipedia describes a five-storey masonry building in an eclectic Romanesque Revival style with a deep hipped roof behind two stepped-gable parapets; SAH Archipedia calls the front a 'wonderfully confused facade' of cream brick with rough sandstone trim, and notes that a sketch published during building shows a tidier pattern of windows, so it may have been remodelled. The 2023 Downtown Parkersburg Historic District nomination says it housed Paran Encampment No. 3 of the Odd Fellows, a court of the Tribe of Ben Hur, a commandery of the Knights of St. John and the Modern Woodmen. It was listed on the National Register in 1982.",
  look="The buff brick front with a rock-faced stone entrance in the middle, round-headed second-floor windows under a corbelled brick cornice, a datestone with the three linked rings of the Odd Fellows, and the twin stepped gables on top. Several windows and the side bays have been filled in (2023 nomination). Interior not checked.",
  hook='A young architect\'s first building, which Archipedia calls wonderfully confused.',
  accn="312 to 316 Fifth Street, downtown, between Market and Avery Streets. Its present owner and use were not checked: view from the street. Street parking downtown.",
  links=[W('Sharon Lodge No. 28 IOOF'),L('SAH Archipedia: Odd Fellows Lodge','https://sah-archipedia.org/node/22848'),L('Downtown Parkersburg Historic District nomination (2023)','https://wvculture.org/wp-content/uploads/2023/11/WV_WoodCo_DowntownParkersburgHistoricDistrict_Form.pdf')],
  brick='no',bcol='buff',arch='H. Rus Warne',archw='Wikipedia and SAH Archipedia both name H. Rus Warne as the architect, 1897'),

N('west-coast-grocery-tacoma','West Coast Grocery Building (Tacoma Grocery Company)','Tacoma','wa','bank','standing',47.24597,-122.43735,'site','view','walk','','1906 or earlier',
  "A wholesale grocery building on Pacific Avenue in the old Jobbers' District, with shop space in front and a warehouse behind on a spur of the Prairie Line railway. The sources disagree on its start: the City of Tacoma's inventory of the Union Depot-Warehouse district gives it a build date of 1906 and names it for the Tacoma Grocery Company and the Love, Johnson Company (the University of Washington's survey says Love, Johnson renamed itself the Tacoma Grocery Company in 1906 and moved), while the Prairie Line Trail page says its first tenant, Tacoma Grocery, went under in the Panic of 1893 and West Coast Grocery took the space three years later. West Coast Grocery, which sold under the brand Amocat (Tacoma spelt backwards), used it as a warehouse until 1970, and the University of Washington renovated it in 1996 for its Tacoma campus.",
  look="The Italianate front on Pacific Avenue, and at the back on the Prairie Line Trail the old loading docks, kept as covered walkways. Interior not checked.",
  hook='Amocat: Tacoma spelt backwards, on a grocer\'s warehouse.',
  accn="University of Washington Tacoma campus, 1732 to 1738 Pacific Avenue; the Prairie Line Trail runs behind it. View from the street and the trail. Street parking and campus lots nearby.",
  links=[L('Prairie Line Trail: West Coast Grocery','https://prairielinetrail.org/site/west-coast-grocery'),L('City of Tacoma: Union Depot-Warehouse district inventory (2019)','https://cms.tacoma.gov/planning/historic-preservation/districts/hp-pub-udw-inventory-2019.pdf'),L('University of Washington Tacoma campus historic resources report','https://facilities.uw.edu/files/media/tacoma-campus-hra.pdf')],
  conf='mixed',brick='yes',bcol='red'),
]

PIN_NOTES={
 'ferndale-school-district-6':'Wikipedia article\'s coordinate, about 30 m from the National Register list point; on the aerial it falls on a small building beside the road junction.',
 'waddell-house-wevertown':'Address point for 2363 State Route 28, Wevertown, about 30 m from the historical marker\'s position; on the aerial it falls on the square house at the corner of Routes 28 and 8.',
 'sharon-lodge-28-ioof-parkersburg':'Address point for 312 Fifth Street, a few metres from the National Register list point; on the aerial it falls on the building on the south-west side of Fifth Street.',
 'west-coast-grocery-tacoma':'Address point for 1732 Pacific Avenue; on the aerial it falls on the long building between Pacific Avenue and the Prairie Line.',
}
