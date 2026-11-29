# November 29, 2026: Janesville, Wisconsin. Eleven standing buildings in the city, most taken as leads from the names
# in one walk-through video (the record is source/videos/20260626_X5Bh0i3QaRY.md) and each checked in sources opened
# for this batch: National Register nomination forms (read through the Park Service's NPGallery), the Wisconsin
# Historical Society's Architecture and History Inventory records, Wikipedia read as raw text (and the Rock County
# Register list), SAH Archipedia, Clio's Janesville tour, the Rock County Historical Society's pages, the First
# Congregational church's own page and JP Cullen's project page. Nothing in an entry comes from the video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'janesville_ortr','label':'Janesville, Wisconsin: mill, churches and downtown blocks','added':'2026-11-29 03:43'}

RK=W('National Register of Historic Places listings in Rock County, Wisconsin')
def AHI(n,label): return L('Wisconsin Historical Society property record: '+label,'https://www.wisconsinhistory.org/Records/Property/HI'+n)
def NRF(n,label): return L('National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
CLIO=L('Clio: Janesville Wisconsin Tour','https://theclio.com/tour/358')

PLACES=[
N('janesville-cotton-mill','Janesville Cotton Mill','Janesville','wi','industry','standing',42.68391,-89.02715,'exact','view','walk','','1874–1875',
  "Wisconsin's first cotton mill, built for the Janesville Cotton Manufacturing Company beside the Rock River, whose water turned its machinery. Clio gives the building as begun in September 1874 and finished in February 1875. SAH Archipedia says it ran 400 power looms and 10,000 spindles and by 1880 employed some 250 workers, mostly immigrant girls from Ireland and Germany; the company reorganised as the Janesville Cotton Mills in 1886 and made cloth until about 1900. Shirt and clothing makers used it in the 20th century. It was made into apartments and town houses in the mid-1980s (Archipedia gives 1986; a library history gives 1985).",
  look="A three-storey cream brick factory on limestone foundations, more than a hundred feet each side of a five-storey front tower that held the stairs and a cable-worked freight elevator. Three arched windows mark the tower's fourth storey, where a water cistern for fighting fires was kept, and a mansard-roofed belfry (a replacement) crowns it. The 1980 Register form records a stone plaque dated 1874 on the tower. Rows of segmental-arched windows along the plain brick walls. A separate two-storey cream brick building of 1874 to 1888 stands with it.",
  accn="Private apartments (The Cotton Mill Apartments) at 220 North Franklin Street: seen from the street and the riverside. Not open to visitors.",
  links=[L('SAH Archipedia: Janesville Cotton Mill','https://sah-archipedia.org/node/21761'),AHI('114952','Janesville Cotton Co. Mills'),NRF('80000186','Janesville Cotton Mill'),L('Clio: The Janesville Cotton Mill','https://theclio.com/tour/358/17'),RK],
  conf='mixed',brick='no',bcol='buff',hours=''),
N('lappin-hayes-block-janesville','Lappin-Hayes Block','Janesville','wi','civic','standing',42.68275,-89.02269,'exact','view','walk','','1855, 1899',
  "A four-storey business block at Main and East Milwaukee streets, on the spot where Henry Janes, the town's namesake, built his cabin in 1836. Thomas Lappin, who opened the first store in Janesville, put up this $36,000 block in 1855 with five shops, offices, and an 800-seat hall on the top floors, Lappin's Hall, the city's main public hall until 1870. Northwestern Mutual Life had its offices here from 1858. In 1899 the Hayes brothers bought it and had Peabody & Beauley of Chicago remodel it as the city's first modern office building. The upper floors were closed in 1974.",
  look="The upper storeys and their window hood moulds are largely as built in 1855 (Wikipedia), with the 1899 changes: round sheet-metal towers on the two corners and a projecting metal cornice with modillions. The shop fronts have all been changed. The 1976 Register form calls the walls Milwaukee cream brick painted red, while Wikipedia calls the upper storeys red brick; not settled here. Interior not checked.",
  accn="Private commercial building at the corner of Main and East Milwaukee streets, downtown: seen from the street.",
  links=[W('Lappin-Hayes Block'),NRF('76000224','Lappin-Hayes Block'),RK],
  conf='mixed',brick='?',hours='',arch='Peabody & Beauley',archw='The 1976 Register form and Wikipedia: Arthur Peabody and William J. Beauley of Chicago designed the 1899 remodelling'),
N('st-patrick-church-janesville',"St. Patrick's Catholic Church",'Janesville','wi','worship','standing',42.67646,-89.02649,'exact','view','walk','','1864',
  "The church of Janesville's first Catholic congregation, organised in the 1840s (the state record gives 1847, Clio 1846) and made up mostly of the Irish of the old Fourth Ward. The present church was built in 1864, replacing a building of 1848; a school and convent were added beside it. It stands in the Old Fourth Ward Historic District.",
  look="Romanesque Revival, of cream brick (Clio), with large entries and round-arched windows. Interior not checked.",
  accn="Active Catholic church at Cherry and Lincoln streets (the state record gives 301 South Cherry Street, OpenStreetMap 315 Cherry Street): seen from the street. Mass times were not checked from the parish's own page, which could not be opened when this was written.",
  links=[AHI('20083',"St. Patrick's Roman Catholic Church"),L("Clio: St. Patrick's Catholic Church",'https://theclio.com/entry/40574'),RK],
  conf='mixed',brick='no',bcol='buff',hours='?'),
N('st-mary-church-janesville',"St. Mary's Catholic Church (Nativity of Mary)",'Janesville','wi','worship','standing',42.68538,-89.02112,'exact','view','walk','','1900–1902',
  "The church of a congregation formed in 1876 for Janesville's German Catholics, as a second parish beside St. Patrick's. It began in a small wooden building and built this church between 1900 and 1902 for $50,000. The state record names F. H. Kemp of Beloit as the architect (Clio gives Mark Kemp), Fred Roessling Sr. of Janesville as supervising architect and contractor, and Tappendorf of Rock Island as the builder. The parish is now Nativity of Mary.",
  look="Late Gothic Revival in Menominee pressed brick: a tall steeple at the entrance end, pointed-arch windows with tracery and stained glass. Clio's photograph caption notes a slight lean of the spire. The state record lists a datestone among its sources; its words were not read. A June 2024 photograph on Wikimedia Commons shows red brick with white trim and a second, shorter spire. Interior not checked.",
  accn="Active Catholic church at 313 East Wall Street, on Prospect Hill: seen from the street. Mass times were not checked from the parish's own page, which could not be opened when this was written.",
  links=[AHI('50011',"St. Mary's Catholic Church"),L("Clio: St. Mary's Catholic Church",'https://www.theclio.com/entry/23507'),RK],
  conf='mixed',brick='yes',bcol='red',hours='?',arch='F. H. Kemp',builder='Tappendorf of Rock Island',archw="Wisconsin Historical Society record: 'F.H. Kemp, a Beloit architect, designed the building'; Clio names him Mark Kemp"),
N('first-congregational-church-janesville','First Congregational Church','Janesville','wi','worship','standing',42.68004,-89.02658,'exact','open','walk','','1868–1875',
  "The congregation was founded in February 1845 with fifteen members and finished its first church, of brick, in 1850. A larger church took its place in 1868; after a fire on May 1, 1875 the sanctuary was rebuilt inside the standing walls (the state record dates the building to 1875). A Kimball organ was given in 1902 and a ten-bell chime and peal in 1907, both by the Jeffris family.",
  look="Late Gothic Revival in brick: a high-pitched roof, buttresses, pointed arches and wheel windows. Inside, a three-sided balcony and the 1902 Kimball organ with an echo organ in the upper balcony (its console replaced in 2003); the church's page says the bell tower, with a tenor bell of 3,030 pounds, is one of the largest of its kind in the region. The oldest part of the building is now a Spiritual Arts Center with a labyrinth and galleries.",
  accn="Active United Church of Christ congregation at 54 South Jackson Street. Anyone may come to the Sunday service. The office is open Tuesday to Thursday 9 a.m. to 1 p.m. or by appointment, per the church's page. Street parking downtown.",
  links=[L('First Congregational UCC: our historical building','https://janesvilleucc.org/about-us/our-historical-building'),AHI('41098','First Congregational Church'),RK],
  conf='mixed',brick='?',hours='Sunday 10 a.m. worship; office Tue to Thu 9 a.m. to 1 p.m.'),
N('court-street-methodist-church-janesville','Court Street Methodist Church','Janesville','wi','worship','standing',42.68186,-89.02185,'exact','view','walk','','1868',
  "A Methodist church built in 1868 on the site of the American House, a stagecoach hotel that burned in 1867, with shops at street level and the sanctuary above. The congregation used it until 1905, when the Masonic Western Star Lodge bought it; the lodge stayed until 1965, and J. C. Penney rented the ground floor from 1920 to 1974. It was later Rock County Appliance and TV; the state record now calls it The Venue. One photograph record dates it to 1870.",
  look="A brick building about 50 by 138 feet in a restrained Second Empire style, with one of the few mansard roofs in the city; the shop fronts are altered but the upper floors are largely intact. The 1977 Register form says the balconied sanctuary on the second and third floors, with richly carved and stained wood mouldings, was virtually unaltered, and that the brick was painted grey-green about 1966. Its condition inside today was not checked.",
  accn="Private building at 36 South Main Street (the state record gives 38), across from the lower Courthouse Park: seen from the street.",
  links=[W('Court Street Methodist Church'),AHI('28446','Court Street Methodist Church'),NRF('77000045','Court Street Methodist Church'),RK],
  conf='mixed',brick='no',bcol='painted',hours=''),
N('fredendall-block-janesville','Fredendall Block','Janesville','wi','civic','standing',42.68222,-89.02139,'exact','view','walk','','1868–1869',
  "A three-storey block of shops below and flats above at South Main and Court streets, built in 1868 and 1869 to a design by George F. Schulze. The Register form calls it a fine example of Victorian commercial architecture and notes that it kept some of its original shop fronts after more than a century.",
  look="Cream brick throughout, with seven cast-iron Corinthian pilasters dividing four shop fronts and two stair doors. The two southern shops keep their 1869 plate-glass fronts with recessed entrances between slender iron columns; the northern ones were remodelled about 1920. Above, each window has an elaborate brick hood, the third-floor hoods carried into inverted arches with diamond-patterned brick panels, under a corbelled brick cornice. A parapet over the front was taken off long ago.",
  accn="Private building at 33 to 39 South Main Street: seen from the street.",
  links=[NRF('82000706','Fredendall Block'),RK],
  brick='no',bcol='buff',hours='',arch='George F. Schulze',archw="The 1982 Register form: 'George F. Schulze, Architect'"),
N('janesville-pumping-station','Janesville Pumping Station','Janesville','wi','water','standing',42.68,-89.022778,'area','view','walk','','1887–1888',
  "The pumping station of Janesville's first waterworks. The city gave the franchise to Turner, Clarke & Rawson of Boston on May 10, 1887, and accepted the finished plant on June 2, 1888. Ernest Boynton designed the 1887 section; additions followed in 1915, 1918, 1921 and 1930. The state record lists it later as the offices of Angus-Young Associates.",
  look="A red brick Queen Anne building with a water table, projecting sills, a stone belt course, a slate hip roof and a semicircular window in the front dormer; the additions are red brick too. The state record still lists a vented cupola; a 2015 photograph on Wikimedia Commons shows a tall square brick chimney and a stone tablet over a door lettered JANESVILLE WATER WORKS. Interior not checked.",
  accn="Private offices on South River Street (the state record gives 555 River Street): seen from the street.",
  links=[AHI('16832','Janesville Pumping Station'),NRF('85000494','Janesville Pumping Station'),RK],
  brick='yes',bcol='red',hours='',stone='JANESVILLE WATER WORKS.',stonew='A 2015 photograph on Wikimedia Commons (Janesville Pumping Station 4.JPG, by Sa magnuson33) shows the cut tablet under an arched window',arch='Ernest Boynton',archw='Wisconsin Historical Society record: Ernest Boynton designed the section built in 1887'),
N('myers-newhoff-house-janesville','Myers-Newhoff House','Janesville','wi','landmark','standing',42.68472,-89.02327,'site','view','walk','','1848',
  "A brick house built about 1848 for Peter Myers, a French-born merchant who later built the Myers Opera House. The Register form calls it one of Janesville's oldest and best preserved brick buildings. Aaron Newhoff, a clothier, owned it later; it has also been known as the Century Building.",
  look="A plain Greek Revival gable-roofed house of local vermilion brick over limestone foundations, three bays wide, lengthened two bays to the rear soon after it was built. Broad limestone lintels lie flush with the walls. It is built into a hill, so the foundations show as a full storey behind. The front door now has a low brick arch in place of what was probably a flat stone lintel.",
  accn="Private building at 121 North Parker Drive: seen from the street.",
  links=[AHI('44273','Myers-Newhoff House (Peter Myers House)'),NRF('79000277','Myers-Newhoff House'),RK],
  brick='yes',bcol='red',hours=''),
N('peter-myers-pork-packing-plant-janesville','Peter Myers Pork Packing Plant and Willard Coleman Building','Janesville','wi','industry','standing',42.68408,-89.02413,'exact','view','walk','','1850s–1902',
  "Three two-storey brick buildings at 117 to 123 North Main Street. 119 to 123 were Peter Myers's pork packing plant; Clio and Wikipedia give it as built in 1851 and call it the oldest commercial building in Janesville, while the 1983 Register form dates its two parts about 1857 and about 1868. 117, the Willard Coleman painter's shop, went up about 1858 to 1860 and was remade in 1900 to 1902.",
  look="Italianate brick. The south two-thirds of the packing plant is very plain, with segmental window arches of radiating brick; 117 is red brick with a cast-iron front bearing rosettes, a metal bay window and a band of decorative brickwork at the cornice. The form says remodelling took out the original interiors. Photographs on Wikimedia Commons show the packing plant's long front in cream brick beside the red brick of No. 117.",
  accn="Private shops and offices at 117 to 123 North Main Street: seen from the street.",
  links=[W('Peter Myers Pork Packing Plant and Willard Coleman Building'),NRF('83003418','Peter Myers Pork Packing Plant and Willard Coleman Building'),CLIO,RK],
  conf='mixed',brick='some',bcol='mixed',hours=''),
N('frances-willard-schoolhouse-janesville','Frances Willard Schoolhouse','Janesville','wi','civic','standing',42.6864,-89.0305,'area','open','walk','','1853',
  "A one-room school built in 1853 by Josiah Willard and his neighbours, where his daughter Frances Willard, later the temperance leader and suffragist, studied and taught. It was first called the little brown schoolhouse. It was moved to the county fairgrounds in 1972 and, on June 4, 2016, to the Rock County Historical Society's campus beside the Lincoln-Tallman House.",
  look="A small frame Greek Revival building about 18 by 24 feet, with returned cornices and a frieze board. There were two front doors, for boys and girls; one was boarded over when the siding was replaced about 1900. Inside, one room with a plaster ceiling, a hardwood floor and a low teacher's platform that may be partly the original.",
  accn="Owned by the Rock County Historical Society, on its campus on North Jackson Street with the Lincoln-Tallman House; the society says there is plenty of street parking on North Jackson and nearby streets and the schoolhouse is fully accessible. A state tourism listing says it is used for school tours; opening hours for the schoolhouse itself were not found on the society's pages.",
  links=[W('Frances Willard Schoolhouse'),L('Rock County Historical Society: campus access','https://rchs.us/campus-access'),NRF('77000054','Frances Willard Schoolhouse'),RK],
  brick='no',bcol='none',hours='?',apart='lincoln-tallman-house-janesville: a separate one-room school moved onto the same museum campus'),
]

PIN_NOTES={
 'janesville-cotton-mill':'OpenStreetMap outline of the mill on North Franklin Street; the address point for 220 North Franklin Street is 40 m away.',
 'lappin-hayes-block-janesville':'Wikipedia coordinate, at the corner of Main and East Milwaukee streets.',
 'st-patrick-church-janesville':'OpenStreetMap point for the church at 315 Cherry Street.',
 'st-mary-church-janesville':'Address point for 313 East Wall Street.',
 'first-congregational-church-janesville':'OpenStreetMap point for the church at 54 South Jackson Street.',
 'court-street-methodist-church-janesville':'Moved onto the building on the west side of Main Street at the Court Street corner, where the address point for 36 South Main Street also falls; the Register list point was in the street.',
 'fredendall-block-janesville':'Register list point, on the building at the north corner of South Main and Court streets, across Main from the Methodist church; the address point for 33 South Main Street is 5 m away.',
 'janesville-pumping-station':'Register list point, on a long building beside the river; not matched to the pumping station by name. The address point for 555 South River Street falls 600 m south-east among houses, so the spot is not settled.',
 'myers-newhoff-house-janesville':'Address point for 121 North Parker Drive; the Register list point was 45 m east, on a parking lot. The house itself was not picked out on the aerial.',
 'peter-myers-pork-packing-plant-janesville':'Between the address points for 117 and 123 North Main Street, on the row of buildings on the river side of the street; the Register list point was in the street.',
 'frances-willard-schoolhouse-janesville':'On the historical society campus east of the Lincoln-Tallman House; the small schoolhouse itself was not picked out on the aerial.',
}
