# December 4, 2026: Delaware, seventh pass, taken with tools/choose.py --thinnest. Facts come from the linked sources only,
# read in this session: Park Service Register records and forms and Wikipedia articles read as raw text, plus the Delaware
# Historical Society's page for Old Town Hall. Many Register forms for these places are only photograph sheets, so some
# entries rest on Wikipedia's summary of the listing.
from data_b import N
from data_ma import W

NPS='https://npgallery.nps.gov/AssetDetail/NRIS/'

BATCH={'key':'de_mcqt','label':'Delaware: Wilmington\'s old halls, Brandywine-country churches and mills, Odessa, and two sweet potato houses','added':'2026-12-04 12:28'}

PLACES=[
N('old-town-hall-wilmington','Old Town Hall, Wilmington','Wilmington','de','civic','standing',39.74158,-75.55013,'site','open','drive','','1798',
  'Old Town Hall was built in 1798 as Wilmington\'s town hall and housed the city government until 1916. The Register form describes a large two-storey brick building in late Georgian and early Federal style, five bays wide, with a middle pediment holding a clock face, a large octagonal cupola and a half-octagonal bow on the back. The first-floor windows sit in arched openings with marble keystones, and the floors are divided on the front by a thin band of marble. The form says the roof is neither a true gambrel nor a plain pitched roof, and that Delaware has only one other like it.',
  'The cupola and clock pediment, the marble belt course and keystones, and the half-octagon bow at the back. Inside, the building now forms part of the Delaware History Museum.',
  'Wilmington\'s 1798 town hall, now part of a history museum.',
  'Owned and managed by the Delaware Historical Society. Its own page gives the hall\'s hours as Wednesday to Saturday, 12 to 5 p.m., closed Sunday to Tuesday, included with admission to the Delaware History Museum and the Mitchell Center for African American Heritage; visitors reach the hall through the glass connector across from the entrance to the One State Many Stories exhibit. Parking not checked.',
  [['National Register record: Old Town Hall',NPS+'74000605'],W('Old Town Hall (Wilmington, Delaware)'),['Delaware Historical Society: Old Town Hall','https://dehistory.org/old-town-hall/']],
  conf='mixed',brick='?',hours='Wed-Sat 12-5; closed Sun-Tue (page of the Delaware Historical Society, read December 4, 2026)'),

N('old-customshouse-wilmington','Old Customshouse, Wilmington','Wilmington','de','civic','standing',39.74132,-75.54918,'site','view','drive','','1855',
  'The Old Customshouse at 516 North King Street was built in 1855 after Congress, at the Board of Trade\'s urging, paid for a permanent custom house in 1852. It was meant for the customs service alone, but the Federal Court and the Post Office shared it until 1897. In the Korean and Vietnam war periods it was the place in Delaware where draftees first reported. Wikipedia says Wilmington University bought it from the federal government in 1983, investors bought it in 2008, and the State of Delaware bought it in 2018 with plans for judicial offices and community court rooms. The Register record names Ammi B. Young, the federal government\'s architect, and William Graves.',
  'The 1855 government building on King Street. The Register\'s 1970 photograph notes that the gate posts appear to be original. Interior not checked.',
  'An 1855 federal custom house by a famous government architect.',
  'Owned by the State of Delaware according to Wikipedia (2018 sale); whether the public may go in was not found, so look from King Street. A large public garage stands beside it. Parking not checked.',
  [['National Register record: Old Customshouse',NPS+'74000604'],W('Old Customshouse (Wilmington, Delaware)')],
  conf='mixed',brick='?',arch='Ammi B. Young; William Graves',archw='National Register record (architects: Young, Ammi Burnham; Graves, William)'),

N('red-clay-creek-presbyterian-church','Red Clay Creek Presbyterian Church (McKennan\'s Church)','Newark','de','worship','standing',39.75194,-75.65972,'site','view','drive','cemeteries','1853',
  'A white stuccoed stone church on a hill beside its old graveyard. The first church here was built in 1761 and pulled down in 1853, when the present building went up. The form describes a two-storey building, once rectangular and now cruciform in plan through additions to the rear, with a Greek Revival colonnaded porch, a fanlight and an enclosed vestibule. A date stone marked "WM 1761" from the old church is set in the south wall. Wikipedia also calls it McKennan\'s Church.',
  'The columned porch and fanlight, the "WM 1761" stone in the south wall, and the old graveyard around the church. Interior not checked.',
  'A Greek Revival church of 1853 carrying the datestone of its 1761 predecessor.',
  'An active congregation (the Register gives its address as 500 McKennan\'s Church Road, near Newport). Service times and parking were not found, so look from the road and ask before going in. The Register\'s own coordinate and Wikipedia\'s differ by more than a kilometre; the pin was checked against the aerial.',
  [['National Register record: Red Clay Creek Presbyterian Church',NPS+'73000532'],W('Red Clay Creek Presbyterian Church')],
  conf='mixed',brick='no',bcol='none'),

N('fairview-odessa','Fairview (Mayor James Moore House), Odessa','Odessa','de','landmark','standing',39.44885,-75.64813,'site','view','drive','','c. 1773',
  'Fairview was begun in the early 1770s and is, the Register form says, a well-preserved late Colonial Georgian house of the grain-growing country of the lower Delaware Valley. Unlike most of its neighbours it was not heavily rebuilt in the 1830 to 1870 wave of remodelling; the owners kept it as they found it in the 1940s. It is two full storeys, one room deep, with a centre passage and an original kitchen ell. The front wall is Flemish bond brick over a rubble fieldstone foundation; the gables, back and kitchen wing are common bond with glazed brick in some of the header courses. Wikipedia also calls it the Mayor James Moore House.',
  'The five-course water table, the corbelled belt course between the floors, the Flemish bond front and the three gable-end chimneys. Interior not checked.',
  'A 1770s brick farmhouse that escaped Victorian remodelling.',
  'Private house on Route 299 south-east of Odessa; look from the public road only. Owner, parking and any open days were not found. The Register\'s coordinate and Wikipedia\'s differ by about a kilometre; the pin was checked against the aerial.',
  [['National Register record: Fairview',NPS+'84000835'],W('Fairview (Odessa, Delaware, 1773)')],
  conf='mixed',brick='?'),

N('old-st-pauls-church-odessa','Old St. Paul\'s Methodist Episcopal Church, Odessa','Odessa','de','worship','standing',39.45743,-75.66058,'site','view','drive','','1851-1852',
  'A Greek Revival church on High Street designed by the Philadelphia architect Samuel Sloan and built in 1851 and 1852. Wikipedia describes a two-storey brick building of 45 by 65 feet with a low gable roof. It stopped being a church in 1955 and houses a local museum and cultural centre. The Register\'s photograph sheet lists stained glass windows in the west wall and a main auditorium inside.',
  'The Greek Revival front on High Street; stained glass in the west wall and the old auditorium, as pictured in the Register photographs. Interior not seen in this research.',
  'A Samuel Sloan church of 1852, now a small museum.',
  'Hours and who runs the museum were not found, so treat it as view-only until a page says otherwise. Parking not checked.',
  [['National Register record: Old St. Paul\'s Methodist Episcopal Church',NPS+'82002353'],W('Old St. Paul\'s Methodist Episcopal Church')],
  conf='mixed',brick='?',arch='Samuel Sloan',archw='Wikipedia and the National Register record (architect: Sloan, Samuel)'),

N('thomas-phillips-mill-newark','Thomas Phillips Mill Complex, Newark','Newark','de','industry','standing',39.69139,-75.77778,'site','view','drive','','1795',
  'A grist mill first built in 1795 on the Christina River on Nottingham Road, with the mill owner\'s house on a rise to the west and a miller\'s house of about the middle of the 1800s to the south-east. The Register form says the mill went up in two phases that show as a seam in the stonework. Wikipedia describes a banked, two-and-a-half-storey, gable-roofed mill of uncoursed fieldstone at the basement and first floor and weatherboarded frame above. The form says the three buildings and their setting belong together and that the house and mill keep a high degree of integrity.',
  'The stone-and-frame mill, the owner\'s house above it and the river edge that bounds the property. Interior not checked.',
  'A 1795 stone grist mill with its owner\'s and miller\'s houses.',
  'Private property (the 1983 form lists a private owner at 708 and 712 Nottingham Road). Look from the public road. Parking not checked.',
  [['National Register record: Thomas Phillips Mill Complex',NPS+'83001403'],W('Thomas Phillips Mill Complex')],
  conf='mixed',brick='no',bcol='none'),

N('head-of-christiana-church-newark','Head of Christiana Presbyterian Church, Newark','Newark','de','worship','standing',39.69194,-75.78667,'site','view','drive','cemeteries','1859 (congregation 1708)',
  'A one-storey, four-bay brick church with a gable roof, built in 1859 for a congregation that Scotch-Irish settlers founded in 1708. Beside it is a four-and-a-half-acre graveyard with burials from the middle of the 1700s. The Register lists it at 1100 Church Road.',
  'The plain brick church and, beside it, the old graveyard with its 1700s stones. Interior not checked.',
  'A brick church of 1859 for a congregation of 1708, with an 1700s graveyard.',
  'Active congregation; service times and parking were not found. The graveyard is next to the church; look from the road and ask before going in.',
  [['National Register record: Head of Christiana United Presbyterian Church',NPS+'83001343'],W('Head of Christiana Presbyterian Church')],
  conf='mixed',brick='?'),

N('st-johns-methodist-springfield-crossroads','St. John\'s Methodist Church, Springfield Crossroads','Georgetown','de','worship','standing',38.68202,-75.30751,'site','view','drive','cemeteries','1907',
  'A one-storey frame Carpenter Gothic church of 1907 at Springfield Crossroads, about three miles south-east of Georgetown, on a raised brick foundation under a steep gable roof, with lancet windows and a two-storey bell tower with a steeple. The crossroads also holds a house and a small frame store of the 1800s. The church hall began as a Civilian Conservation Corps camp building near Georgetown and was moved here in 1949. The graveyard has burials from 1853. The Chapel Road beside it was named for its link with St. George\'s Chapel.',
  'The steeple and lancet windows, the old store across the crossroads and the churchyard.',
  'A 1907 country church whose hall was once a CCC camp building.',
  'Active church on State Route 30 at Springfield Crossroads; service times and parking not found. Look from the road.',
  [['National Register record: St. John\'s Methodist Church',NPS+'90001071'],W('St. John\'s Methodist Church (Georgetown, Delaware)')],
  conf='mixed',brick='?'),

N('collins-potato-house-laurel','Collins Potato House, near Laurel','Laurel','de','curio','standing',38.52639,-75.605,'site','view','drive','','late 1800s',
  'A sweet potato house: a storehouse of the kind that southern Delaware built from the late 1800s to the 1940s, when sweet potatoes were "king" and then blight ended the boom. Wikipedia says it was the first built in the Little Creek Hundred area and is one of the last of its kind. It is a two-storey balloon-frame building, 19 by 30 feet, with a central aisle between bins (five a side, upstairs and down), triple-layered walls for frost protection and a coal stove for heat. The form says the first floor has since become a stable.',
  'The gable-front shape with a loading door high in the end wall, now partly under metal siding. A building type found almost nowhere else.',
  'A frost-proof barn for sweet potatoes from when they were king in Delaware.',
  'Private farmland on Road 509, 1.9 miles south of Laurel; look from the road only. Parking not checked.',
  [['National Register record: Collins Potato House',NPS+'90001692'],W('Collins Potato House'),['Register form (text)','https://npgallery.nps.gov/GetAsset/a8e6ab84-b8f7-4ab7-9ced-e42b2894e197']],
  conf='mixed',brick='no',bcol='none'),

N('dickerson-potato-house-delmar','Dickerson Potato House, near Delmar','Delmar','de','curio','standing',38.55,-75.67444,'site','view','drive','','c. 1900',
  'A second surviving sweet potato house, built about 1900: a two-storey, gable-fronted balloon-frame building on a brick foundation, about 30 feet 4 inches by 23 feet 3 inches. Wikipedia says it keeps the features that mark a potato house: multiple layers of sheathing, gable-end orientation, an interior chimney and closely fitting window hatches.',
  'The gable front, the tight window hatches and the brick foundation. Compare with the Collins house to the north.',
  'A second sweet potato house of about 1900, still on its foundation.',
  'Private farmland at the junction of Delaware roads 494 and 498; look from the road only. Parking not checked.',
  [['National Register record: Dickerson Potato House',NPS+'90001693'],W('Dickerson Potato House')],
  conf='mixed',brick='?'),
]

PIN_NOTES={
 'old-town-hall-wilmington':'Wikipedia coordinate, on the building at Market Street; compared with the aerial.',
 'old-customshouse-wilmington':'Wikipedia coordinate for the building on North King Street; compared with the aerial.',
 'red-clay-creek-presbyterian-church':'Wikipedia coordinate; the Register gives one over a kilometre west, so both were compared with the aerial.',
 'fairview-odessa':'Wikipedia coordinate; the Register gives one about a kilometre south, so both were compared with the aerial.',
 'old-st-pauls-church-odessa':'Wikipedia coordinate, on High Street; compared with the aerial.',
 'thomas-phillips-mill-newark':'Wikipedia coordinate for the mill by the Christina River; compared with the aerial.',
 'head-of-christiana-church-newark':'Wikipedia coordinate for the church on Church Road; compared with the aerial.',
 'st-johns-methodist-springfield-crossroads':'Moved about 45 metres from the Wikipedia coordinate onto the church seen on the aerial at the crossroads.',
 'collins-potato-house-laurel':'Wikipedia coordinate for the building beside Road 509; compared with the aerial.',
 'dickerson-potato-house-delmar':'Wikipedia coordinate for the building near the road junction; compared with the aerial.',
}
