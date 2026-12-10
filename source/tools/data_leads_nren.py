# December 10, 2026: leads from the queue (PROMPTS.md job 3), settled one at a time. Each place here began as a lead (a name
# from a video tour or a row in an earlier session's note); the lead was a tip only and every fact below comes from the
# sources linked on the place.
from data_b import N
from data_ma import W
BATCH={'key':'leads_nren','label':'Leads settled: New Haven, the Sand Hills, Bruneau, Estell Manor, the Côte-de-Beaupré and Kansas City','added':'2026-12-10 04:54'}

NPS='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[
N('wolfs-head-old-hall-yale','Wolf\'s Head Old Hall (first Wolf\'s Head tomb), Yale','New Haven','ctsw','civic','standing',41.31416,-72.92466,'site','view','walk','','1884–',
  'The first meeting hall, or "tomb", of Wolf\'s Head, the Yale senior society founded in 1883 as the Third Society. It was put up within months of the founding, a Romanesque Revival building at 77 Prospect Street, across the street from the Grove Street Cemetery, drawn by McKim, Mead and White for the Phelps Trust Association and finished in 1884; the New York Times called it in 1903 the most modern and handsomest building of its kind. Yale bought it in 1924, when the society moved to its new hall on York Street, and let it to a fraternity and to other societies; it now houses Yale\'s Institution for Social and Policy Studies.',
  look='A narrow-windowed Romanesque hall on Prospect Street facing the Grove Street Cemetery. Interior not checked; it is university offices.',
  hook='The society hall Yale bought when the wolves moved out.',
  accn='Owned by Yale University and used as offices: look from the Prospect Street sidewalk. Street parking or the city garages downtown.',
  links=[W('Wolf\'s Head Society')],
  brick='?',arch='McKim, Mead and White',archw='Wikipedia, Wolf\'s Head Society: the former hall at 77 Prospect Street was designed by the firm McKim, Mead and White'),

N('spade-ranch-store-ellsworth','Spade Ranch Store (Morgan\'s Store)','Ellsworth','ne','civic','standing',42.059444,-102.281111,'exact','open','drive','','1898–',
  'A two-storey frame company store built about 1898 at the Burlington railroad hamlet of Ellsworth, in the Sand Hills, for the Spade Ranch: it was the ranch\'s business office, its general store and the post office, and a ten-horse freight wagon ran from it to the ranch headquarters 23 miles away. After the ranch was foreclosed in 1927 the store passed to Lawrence and Hazel Graham, who ran it until 1967 and lived upstairs. Veldon and Wade Morgan bought it in 1971 and built warehouses behind it for a western tack and saddle works with over 100 workers, closed in 2000; Wade Morgan runs it as a ranch supply and general store. It was listed on the National Register in 2010.',
  look='The two-storey front-gabled store on Sheridan Road (Nebraska 27) with a porch along the whole front; the porch posts and roof joists carry the brands of the ranches round about, and mid-century hitching posts stand along it. The first storey is board and batten and the second stucco, both changes of 1928 to 1967 over the first clapboards; the two-over-two front windows are thought to be original. The small gabled wing on the north is still the post office, with a panel of old post-office boxes inside.',
  hook='The Spade Ranch\'s company store, still selling to ranchers.',
  accn='A working store and post office (Morgan\'s): customers go in during business hours, which were not found on any page read. Park in front on Nebraska 27. The register form of 2010 gives the building\'s history.',
  links=[W('Spade Ranch Store'),['National Register record 10000629',NPS+'10000629']],
  brick='no',bcol='none',hours='?',builder='Merritt and Sons',archw='National Register form (2010): constructed in 1898 by local carpenters, Merritt and Sons; Wikipedia: built by W.T. Merrit'),

N('bruneau-episcopal-church','Bruneau Episcopal Church','Bruneau','id','worship','standing',42.88114,-115.79897,'area','view','drive','','1911–',
  'A small frame church on a triangular lot just north of Idaho Highway 51, on the south edge of Bruneau, built in 1911 (probably that summer) to plans by the Boise firm Tourtellotte and Hummel. It was the last of a run of commissions the firm did for Bishop James Funsten of the Episcopal Diocese of Idaho, who carried the plans to Bruneau himself; Wikipedia adds that the women of the area raised the money for it. By 1982, when it was listed, it was being used as an antique store and was nearly unaltered.',
  look='A shiplap-sided church with a front-facing gable and a gabled entry porch carrying an open belfry (the bell was gone by 1982). The windows, four down each side, have pointed upper panes that make lancets, and the doors have pointed panels. What it is used for today and the interior were not checked.',
  accn='Privately owned in 1982; present owner and use not checked. Look from Idaho Highway 51 or the village street.',
  links=[W('Bruneau Episcopal Church'),['National Register record 82000356',NPS+'82000356']],
  brick='no',bcol='none',arch='Tourtellotte and Hummel',archw='National Register record 82000356 and its inventory sheet: drawings signed Tourtellotte and Hummel'),

