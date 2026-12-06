# December 6, 2026: a "leads" session (PROMPTS.md job 3). Four leads from the queue that stood up as places:
# the Emeline Fairbanks Memorial Library at Terre Haute (a video name), the Penn Mutual buildings on Walnut Street in
# Philadelphia with John Haviland's Egyptian facade (a video name), Robert Weir's stone-fronted row on Clinton Avenue in
# Albany (a note's lead) and Lock 45 of the Genesee Valley Canal at Nunda (a LEADS.md row).
from data_b import N
from data_ma import W

BATCH={'key':'leads_gagd','label':'Leads settled: Terre Haute, Philadelphia, Albany and Nunda','added':'2026-12-06 18:51'}

PLACES=[
N('fairbanks-library-terre-haute','Emeline Fairbanks Memorial Library (Fairbanks Hall)','Terre Haute','in','civic','standing',39.47032,-87.40701,'site','view','walk','','1904–1906',
  'Terre Haute\'s public library, given by the businessman Crawford Fairbanks in honour of his mother, Emeline, and built of Indiana limestone in the Beaux Arts manner to designs by W. H. Floyd and C. E. Scott. Indiana State University\'s history of its buildings gives the informal opening and dedication as April 29, 1906, and the formal opening to the public as August 11, 1906. In June 1915 Earl R. Dean and T. Clyde Edwards came here to look up the ingredients of Coca-Cola, and a picture of a cocoa pod in the Encyclopaedia Britannica led to the design of the contour bottle. Indiana State University acquired the building in 1979 and remodelled it in 1984 as studio and classroom space; it is now Fairbanks Hall.',
  'A limestone Beaux Arts library at Seventh and Eagle Streets (222 North Seventh Street), on the edge of the university campus. Interior not checked.',
  'The library where the Coca-Cola bottle was drawn.',
  'Owned by Indiana State University and used for teaching; seen from the street. No page read says when the public may go in. Street parking downtown; its hours and fees were not checked.',
  [W('Emeline Fairbanks Memorial Library'),['Indiana State University: Fairbanks Hall, 1906','https://scholars.indianastate.edu/iv-buildings/11'],['Waymarking: Emeline Fairbanks Memorial Library','https://www.waymarking.com/waymarks/WM19TC6_Emeline_Fairbanks_Memorial_Library_Terre_Haute_USA']],
  brick='no',arch='W. H. Floyd; C. E. Scott',builder='Modern Construction Company',archw='Indiana State University, Fairbanks Hall, 1906: "DESIGNED BY: W. H. Floyd and C. E. Scott CONSTRUCTED BY: The Modern Construction Company of Terre Haute"'),
N('penn-mutual-walnut-street-philadelphia','Penn Mutual buildings and the Egyptian Revival facade, Walnut Street','Philadelphia','pae','civic','standing',39.9474,-75.1505,'site','view','walk','','about 1839 (facade); 1916 and 1931',
  'Penn Mutual Life Insurance moved in 1916 into a new head office by Edgar Viguers Seeler at the corner of Walnut and Sixth Streets, and in 1931 added a twenty-storey granite block beside it by Ernst J. Matthewson. In 1971 to 1975 the company built a glass tower behind them. To make room it pulled down the Pennsylvania Fire Insurance Company\'s building at 508 to 510 Walnut Street, an Egyptian Revival front by John Haviland of about 1839 that Theophilus P. Chandler Jr. had doubled in 1902, and kept only its facade, which now stands on its own as a screen in front of the new building.',
  'From Walnut Street: the 1916 building on the Sixth Street corner, the tall 1931 granite block, and further east the free-standing stone facade with winged suns and papyrus-leaf columns. The 1970s tower behind them is a modern building. Interior not checked.',
  'A front with nothing behind it: an 1830s Egyptian facade kept as a screen.',
  'Private offices, seen from Walnut Street. The picture caption in the Wikipedia article dates the Seeler building 1913; its text says the company moved there in 1916. Downtown parking is in paid garages; none was checked.',
  [W('Penn Mutual'),['Historic American Buildings Survey: Pennsylvania Fire Insurance Company, 508-510 Walnut Street (data pages)','https://tile.loc.gov/storage-services/master/pnp/habshaer/pa/pa1000/pa1038/data/pa1038data.pdf']],
  conf='mixed',brick='?',arch='Edgar Viguers Seeler; Ernst J. Matthewson; John Haviland',archw='Wikipedia, Penn Mutual: the 1916 headquarters "designed by Edgar Viguers Seeler", the 1931 addition "by architect Ernst J. Matthewson"; the Historic American Buildings Survey: the facade\'s architects were "John Haviland and Theophilus Parsons Chandler, Jr"'),
N('weir-row-clinton-avenue-albany','Robert Weir\'s stone-fronted row, Clinton Avenue','Albany','alb','landmark','standing',42.6633,-73.7658,'area','view','walk','','1889',
  'A row of eight identical houses built in 1889 by the Albany real estate developer Robert Weir in the middle of the block of Clinton Avenue between Lexington Avenue and Robin Street, on the south side. The Clinton Avenue Historic District nomination of 1988 calls it the finest row of stone-fronted houses on the avenue, mixing Romanesque and Queen Anne features. Three houses beside it were built separately the same year to match.',
  'Look for the arched first-floor windows, the two-sided oriel windows on the second floor and the gabled parapets with cornices. The pin marks the middle of the block, not the row itself: the street numbers were not found. Whether all eight still stand was not checked on the ground; the nomination is from 1988. Interior not checked.',
  '',
  'Private houses: seen from the Clinton Avenue sidewalk. Street parking; its rules were not checked.',
  [W('Clinton Avenue Historic District (Albany, New York)'),['Clinton Avenue Historic District nomination (Living Places)','https://www.livingplaces.com/NY/Albany_County/Albany_City/Clinton_Avenue_Historic_District.html']],
  conf='mixed',brick='?',builder='Robert Weir',archw='Clinton Avenue Historic District nomination (1988): "Constructed in 1889 by real estate developer Robert Weir"'),
N('genesee-valley-canal-lock-45-nunda','Genesee Valley Canal Lock 45, Nunda','Nunda','wny','canal','ruins',42.57846,-77.94779,'site','view','drive','canal','1851–1878',
  'Four locks of the Genesee Valley Canal climbed about forty feet through the village of Nunda, Locks 42 to 45, each 90 feet long and 15 feet wide, built of local bluestone and lined with wooden planks. They were used from 1851 until the canal was given up and drained at the end of the 1878 season. Lock 45, on the western edge of the village beside the road to Oakland, filled with debris and was hidden by brush; in February 2024 the Nunda Historical Society had the trees and brush cleared from it and from part of the canal bed. The state\'s 1940 marker beside it says the seventeen locks that lifted the canal over the hill to Portage began here.',
  'The surviving western end of the lock\'s north wall, by the 1940 roadside marker "17 Locks" on Route 436. Lock 42 has its own marker on North State Street (Route 408) at Fourth Street.',
  'A canal lock dug out of the brush in 2024.',
  'The lock is on private land; the historical society thanks the owners for their cooperation and says the wall can now be seen by visitors. Look from the roadside by the marker on Route 436; do not go onto the land without asking. Parking on the shoulder was not checked.',
  [['Nunda Historical Society newsletter, Spring 2024: Uncovering Lock 45 (PDF)','https://www.nundahistory.org/NHS%20Newsletter%20Spring%202024.pdf'],['HMdb: 17 Locks marker','https://www.hmdb.org/m.asp?m=147923'],['HMdb: Lock 42 marker','https://www.hmdb.org/m.asp?m=87689'],W('Genesee Valley Canal')],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'fairbanks-library-terre-haute':'Wikipedia\'s coordinate for the library. On the aerial it falls on Seventh Street among the campus buildings; which building is the library was not told from above, so the pin marks the site.',
 'penn-mutual-walnut-street-philadelphia':'Wikipedia\'s coordinate for the Penn Mutual article; on the aerial it falls on the tall block among the Penn Mutual buildings, so the pin marks the site.',
 'weir-row-clinton-avenue-albany':'The middle of the south side of Clinton Avenue between Lexington Avenue and Robin Street, between the address points of those two corners; the row itself was not picked out on the aerial.',
 'genesee-valley-canal-lock-45-nunda':'HMdb\'s position for the 1940 "17 Locks" marker on Route 436, which the historical society says stands near the lock. On the aerial the point is on the road beside a strip of trees on its south side; the lock wall itself cannot be seen from above.',
}
