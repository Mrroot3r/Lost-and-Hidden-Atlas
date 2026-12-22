# Historic mansions, Tennessee, Arkansas and the Carolinas: the rows of Wikipedia's list of historic mansions in the United
# States that the Atlas lacked. Pulaski, Memphis, Nashville; Little Rock, Hot Springs, Texarkana, Conway; Kernersville,
# Elkin, Corolla; Greenville, Charleston, Mount Pleasant.
# Read from Wikipedia, the National Register records and forms, the Arkansas and South Carolina state copies, SAH Archipedia,
# NC Architects & Builders, the Historic Charleston Foundation, the Daily Memphian and the pages of whoever runs each house.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpman_tenn','label':'Historic mansions, Tennessee, Arkansas and the Carolinas','added':'2026-12-22 16:52'}

PLACES=[
# ---- Tennessee
N('hallehurst-pulaski','Hallehurst','Pulaski','tn','mansion','standing',35.25196,-87.08789,'exact','ask','drive','','about 1883–1889; altered 1920s',
  'The farmhouse of Newton Harris White, a cattle farmer who was twice Speaker of the Tennessee Senate and led the Democrats there who favored Prohibition. Nobody is sure how old it is: Wikipedia says 1878, a local history says about 1883, and the Register form thinks a house stood here by about 1889. The local builder Abe McKissack altered it early in the 1900s; the form says that whether he added only the dining room or whole upper stories is argued over.',
  look='A two-and-a-half-story weatherboard house under a big gambrel roof, on a foundation of rough-faced stone, with porches on three sides. A dry-laid stone wall runs round the front yard, topped on one side with half-circle stones set on edge. The farm is still round it: a beehive-shaped cistern and a smokehouse of about 1889, a barn of about 1900, two silos of the late 1920s and a dairy barn of about 1950.',
  hook='A Prohibition-era Senate Speaker\'s farmhouse whose real age is still argued over.',
  accn='A private home on a working hay farm at 106 Little Dry Creek Road, in the Wales community west of Pulaski, at the corner of State Route 166; not open. The house stands about 100 yards back from the road behind trees, and no page read says how much of it shows, so ask before going closer than the road.',
  links=[W('Hallehurst'), NR('06000799','Hallehurst'), ['Register nomination: Hallehurst','https://npgallery.nps.gov/GetAsset/362fad19-a416-47ce-b085-ce35fd2fbca0']],
  conf='mixed', brick='?', builder='Abe McKissack', archw='The Register record names Abe McKissack; the form says he was the local builder who altered the house in the early 1900s'),

N('ashlar-hall-memphis','Ashlar Hall','Memphis','tn','mansion','standing',35.12617,-90.01527,'exact','view','drive','','1896',
  'A mock castle finished in 1896 for Robert Brinkley Snowden, a real estate developer who had grown up at the Annesdale mansion; the Register record names him as its architect too. It was a restaurant by the 1950s and later a nightclub, best known as Prince Mongo\'s Castle, which was shut as a nuisance in 2000. A new owner spent about eight years restoring it from 2017, millwork and roof included, and put it up for sale in late 2025.',
  look='A two-story castle of a house on Central Avenue, about 11,100 square feet, with a porte cochere on the north side and an entry porch on the west. Look along the top of the walls for the gargoyles: the Register photographs show them working as rain spouts. Interior not checked.',
  hook='A Memphis castle that went from mansion to Prince Mongo\'s nightclub.',
  accn='Private, at 1397 Central Avenue; not open when last read. In December 2025 the Daily Memphian reported it for sale. It had been meant to open as an event hall, and no page read says that it did. Look from the sidewalk.',
  links=[W('Ashlar Hall'), NR('83003061','Ashlar Hall'), ['Daily Memphian: Ashlar Hall for sale, December 2025','https://dailymemphian.com/article/57816']],
  conf=None, brick='?', arch='Robert Brinkley Snowden', archw='National Register record: architect Robert Brinkley Snowden'),

N('gilbert-mansion-nashville','Gilbert Mansion','Nashville','tn','mansion','standing',36.15223,-86.79817,'exact','view','drive','','1908',
  'Joseph Lightman, a stone mason and contractor who had come from Hungary, built this house in 1908 and designed it himself. In 1925 he and his son opened the cinema that is now the Belcourt Theatre. Harris Gilbert, a clothing merchant, bought the house in 1911 and it stayed with his family for decades. By 1979 it was one of the last big town houses left on this part of West End Avenue.',
  look='A foursquare house done in stone where most have wood: walls of rough-cut limestone in alternating 6-inch and 12-inch courses, a limestone porch with stone balusters, and rough-cut limestone brackets under the wide eaves of a clay tile roof. Carved stone spouts drain the porch. The doors and sidelights are leaded glass. The Register form counts nine fireplaces inside; the interior is offices and not open.',
  hook='A stone mason\'s own showpiece, still holding its place on West End Avenue.',
  accn='Law offices at 1906 West End Avenue; private inside. Look from the sidewalk. The office wing at the back is modern.',
  links=[W('Gilbert Mansion'), NR('79002423','Gilbert Mansion'), ['Register nomination: Gilbert Mansion','https://npgallery.nps.gov/GetAsset/69303f11-3234-42a7-b520-a3ef7c9173e6']],
  conf=None, brick='no', arch='Joseph Lightman', archw='Register form, builder and architect: Joseph Lightman, "a prominent stone mason in the area"'),

N('cheekwood-nashville','Cheekwood','Nashville','tn','mansion','standing',36.08921,-86.87659,'exact','open','drive','','1929–1932',
  'Leslie Cheek put about $1.25 million of his family\'s share in the sale of Maxwell House coffee into this country house and its gardens. He gave the architect Bryant Fleming control of everything, down to the furniture. Fleming found the hill was nearly solid limestone, so he cut a terrace out of it and built the house with the stone. The family moved in at Thanksgiving 1932, and Cheek died two years later. His daughter\'s family gave the place up for a botanical garden and art museum, which opened in 1960.',
  look='A Georgian-style limestone mansion of about 30,000 square feet on the crest of the hill, with stone terraces, pools, an iron wisteria arbor and boxwood gardens running down from it. Inside are pieces bought in England: doors from Grosvenor House in London, balusters from Queen Charlotte\'s palace at Kew and an 18th-century mantel. The old stables and garage, with their cupolas, are red brick; the gallery wing on the northwest corner is from 1980–1981.',
  hook='Maxwell House coffee money, turned into a limestone palace cut from its own hill.',
  accn='Run by Cheekwood Estate & Gardens, 1200 Forrest Park Drive. The mansion needs the Gardens and Mansion ticket, $26 to $29 for adults on the page read in December 2026; parking is extra for non-members. Closed Memorial Day, Labor Day, Thanksgiving, December 25 and January 1. Evening light shows from late November to early January have their own tickets.',
  links=[W('Cheekwood Botanical Garden and Museum of Art'), ['Cheekwood: visit','https://cheekwood.org/visit/'], NR('00000993','Cheekwood'), ['Register nomination: Cheekwood','https://npgallery.nps.gov/GetAsset/2efab656-6622-4517-8686-e8750c05f34f']],
  conf=None, brick='some', bcol='red', hours='Tuesday to Sunday 9 a.m. to 5 p.m.; 9 a.m. to 3:30 p.m. from early November to late January',
  arch='Bryant Fleming', archw='Register form: designed by the landscape architect and architect Bryant Fleming'),

N('graceland-memphis','Graceland','Memphis','tn','mansion','standing',35.04592,-90.02294,'exact','open','drive','','1939',
  'Ruth and Thomas Moore built this columned house in 1939 on a farm that had belonged to her family, the Toofs; it is named for her aunt Grace Toof. Elvis Presley lived here from 1957 until he died in the house in 1977, and he and his parents are buried in the garden. It opened as a museum on June 7, 1982, and draws around 600,000 people a year.',
  look='A two-story house on a rise among oaks, with a tall pedimented portico of four columns and a front faced in tan stone from Mississippi; the back wall and the low wings are stucco. Four stone steps between two marble lions lead to the door. Inside are Presley\'s rooms, among them one with a waterfall of cut stone built in the mid-1960s. The brick smokehouse of 1939 behind the house was his firing range.',
  hook='A 1939 country house that became the second most visited home in America.',
  accn='A ticketed house museum, 3764 Elvis Presley Boulevard. Closed Thanksgiving and December 25, and it shuts at 2 p.m. on December 24. The museum\'s own page says hours can change, so check before you go.',
  links=[W('Graceland'), ['Graceland: hours of operation','https://www.graceland.com/hours-of-operation'], NR('91001585','Graceland'), ['Register nomination: Graceland','https://npgallery.nps.gov/GetAsset/7c24e848-06c7-4179-8e20-ba02465cc66d']],
  conf=None, brick='?', hours='Daily 9 a.m. to 4 p.m.; last mansion tour at 4 p.m.',
  arch='Furbringer and Ehrman', archw='Register form: "The architects were a prominent Memphis firm, Furbringer and Ehrman"'),

# ---- Arkansas
N('hornibrook-house-little-rock','Hornibrook House (The Empress of Little Rock)','Little Rock','ar','mansion','standing',34.72800,-92.27532,'exact','open','drive','','1888',
  'James Hornibrook, a Canadian who had come to Little Rock after the Civil War and done well in business, spent seven years building this house for his wife and four children and finished it in 1888. He had two years in it: on May 24, 1890, coming home in the small hours from a party, he had a stroke and fell dead on his own front steps. It became a bed and breakfast in the 1990s and is still a small hotel.',
  look='Deep red brick on a high base of cut granite, with wooden porches wrapped round two sides and a corner tower three and a half stories tall that starts round and turns eight-sided, its stacked roofs a little like a pagoda. The Register form describes a stained glass skylight, a divided staircase and eight-sided rooms inside.',
  hook='He spent seven years building it, and died on the front steps two years later.',
  accn='A working inn, The Empress of Little Rock, 2120 South Louisiana Street, in the Governor\'s Mansion Historic District. The town\'s directory says it gives tours of the mansion, but the inn\'s page of tour times would not open, so ask before you go. The outside is in full view from two streets.',
  links=[W('Hornibrook House'), ['The Empress of Little Rock','http://www.theempress.com'], NR('74000497','Hornibrook House'), ['SAH Archipedia: The Empress of Little Rock','https://sah-archipedia.org/buildings/AR-01-PU39']],
  conf=None, brick='yes', bcol='red', hours='?', arch='Orlopp and Kusener', archw='SAH Archipedia: Orlopp and Kusener designed the house; the Register record says the architect is unknown'),

N('brown-house-the-reserve-hot-springs','W. C. Brown House (The Reserve at Hot Springs)','Hot Springs','ar','mansion','standing',34.48900,-93.05950,'exact','open','drive','','about 1890; remodeled 1919',
  'This began about 1890 as an ordinary Queen Anne house. In 1919 the lumberman W. C. Brown had it rebuilt as a columned mansion, and moved his family here from the mill town of Stamps, where malaria kept breaking out. The Browns kept it until the late 1980s, and it was restored and opened as an inn in 2021.',
  look='A white-columned frame house of 21 rooms on a four-and-a-half-acre lot, behind a low cut-stone wall. The front porch is two stories tall, held up at the corners by fluted Ionic columns in threes, under a clay tile roof; hardly a trace of the Queen Anne house shows. There are terraced gardens, a lily pond and a garage with servants\' rooms over it. The Register form of 1986 describes oak beams in the living room and French block-printed wallpaper in the dining room.',
  hook='A plain Victorian house hidden inside a lumber baron\'s columns.',
  accn='A working inn, The Reserve at Hot Springs, 2330 Central Avenue, near Oaklawn racetrack. It is for overnight guests and events; no page read offers tours. The front can be seen from Central Avenue.',
  links=[W('W. C. Brown House'), ['The Reserve at Hot Springs','https://thereserveathotsprings.com/'], ['Clio: W. C. Brown House','https://theclio.com/entry/190587'], NR('86002862','W. C. Brown House'), ['Register nomination: W. C. Brown House','https://npgallery.nps.gov/GetAsset/359b26b1-95a0-4aa9-9bb3-319a52d87e6e']],
  conf=None, brick='no', hours='?', arch='Witt, Seibert and Halsey', archw='Register form: remodeled in 1919 by Witt, Seibert and Halsey of Texarkana; the first architect is unknown'),

N('ahern-house-texarkana','Patrick J. Ahern House','Texarkana','ar','mansion','standing',33.42587,-94.03922,'exact','view','drive','','1905–1906',
  'Patrick Ahern came from Ireland in 1882 to join a boyhood friend in a dry goods store that grew into one of the biggest in Texarkana. He and his wife Mary drew the floor plan of this house themselves and had an architectural firm work it up. It is made of concrete block, chimneys and all. Wikipedia gives 1905 and the Register nomination 1906.',
  look='A big two-and-a-half-story house on a corner lot, with two-story columns on both street sides, concrete balustrades and a slate roof, all in concrete block. Wikipedia calls the columns Doric and the nomination Ionic. The upper balcony was closed in as a sleeping porch in 1918. The fireplace tiles inside were brought from Italy.',
  hook='A 1906 mansion made of concrete block, right down to the chimneys.',
  accn='At 403 Laurel Street. The sources part on who runs it: Wikipedia says descendants of the family own and operate it, while a local news report of 2022 has the Texarkana Museums System running it and holding ticketed events inside. No visiting hours were found, so ask the museums system before counting on going in. Both fronts can be seen from the street.',
  links=[W('Patrick J. Ahern House'), ['Register nomination (Arkansas): Patrick J. Ahern House','https://www.arkansasheritage.com/docs/default-source/national-registry/MI0041-pdf'], NR('04001508','Patrick J. Ahern House'), ['TXK Today: tea with history at the P. J. Ahern Home','https://txktoday.com/news/tea-with-history-at-the-p-j-ahern-home']],
  conf='mixed', brick='no', arch='Burdsal Company', archw='Register nomination: Burdsal Company, Architects, from a floor plan by Mr. and Mrs. Ahern'),

N('ellis-hall-hendrix-college-conway','Ellis Hall (the old President\'s House), Hendrix College','Conway','ar','house','standing',35.09826,-92.44248,'exact','view','drive','','1913',
  'Hendrix College had this house built for its president in 1913, to a design by Charles L. Thompson, who drew several other buildings on the campus. Presidents lived here until 1980. It now houses the religious studies and philosophy departments. The college\'s own campus guide dates it 1914.',
  look='A two-story house of dark red brick with a lot of white trim, two gables facing front with mock half-timbering in them, and a wide porch whose four columns carry a slatted roof with notched beam ends. The rafters show under the eaves, and there are French doors with sidelights at the entrance. A long brick walk leads up to it across the lawn. Interior not checked.',
  accn='A working building of Hendrix College, at the south edge of the campus; the inside is offices. Look from the campus walks and the street.',
  links=[W('Ellis Hall (Hendrix College)'), NR('82000816','President\'s House'), ['Register nomination: President\'s House, Hendrix College','https://npgallery.nps.gov/GetAsset/b2907620-f5a1-4da8-8e70-340195ceef42'], ['Hendrix College: campus map with building descriptions','https://www.hendrix.edu/uploadedFiles/About_Hendrix/Campus_map-directions/Campus_Map_with_Building_Descriptions.pdf']],
  conf='mixed', brick='yes', bcol='red', arch='Charles L. Thompson', archw='Register form: "designed by Charles L. Thompson in 1913"'),

N('van-lyell-house-hot-springs','Van Lyell House (Hamilton House)','Hot Springs','ar','mansion','standing',34.43828,-93.08383,'exact','ask','drive','','1931',
  'Van Lyell, who held the Coca-Cola franchise for Hot Springs, built this lake house in 1931, while Carpenter Dam was going up and Lake Hamilton was about to become its front yard. Later it was a fine-dining restaurant, which closed in September 2003. The owner at that time planned a bed and breakfast, and Wikipedia calls it one now.',
  look='A two-story house of buff brick in the Mediterranean manner, under red clay tile, on a private wooded peninsula of about three acres. The way in passes between two stone piers to a circular drive. Interior not checked.',
  hook='Coca-Cola money built a lake house before there was a lake.',
  accn='Private, at 130 Van Lyell Terrace, on its own peninsula in Lake Hamilton. Nothing read shows whether it still takes guests, and no page says that the house can be seen from the road, so ask first.',
  links=[W('Van Lyell House'), ['Register nomination (Arkansas): Van Lyell House','https://arkansasheritage.com/docs/default-source/national-registry/GA0717-pdf'], NR('04000504','Van Lyell House')],
  conf='mixed', brick='no', bcol='buff', arch='Granger McDaniel', archw='National Register record: architect Granger McDaniel'),

# ---- North Carolina
N('korners-folly-kernersville','Körner\'s Folly','Kernersville','nc','mansion','standing',36.11528,-80.07880,'exact','open','drive','','1880',
  'Jule Körner made his money painting Bull Durham tobacco bulls on buildings and barns up and down the East Coast. In 1880 he built this odd house in his home town, at first with rooms, stable and carriage house under one roof and a carriageway running through the middle. When he married he closed the carriageway in, and he used the 22 rooms to show off his decorating business. On the top floor he and his wife Polly Alice made a children\'s theater, Cupid\'s Park, which the museum calls the oldest private theater in America.',
  look='A tall square brick house, 48 feet to a side, under steep shingled cross gables. Inside are 15 fireplaces, cast plaster, carved woodwork and hand-laid tile, much of the first furniture, and the theater under the roof, still used for puppet shows. In the yard is the privy, a brick building made as a small copy of the house.',
  hook='A sign painter\'s fantasy house, with its own theater and a matching outhouse.',
  accn='Owned and run by the Körner\'s Folly Foundation. Self-guided visits start at the visitors center, 401 South Main Street. Adults $14, ages 6 to 18 $7, plus tax, on the page read in December 2026.',
  links=[W('Körner\'s Folly'), ['Körner\'s Folly: self-guided tours','https://kornersfolly.org/visit/public-self-guided-tours/'], NR('73001340','Körner\'s Folly')],
  conf=None, brick='?', hours='Tuesday to Saturday 10 a.m. to 4 p.m., Sunday noon to 4 p.m.; last entry 3 p.m.',
  arch='Jule Körner', archw='National Register record: architect Jule Körner'),

N('alexander-martin-smith-house-elkin','Alexander Martin Smith House','Elkin','nc','mansion','standing',36.24617,-80.84952,'site','view','drive','','1893–1897',
  'A house from the drawing board of George F. Barber of Knoxville, who sold designs by mail. NC Architects & Builders dates it 1897 and calls it one of the best kept of his designs and one of the grandest Queen Anne houses left in the state. Wikipedia has it built between 1893 and 1897. Smith\'s second wife died in 1897, and his sister moved to Elkin to help him.',
  look='The most ornate house in the Gwyn Avenue and Bridge Street historic district: the nomination describes turned, sawn, shingled and stuccoed decoration all over it. The street is lined with other old houses, 124 of the district\'s buildings counting toward the listing. Interior not checked.',
  hook='A mail-order architect\'s design that still has all its trimmings.',
  accn='A private home at 131 Gwyn Avenue; not open. Look from the sidewalk.',
  links=[W('Gwyn Avenue–Bridge Street Historic District'), ['NC Architects & Builders: Alexander Martin Smith House','https://ncarchitects.lib.ncsu.edu/buildings/B001309'], ['Register nomination: Gwyn Avenue-Bridge Street Historic District','https://files.nc.gov/ncdcr/nr/SR0667.pdf']],
  conf='mixed', brick='?', arch='George F. Barber', builder='T. A. Dean', archw='NC Architects & Builders: George F. Barber, and Barber and Kluttz, architects; T. A. Dean, builder'),

N('whalehead-club-corolla','Whalehead Club','Corolla','nc','mansion','standing',36.37336,-75.83232,'exact','open','drive','','1922–1925',
  'Edward Knight, heir to a sugar and railroad fortune, and his wife Marie-Louise built this winter house for duck season on what was then an all but empty stretch of the Outer Banks. Most of the materials were shipped down the coast. It was sold in 1936 for a sliver of its cost and got its present name in 1939. After that it was a Coast Guard station in the war, a summer school for boys and a test site for rocket fuel, then sat empty until Currituck County bought it in 1992 and restored it.',
  look='A yellow house of 21,000 square feet on the sound, under steep roofs of more than 10,000 hand-cut copper shingles with nine dormers a side. SAH Archipedia says there are brick walls up to 18 inches thick under the wood cladding, and steel beams. Inside are cork floors, Tiffany lamps with water lilies and mahogany doors. There is a boat basin beside it, and the county park round it runs along the sound.',
  hook='A copper-roofed duck-hunting palace that later tested rocket fuel.',
  accn='Owned by Currituck County, in Historic Corolla Park, 1100 Club Road. House tours $7 for ages 13 to 54, $5 for children 6 to 12, those 55 and over and active military, on the page read in December 2026; some holidays closed. There is a small lot just east of the house and more parking by the boat basin.',
  links=[W('Whalehead Club'), ['Visit Currituck: Whalehead tours and prices','https://visitcurrituck.com/whalehead-club-tours-pricing'], ['SAH Archipedia: Whalehead Club','https://sah-archipedia.org/node/80944'], NR('80002817','Whalehead Club')],
  conf=None, brick='?', hours='Monday to Friday 9 a.m. to 4 p.m.', th=[36.37303,-75.83141], thn='Small lot beside the house, Historic Corolla Park',
  arch='Edward C. Knight Jr.', archw='National Register record: architect Edward C. Knight Jr.; Wikipedia says he and his wife designed it'),

# ---- South Carolina
N('wilkins-house-greenville-sc','Wilkins House','Greenville','sc','mansion','standing',34.83048,-82.40590,'exact','view','drive','','1878',
  'The builder Jacob Cagle put up this Italianate house for the merchant William Wilkins and his wife Harriet; in 1898 it was called the finest home of any man in the north of the state. After she died in 1930 it was a funeral home until 1999. When a developer wanted the land for a nursing home, people in Greenville raised $720,000 and the house, about 750 tons of it, was moved a few blocks to Mills Avenue. Wikipedia dates the move September 6, 2014, and the state\'s Register page says 2015.',
  look='A two-story brick house in full Italianate dress on its new corner lot, with a slate roof, granite steps, and a porch with cast metal capitals and big cast iron urns. The brick was made locally and first coated with a Venetian red lime wash, with the corner stones painted to look like granite; the funeral home painted it white. The Register form describes a spiral walnut staircase and a glazed garden room inside.',
  hook='Greenville picked up a 750-ton mansion and moved it down the street.',
  accn='A private house at 105 Mills Avenue when the Register form was written in 2016; not open. Look from the sidewalk.',
  links=[W('Wilkins House (Greenville, South Carolina)'), ['South Carolina Historic Properties Record: Wilkins House','https://schpr.sc.gov/index.php/Detail/objects/S10817723081'], ['Register nomination: Wilkins House','https://npgallery.nps.gov/GetAsset/ec0760da-92a7-4b04-b775-0af975d1c931']],
  conf='mixed', brick='?', builder='Jacob W. Cagle', archw='Register form: architect unknown, built by Jacob W. Cagle'),

N('williams-mansion-charleston','Williams Mansion (Calhoun Mansion)','Charleston','sc','mansion','standing',32.77153,-79.93005,'exact','open','drive','','1875–1876',
  'George Walton Williams, a Charleston businessman, laid the cornerstone on April 26, 1875, and had about 24,000 square feet of house by the next year. A local paper called it the handsomest and most complete private residence in the South. His son-in-law Patrick Calhoun, a grandson of John C. Calhoun, inherited it in 1903, and it went by his name until 2020. It was a hotel for a time from 1914 and was restored from 1976 on.',
  look='An Italianate house of pressed brick in contrasting colors, with a columned portico, side porches and a tower on top. Inside are a hall 50 feet long, a ballroom 45 feet high, walnut and oak woodwork, Minton encaustic tile and gas chandeliers.',
  hook='Thirty main rooms, a 45-foot ballroom and a name it took back in 2020.',
  accn='Privately owned and shown by guided tour, 16 Meeting Street. A visitor guide lists tours every day from 11 a.m., but the mansion\'s own site would not open, so check the hours before you go.',
  links=[W('Williams Mansion'), ['Historic Charleston Foundation: 16 Meeting Street','https://hub.catalogit.app/historic-charleston-foundation/folder/entry/77d0b9f0-a9a1-11ed-8c90-cf0eba35457d'], ['Visit Historic Charleston: Williams Mansion','https://www.visit-historic-charleston.com/williams-mansion.html']],
  conf=None, brick='?', hours='?', arch='William P. Russell', builder='Devereux Brothers', archw='Historic Charleston Foundation: architect William P. Russell; Wikipedia: the Devereux Brothers were the contractors'),

N('wentworth-mansion-charleston','Wentworth Mansion (Francis Silas Rodgers Mansion)','Charleston','sc','mansion','standing',32.77985,-79.93990,'exact','open','drive','','1885–1887',
  'The cotton merchant and city councilman Francis Silas Rodgers was planning this house by 1881, and it was finished after the earthquake of 1886. He lived here until he died in 1911. The Scottish Rite Masons bought it in 1920 and added a hall for 600 members, since taken down; an insurance company used it as offices from 1940 to 1996. It is now a hotel.',
  look='A four-story house of Philadelphia red brick with stone lintels and corners, a mansard roof edged with cast iron, and a cupola on top. The hotel says Rodgers, who helped set up the city fire department, may have used it to watch for fires. It says too that the Tiffany stained glass is original, and that ceilings the insurance company hung for its air conditioning saved the old plaster above them.',
  hook='Office ceilings from the 1940s saved the plasterwork of a cotton king\'s mansion.',
  accn='A working hotel, 149 Wentworth Street, with a restaurant in the old carriage house. The climb to the cupola is described for hotel guests; whether others may look round was not checked. The outside is in full view from the street.',
  links=[W('Wentworth Mansion'), ['Wentworth Mansion: history and architecture','https://wentworthmansion.com/blog/wentworth-mansion-history-architecture/'], ['Historic Charleston Foundation: 149 Wentworth Street','https://hub.catalogit.app/historic-charleston-foundation/folder/entry/a8745b20-a9a1-11ed-8c90-cf0eba35457d']],
  conf=None, brick='yes', bcol='red', hours='?', arch='Daniel G. Wayne', archw='Historic Charleston Foundation: architect Daniel G. Wayne'),

N('boone-hall-plantation-mount-pleasant','Boone Hall Plantation','Mount Pleasant','sc','mansion','standing',32.85836,-79.82311,'exact','open','drive','','1790–1810 (brick cabins); house 1936',
  'A plantation on record since 1681 and still a farm. The brick cabins along its drive, of about 1790 to 1810, were built for the enslaved people who worked it. Under the Horlbeck brothers, who made it a brickyard, those workers were turning out 4 million handmade bricks a year by 1850, and much of old Charleston is built of them. The big house is far younger: Thomas Stone and his wife pulled down the old wooden one and had William Harmon Beers design this one in 1936.',
  look='A row of brick cabins that families lived in until the 1940s, a smokehouse, and a long avenue of live oaks. Wikipedia gives two dates for the oaks, 1743 and 1843. The Colonial Revival house at the end reuses material from the old farm buildings and salvaged brick from another brickyard. Look closely at the old bricks: the makers\' fingerprints can still be seen in many of them.',
  hook='The mansion is from 1936; the brick cabins beside the oaks are the real thing.',
  accn='Privately owned and open as a ticketed site, 1235 Long Point Road. Adults $30 on the page read in December 2026, with a guided tour of the first floor of the house and parking included. Closed Thanksgiving, December 25 and two festival Sundays, usually the last in January and the first in December.',
  links=[W('Boone Hall'), ['Boone Hall: questions and hours','https://boonehallplantation.com/boone-hall-plantationfrequently-asked-questions/'], NR('83002187','Slave Street, Smokehouse, and Allee, Boone Hall Plantation')],
  conf='mixed', brick='?', hours='Monday to Saturday 9 a.m. to 5 p.m., Sunday noon to 5 p.m.', arch='William Harmon Beers', archw='Wikipedia: Thomas Stone commissioned William Harmon Beers to design the house of 1936'),
]