N('estellville-glassworks','Estellville Glassworks ruins','Estell Manor','njs','industry','ruins',39.39075,-74.74184,'exact','public','walk','','1825–1877',
  'The ruins of a glass factory that John H. Scott built in 1825 on land owned by the Estell family; Daniel E. Estell bought it in 1834 and the family ran it until 1877. It was the only south Jersey glassworks that made both bottle glass and window glass, along with canes, paperweights and other pieces, and at its height it employed some eighty men and boys in about fifteen buildings, with ten to twelve workers\' houses nearby; Estell ships carried the glass to Boston, New York, Philadelphia and Baltimore. The sandstone ruins were stabilised with a state grant in 1991 and are part of Atlantic County\'s Estell Manor Park, which also holds the remains of the Bethlehem Loading Company\'s 1917 shell-loading plant.',
  look='Low sandstone walls and piles of stone and brick in the woods: what is left of the pot house, the melting furnace and the flattening house, each with a marker panel that explains the work done there. A photograph on Wikimedia Commons shows a tall red-brick chimney standing over stone walls and a low arch.',
  hook='Where glassblowers swung eight-pound gobs of molten glass in the Pine Barrens.',
  accn='Estell Manor Park, Atlantic County Parks, on New Jersey Route 50 south of Mays Landing. Park in the lot on Purple Heart Drive and walk the Glassworks Trail a few hundred feet to the ruins. The park\'s hours could not be read when this was written (the county\'s pages refused the connection).',
  links=[['New Jersey Historic Trust: Estellville Glassworks','https://nj.gov/dca/njht/funded/sitedetails/estellville_glassworks.shtml'],['HMdb: Estellville Glass Factory','https://www.hmdb.org/m.asp?m=92354'],['HMdb: The Melting Furnace','https://www.hmdb.org/m.asp?m=92367'],['Noyes Museum: Estell Empire online tour','https://noyesmuseum.org/online-estell-sightseeing-tour']],
  brick='some',bcol='red',th=[39.39237,-74.74337],thn='Estell Manor Park lot, Purple Heart Drive'),

N('maison-racine-sainte-anne-de-beaupre','Maison Racine','Sainte-Anne-de-Beaupré','qc','landmark','standing',47.01197,-70.96262,'site','view','drive','','c1780–',
  'A long, low stone farmhouse of a storey and a half on avenue Royale, classed a historic monument by Quebec in 1975. The first part, with its ground floor at ground level and walls under lime render, was built about 1780; about 1820 the house was enlarged, a dairy was added at one end, the eaves were given their bell-cast curve and a decorative chimney was put up. Outbuildings of about 1820 stand round it, the layout of a traditional Côte-de-Beaupré farm. The Canadian Register gives 1760 as its construction date, the Quebec statement it quotes about 1780.',
  look='Whitewashed stone walls, a pitched roof partly in Canadian-pattern tin, three stone chimneys (the one on the west gable decorative), deep curved eaves, wooden casement windows and gabled dormers; the south front shows by its openings that it is two dwellings built one after the other. The stone dairy with its cedar-shingle roof is attached at the east gable. Inside, the statement lists two fireplaces, six built-in cupboards and a steep miller\'s stair; the interior is not open.',
  accn='Owner not checked and no visiting found: look from avenue Royale (Route 360) only.',
  links=[['Canadian Register of Historic Places: Maison Racine','https://historicplaces.ca/en/rep-reg/place-lieu.aspx?id=1739']],
  brick='no',bcol='none',conf='mixed'),

N('phillis-wheatley-school-willis-chapel-kc','Phillis Wheatley School and Willis Chapel AME Church, Kansas City','Kansas City','kcmo','worship','standing',39.02628,-94.55237,'exact','view','drive','','1928–',
  'The old Wheatley public school of the 54th Street neighbourhood, a Black community platted as Mozier Place in 1887 and Dunbar Park in 1911. The school began at 54th Street and Prospect Avenue on land given by Ann Mozier; in 1928 its two one-room buildings were moved here to 54th Street and South Benton and a two-room school was added beside them. After the school closed in the 1950s, Willis Chapel AME Church bought the buildings. It was listed on the National Register in January 2026 under the study of African American heritage in Kansas City.',
  look='The school buildings at 5332 South Benton Avenue, used by the church; all three show in the 1940 tax photographs. A recent photograph on Wikimedia Commons shows the church as a long low building in grey siding with a slender steeple and a covered entrance; how much of each school building is inside it, and the interior, were not checked.',
  accn='An active church: look from South Benton Avenue. Service times not checked.',
  links=[['African American Heritage Trail of Kansas City: 54th Street Neighborhood','https://aahtkc.org/54th-street-neighborhood'],['Missouri Department of Natural Resources: nominations heard October 10','https://dnr.mo.gov/communications/news/missouri-advisory-council-historic-preservation-meets-october-10']],
  brick='no',bcol='none',conf='mixed'),
]

PIN_NOTES={
 'wolfs-head-old-hall-yale':'Address point for 77 Prospect Street.',
 'spade-ranch-store-ellsworth':'National Register list point for the store.',
 'bruneau-episcopal-church':'OpenStreetMap\'s church building in Bruneau, about 120 m from Wikipedia\'s point; the aerial is too coarse to pick out the church, so the pin marks the right part of the village only.',
 'estellville-glassworks':'OpenStreetMap point for the glassworks ruins on the Glassworks Trail; the HMdb marker is 60 m north.',
 'maison-racine-sainte-anne-de-beaupre':'Address point for 9050 avenue Royale.',
 'phillis-wheatley-school-willis-chapel-kc':'Address point for 5332 South Benton Avenue.',
}