PIN_NOTES={
 'hallehurst-pulaski':'The Register list coordinate fell in a pasture; moved 230 m southeast to the house with the circular drive in front, the garage behind and the barns and two silos to the north, which is how the Register form lays the farm out.',
 'ashlar-hall-memphis':'Wikipedia coordinate fell on the commercial building next door; moved 50 m east to the turreted house in its own grounds, which shows clearly.',
 'gilbert-mansion-nashville':'OpenStreetMap point for the law office at 1906 West End Avenue; the aerial shows it on the tile-roofed house with trees in front and a modern wing behind.',
 'cheekwood-nashville':'OpenStreetMap point for Cheekwood Mansion; the aerial shows it on the big house at the crest of the hill.',
 'graceland-memphis':'OpenStreetMap point for Graceland Mansion; the aerial shows it on the house at the head of the curving drive.',
 'hornibrook-house-little-rock':'OpenStreetMap point for The Empress of Little Rock; the aerial shows it on the many-gabled house on its corner lot.',
 'brown-house-the-reserve-hot-springs':'The address point fell by the road; moved 65 m west to the red tile roof of the main house, with the second tile roof behind it, where the Register form puts the garage.',
 'ahern-house-texarkana':'OpenStreetMap point for the P. J. Ahern Home; the aerial shows it on the big corner house.',
 'ellis-hall-hendrix-college-conway':'Wikipedia coordinate fell in trees; moved 30 m northwest to the red cross-gabled roof among the trees at the south edge of the campus.',
 'van-lyell-house-hot-springs':'Wikipedia coordinate fell on the drive; moved 80 m east to the red-tiled house near the tip of the peninsula, with the circular drive on its north side as the nomination describes.',
 'korners-folly-kernersville':'Wikipedia coordinate, moved 8 m onto the steep square roof beside South Main Street, which the aerial shows clearly.',
 'alexander-martin-smith-house-elkin':'The map address point for 131 Gwyn Avenue is estimated and falls between houses; the pin is on the house just north of it, the only one there with a round turret and a curved porch, which fits the Queen Anne description. The house number was not confirmed.',
 'whalehead-club-corolla':'The Register list coordinate fell in the sound; moved 145 m southeast to the long house with two rows of dormers between the pond and the drive, which shows clearly. The lot east of the house shows too.',
 'wilkins-house-greenville-sc':'OpenStreetMap point for the Wilkins House at 105 Mills Avenue, its place since the move; the aerial shows it on the corner house.',
 'williams-mansion-charleston':'OpenStreetMap point for the Williams Mansion; the aerial shows it on the large house with the green metal roof.',
 'wentworth-mansion-charleston':'Wikipedia coordinate; the aerial shows it on the big house at the corner, and OpenStreetMap agrees.',
 'boone-hall-plantation-mount-pleasant':'Wikipedia coordinate fell in the visitor parking; moved 135 m northwest to the house at the head of the front walk, where OpenStreetMap has it too.',
}
