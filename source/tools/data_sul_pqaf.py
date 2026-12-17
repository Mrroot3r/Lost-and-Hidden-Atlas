# Sullivan County, New York: National Register listings the Atlas did not yet have, in the towns round Monticello and
# Liberty (Parksville, Ferndale, White Sulphur Springs, Swan Lake), the Beaverkill country (Dundas Castle, the Rockland
# mill, Roscoe), the Upper Delaware (Cochecton, Hortonville, Narrowsburg) and Grahamsville, with the ruins of the Pines
# Hotel in South Fallsburg, a lead in LEADS.md.
# Read from Wikipedia, the National Register records, Abandoned Online, Radio Catskill, the Forward, Manor Ink, the
# Anu Museum's synagogue gallery, the Cornell Chronicle and Poughkeepsie Friends Meeting's page.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'sul_pqaf','label':'Sullivan County, New York','added':'2026-12-17 18:15'}

PLACES=[
N('pines-hotel-ruins-south-fallsburg','Pines Hotel ruins','South Fallsburg, Town of Fallsburg','cat','hotel','ruins',41.72274,-74.62557,'site','view','drive','hotels,burned','by 1922–1998',
  'One of the big Borscht Belt resorts. It began as the Daisy View Hotel (advertised in 1922), was the Moneka Lodge by 1931, and became the Pines Hotel in 1946 when Harry Cohen and May Schweid bought it; they added a recreation building, pools, the 1,300-seat Persian Room nightclub (1962), guest wings named the Savoy, Hampshire and Regency, a golf course, an ice rink and a ski chalet with the first double chair lift in the southern Catskills (by 1965). The kitchen and dining room collapsed in January 1996 and the hotel closed for good late in 1998. Fires followed: staff buildings and the ski chalet in 2003 and 2007, two suspicious fires in June 2023, and on October 29, 2024 a fire that destroyed the Regency and Savoy buildings.',
  look='What is left on the 96 acres is what the fires and the town\'s 2008 demolition order spared: Abandoned Online (updated December 2026) calls it partly demolished, and its photographs of 2017 to 2020, taken before the 2024 fire, show guest wings, the pool and the theatre floor. No source read says which buildings stand now; the state\'s leaf-off aerial shows large burned, roofless buildings and debris fields across the site. Interior not checked; the buildings are fire-damaged and unsafe.',
  hook='The Pines had its own ski lift and a 1,300-seat nightclub; now it burns a little more every summer.',
  accn='Closed private property, abandoned since 1998; ownership was disputed in 2008 and no later source read names the owner. The resort was reached by Laurel Avenue in South Fallsburg. Look only from the public road; do not go onto the grounds, which have burned repeatedly and are unsafe.',
  links=[['Abandoned Online: The Pines','https://abandonedonline.net/location/the-pines'], ['Radio Catskill: Fire engulfs historic Pines Hotel in Fallsburg (October 30, 2024)','https://radiocatskill.org/fire-engulfs-historic-pines-hotel-in-fallsburg/']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('dundas-castle-roscoe','Dundas Castle (Craig-e-Clair)','Roscoe, Town of Rockland','cat','landmark','standing',41.96778,-74.86478,'exact','ask','drive','','1910–1924',
  'In the late 1880s the New York architect Bradford Gilbert built a summer retreat, Beaverkill Lodge, on nearly 1,000 acres here; his wife named the spot Craig-e-Clair. Ralph Wurts-Dundas, a grandson of one of the three brothers who built the Delaware & Hudson Canal, bought it in 1907 and had the lodge swallowed inside a 36-room Gothic and Elizabethan Revival castle, built between 1910 and 1924 (Wikipedia; Abandoned Online says work began in the early years of the First World War and stopped in 1924) with English slate, French iron gates, Italian marble and stone from the Beaverkill. Dundas died in 1921 and it was never finished or lived in; his daughter Muriel sold it in 1949 to the Prince Hall Grand Lodge of Masons, whose youth summer camp, Camp Eureka, is the main use of the land today.',
  look='A big grey stone castle with towers and slate roofs on the hillside above the Beaverkill valley. Wikipedia says the reception room fireplace was gold-leafed and valued at over $5,000 in 1910; Abandoned Online calls it an abandoned retreat. A 2005 conservation easement held by the Open Space Institute covers the 929 acres of the camp and the castle and protects the buildings. Interior not checked.',
  hook='A Gilded Age castle that was never moved into, inside a Masonic summer camp.',
  accn='Private land of the Prince Hall Masons\' Camp Eureka, off Berry Brook Road north of Roscoe. No public tours were found; whether the castle can be seen from the public road was not checked. Do not enter the camp without the owners\' permission.',
  links=[W('Dundas Castle (Roscoe, New York)'), NR('01000245','Dundas Castle'), ['Abandoned Online: Dundas Castle','https://abandonedonline.net/location/dundas-castle/']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),

N('rockland-mill-complex-roscoe','Rockland Mill Complex','Rockland, Town of Rockland','cat','industry','standing',41.94889,-74.91444,'area','view','drive','','about 1850–1900',
  'A small water-powered mill settlement at the hamlet of Rockland, just west of Roscoe. Its grist mill dates from about 1850, with a tenant house of the same time, the proprietor\'s house of 1867 and an ice house built between 1867 and 1900. It was listed on the National Register in 1984 as a district of four buildings and three structures.',
  look='Wikipedia, from the 1984 Register nomination, says the grist mill keeps much of its original machinery, and that the power canal, the mill pond and the tailrace with stone retaining walls remain. The present state and use of the mill were not checked; interior not checked.',
  hook='A Catskill grist mill that kept its machinery, with its canal and tailrace still walled in stone.',
  accn='On Palen Place in Rockland. Owner not checked: treat the buildings as private and look from the road.',
  links=[W('Rockland Mill Complex'), NR('84003062','Rockland Mill Complex')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('roscoe-presbyterian-church','Roscoe Presbyterian Church and Westfield Flats Cemetery','Roscoe, Town of Rockland','cat','worship','standing',41.93222,-74.91306,'area','view','drive','cemeteries','about 1884',
  'Westfield Flats was the old name of Roscoe; its burying ground has about 200 graves, the earliest from the first decade of the 1800s. The Presbyterian church beside it was built about 1884, and was spared in 1916 when a fire destroyed 23 buildings in the village centre.',
  look='A plain wood-frame church three bays wide and three deep with a large cross-gabled wing at the back and a narrow tower in the middle of the front, topped by a spire; the cemetery is on the same ground. Interior not checked.',
  hook='',
  accn='On Old Route 17 in Roscoe. Look from the road and walk the cemetery quietly; service times were not checked.',
  links=[W('Roscoe Presbyterian Church and Westfield Flats Cemetery'), NR('01000574','Roscoe Presbyterian Church and Westfield Flats Cemetery')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('tefereth-israel-synagogue-parksville','Tefereth Israel Anshei Parksville Synagogue (Parksville Arts Center)','Parksville, Town of Liberty','cat','worship','standing',41.85778,-74.7625,'area','view','drive','','1907 or 1930',
  'One of the small Catskill synagogues built for the Jewish farm and boarding-house families and summer people of Sullivan County. Wikipedia and the Register record give 1907, from a 1907 painting in the Parksville post office said to show it; Lois Weinstein, who owned it, concluded it was built in 1930. Its last event was a wedding in 2007; Adrian and Todd Perlmutter bought it and in 2021 announced it would become the Parksville Arts Center.',
  look='A 1-1/2-story wood-frame building on a deep stone basement, built into a hillside, with a gable roof and a small hipped-roof entrance portico. Manor Ink (2021) says the interior has been kept, with an oak floor under the carpet and old ceramic tiles above a dropped ceiling. Whether the arts center has opened was not checked.',
  hook='',
  accn='At 2 Main Street, Parksville (Wikipedia). Privately owned; look from the street. No opening hours were found.',
  links=[W('Tefereth Israel Anshei Parksville Synagogue'), NR('99000990','Tefereth Israel Anshei Parksville Synagogue'), ['Manor Ink: Temple to be repurposed as Parksville Arts Center (December 2021)','https://manor-ink.org/december-2021-story-3']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),

N('first-methodist-church-parksville','First Methodist Episcopal Church of Parksville','Parksville, Town of Liberty','cat','worship','standing',41.85583,-74.75889,'area','view','drive','cemeteries','1898',
  'Parksville\'s Methodist church, now Parksville United Methodist Church, was built in 1898. The village cemetery is on the same property.',
  look='A small L-shaped wood-frame church with clapboard siding and an entrance tower with a small spire. Interior not checked.',
  hook='',
  accn='At 10 Short Avenue, Parksville. Look from the street; service times were not checked.',
  links=[W('First Methodist Episcopal Church of Parksville'), NR('01000575','First Methodist Episcopal Church of Parksville')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('white-sulphur-springs-synagogue','Jewish Community Center of White Sulphur Springs (former synagogue)','White Sulphur Springs, Town of Liberty','cat','worship','standing',41.79889,-74.83111,'area','view','drive','','1934',
  'Built in 1934 for the Jewish families who came up from the city to summer in White Sulphur Springs. By 2005 it had been out of use for years; the auctioneers Peter and Don Nocerino bought it at a tax sale, gave its books and scrolls to a nearby synagogue, and put the building up for auction on eBay, which the Forward reported as the sale of a whole synagogue online. Its later fate was not found.',
  look='A one-story frame building built into a hillside, three bays by five, clad in asbestos-cement tiles, with a stepped, pedimented parapet on the front that rises above the roof. The Forward (2005) mentions stained-glass windows and the original brass fixtures. Present state and owner not checked.',
  hook='The synagogue that was sold on eBay.',
  accn='On Briscoe Road, White Sulphur Springs. Privately owned; look from the road.',
  links=[W('Jewish Community Center of White Sulphur Springs'), NR('99000991','Jewish Community Center of White Sulphur Springs'), ['The Forward: 1930s Synagogue Going Once, Going Twice (December 30, 2005)','https://forward.com/israel/1839/1930s-synagogue-going-once-going-twice/']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('bikur-cholim-shul-swan-lake','Bikur Cholim B\'nai Israel Synagogue (the Little Blue Shul)','Swan Lake, Town of Liberty','cat','worship','standing',41.715,-74.79972,'area','view','drive','','1926',
  'Built in 1926 in the country south of Swan Lake to serve nearby Jewish farming families and the summer visitors of the Borscht Belt. The Anu Museum counts it among the 15 of Sullivan County\'s 20 synagogues of 1900 to the Second World War that still stand. The founder\'s descendants keep it up, and it is used three days a year, for the High Holiday services of Rosh Hashanah and Yom Kippur.',
  look='A small wood-frame building finished in stucco, which the Anu Museum likens to the Art Deco synagogues of Hungary; Wikipedia calls it 1-1/2 stories, the museum two. Interior not checked.',
  hook='A country shul that opens three days a year.',
  accn='On the Old White Lake Turnpike at Route 55, about 2 miles south of Swan Lake. Privately kept by the founding family; look from the road. Open only for High Holiday services.',
  links=[W('Bikur Cholim B\'nai Israel Synagogue'), NR('98001619','Bikur Cholim B\'nai Israel Synagogue'), ['Anu Museum, Synagogues 360: Bikur Cholim B\'nai Israel','https://synagogues-360.anumuseum.org.il/gallery/bikur-cholim-bnai-israel/']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('chevro-ahavath-zion-synagogue-monticello','Chevro Ahavath Zion Synagogue','Monticello, Town of Thompson','cat','worship','standing',41.61167,-74.67722,'area','view','drive','','1952',
  'The congregation was founded in 1951 and its synagogue was finished in 1952, said to stand on the foundation of a synagogue of 1933 that burned. It is now a former synagogue.',
  look='A small two-story brick building three bays wide and three deep, on a concrete foundation, with a gable roof. Interior not checked.',
  hook='',
  accn='On Cold Spring Road, south of Monticello. Privately owned; look from the road.',
  links=[W('Chevro Ahavath Zion Synagogue'), NR('98001621','Chevro Ahavath Zion Synagogue')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Sam Greenburg', archw='National Register record (architect Greenburg, Sam) and Wikipedia'),

N('shelburne-playhouse-ferndale','Shelburne Playhouse','Ferndale, Town of Liberty','cat','hotel','standing',41.77722,-74.74028,'area','view','drive','hotels','1922 or late 1930s',
  'The social hall of the Shelburne Hotel, a small resort that catered mainly to Jewish vacationers from New York City, with shuffleboard, ping pong, mahjong, dancing and a cocktail orchestra. Wikipedia says the hall was built in 1922 with the resort; the Cornell Chronicle (2005) says the hotel was built in 1922 and the playhouse in the late 1930s. The hotel burned in 1965 and the hall stood empty; Maurice Gerry and Allan Bérubé bought it, had it listed in 2004 and in April 2005 about 40 Cornell preservation students and graduates cleaned and repaired it.',
  look='A long wood-frame hall, 95 by 35 feet, finished in stucco with applied wooden battens in the Tudor Revival style, with a lower entrance pavilion; inside, a seating area and dance floor, wood walls and a stage. Its present use was not checked.',
  hook='The last of the Shelburne Hotel: its Borscht Belt dance hall.',
  accn='On Upper Ferndale Road. Privately owned; look from the road.',
  links=[W('Shelburne Playhouse'), NR('04000284','Shelburne Playhouse'), ['Cornell Chronicle: Preservation students revive historic Catskill theater (April 27, 2005)','https://news.cornell.edu/node/281488']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours=''),

N('manions-general-store-ferndale','Manion\'s General Store','Ferndale, Town of Liberty','cat','civic','standing',41.77391,-74.73908,'site','view','drive','','before 1908',
  'Ferndale\'s general store and post office, built before 1908 (the Register record gives 1915 as its significant year). The store ran into the 1970s and the post office into the 1980s.',
  look='A large frame building two and a half stories tall, five bays wide and three deep, with a gable roof and deep overhanging eaves, built into a hillside on a stone foundation. Interior not checked.',
  hook='',
  accn='At 52 Ferndale Road. Privately owned; look from the road.',
  links=[W('Manion\'s General Store'), NR('04000285','Manion\'s General Store')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('valleau-tavern-cochecton','Valleau Tavern','Cochecton','cat','hotel','standing',41.71028,-75.05444,'area','view','drive','','1829',
  'A tavern built in 1829 at Cochecton, on the road along the Upper Delaware. It is one of the Register\'s Upper Delaware Valley group of buildings listed together in 1992.',
  look='A three-story Federal-period building of post-and-beam construction, clad in clapboards, with a gable roof and a one-story hipped-roof porch. Present use and interior not checked.',
  hook='',
  accn='At the junction of County Road 114 and Route 97. Privately owned; look from the road.',
  links=[W('Valleau Tavern'), NR('92001599','Valleau Tavern')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),

N('reillys-store-cochecton','Reilly\'s Store and the Castoria barn','Cochecton','cat','civic','standing',41.70833,-75.0625,'area','view','drive','','about 1860',
  'A general store of about 1860, with the store below and living rooms above. J. W. Dermody and later Frank P. and Katherine Reilly owned it through the 1900s, and the store ran until Frank Reilly died in 1957. Bob and Mary Ann White restored it in the early 1990s and ran Reilly\'s Ice Cream Parlor and Museum there from 1994 to September 5, 2000, with a model train circling the ceiling.',
  look='A two-story, gable-fronted wooden building, three bays by six, of post-and-beam construction. Behind it stands a barn painted with an advertisement for Fletcher\'s Castoria, a children\'s laxative, put there for passengers on the railroad that ran right behind the store. Present use not checked.',
  hook='A barn that still sells Fletcher\'s Castoria to trains that no longer stop.',
  accn='At 79 County Road 114, west of Route 97. Privately owned; look from the road.',
  links=[W('Reilly\'s Store'), NR('92001594','Reilly\'s Store')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  arch='Ellery Calkins', archw='Wikipedia\'s infobox, from the National Register database (architect or builder Calkins, Ellery)'),

N('german-presbyterian-church-hortonville','German Presbyterian Church and Hortonville Cemetery','Hortonville, Town of Delaware','cat','worship','standing',41.7725,-75.02833,'site','view','drive','cemeteries','about 1860',
  'The church of Hortonville\'s German Presbyterians, now Hortonville Presbyterian Church, built about 1860. Its cemetery, about a quarter mile from the church, holds about 100 stones and the stone foundation of the congregation\'s first meeting house.',
  look='A one-story rectangular frame church, 27 by 41 feet, with a steep gable roof and a two-stage tower with a small spire. The map pin is on the cemetery, which holds the old meeting house\'s foundation; the church is about a quarter mile away and its exact spot was not checked. Interior not checked.',
  hook='',
  accn='At County Roads 121 and 131 in Hortonville. Look from the road; service times were not checked.',
  links=[W('German Presbyterian Church and Hortonville Cemetery'), NR('02001712','German Presbyterian Church and Hortonville Cemetery')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  arch='John Robisch', archw='National Register record (architect Robisch, John)'),

N('narrowsburg-methodist-church','Narrowsburg Methodist Church','Narrowsburg, Town of Tusten','cat','worship','standing',41.60519,-75.06223,'exact','view','drive','','1856',
  'A frame Greek Revival meeting house built in 1856, moved to its present place on Lake Street in 1879 and altered about 1930. It is now Narrowsburg\'s United Methodist Church.',
  look='A rectangular church with a pedimented front and an open belfry decorated with finials. Interior not checked.',
  hook='',
  accn='On Lake Street, Narrowsburg. Look from the street; service times were not checked.',
  links=[W('Narrowsburg Methodist Church'), NR('00000053','Narrowsburg Methodist Church')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  arch='William Kohler; W. J. Long', archw='Wikipedia\'s infobox, from the National Register database (architect or builder Kohler, William; Long, W.J.)'),

N('greenfield-meeting-house-grahamsville','Greenfield Preparative Meeting House (Catskill Meeting House)','Grahamsville, Town of Neversink','cat','worship','standing',41.85452,-74.55491,'site','view','drive','','1838–1839',
  'A Quaker meeting house built in 1838 and 1839 for the Friends of the Greenfield and Neversink country. Poughkeepsie Friends Meeting wrote in 2026 that the Catskill Meeting is down to two aging members, who keep the meeting house open for worship in the warmer months; in winter it is locked and shuttered and they meet in a home.',
  look='A one-story wood-frame meeting house, six bays by two, about 19 by 39 feet, sided in cedar clapboards with a gable roof and an attached privy. Interior not checked.',
  hook='',
  accn='On Route 55 at Denman Mountain Road, near Grahamsville. Look from the road. Worship is held there in the warmer months only; no day or time was found.',
  links=[W('Greenfield Preparative Meeting House'), ['Poughkeepsie Friends Meeting: Catskill Meeting','https://www.poughkeepsiequakers.org/blog/4mn8nvmi15xxzqxju834wj8julh1mn']],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours=''),
]

PIN_NOTES={
  'pines-hotel-ruins-south-fallsburg':'OpenStreetMap puts the Pines Resort among houses 500 m north; the aerial shows a large resort complex east of Laurel Avenue, with burned, roofless buildings, debris fields and a pool, two long rows of guest bungalows to the west, and the pin is on the largest burned building.',
  'dundas-castle-roscoe':'Wikipedia article\'s coordinate; the aerial shows a large dark-roofed stone building with wings on it, on land mapped as Prince Hall Temple Associates.',
  'rockland-mill-complex-roscoe':'Wikipedia\'s coordinate, near Palen Place; the aerial shows trees beside the Beaverkill west of the hamlet and no mill building could be picked out, so the pin is an area.',
  'roscoe-presbyterian-church':'Wikipedia\'s coordinate from the Register list; it falls in the village centre among buildings and parking, and the church could not be picked out, so the pin is an area.',
  'tefereth-israel-synagogue-parksville':'Wikipedia\'s coordinate from the Register list; it falls in woods west of the houses along the old road, so the pin is an area.',
  'first-methodist-church-parksville':'Wikipedia\'s coordinate, beside Short Avenue among small buildings; the church could not be picked out, so the pin is an area.',
  'white-sulphur-springs-synagogue':'Wikipedia\'s coordinate from the Register list; it falls at the edge of woods west of the hamlet\'s crossroads, with only a small building nearby, so the pin is an area.',
  'bikur-cholim-shul-swan-lake':'Wikipedia\'s coordinate from the Register list; it falls on the junction of Route 55 and a side road with small buildings to the east, so the pin is an area.',
  'chevro-ahavath-zion-synagogue-monticello':'Wikipedia article\'s coordinate; it falls on the road among scattered houses, so the pin is an area.',
  'shelburne-playhouse-ferndale':'Wikipedia article\'s coordinate; it falls on a clump of evergreens in a field east of Upper Ferndale Road, so the pin is an area.',
  'manions-general-store-ferndale':'Moved 30 m from Wikipedia\'s coordinate onto the large red-roofed building at the bend of Ferndale Road, the nearest big building (not confirmed by a source).',
  'valleau-tavern-cochecton':'Wikipedia\'s coordinate, between Route 97 and the road branching southeast from it, with a few buildings near; the tavern could not be told from them, so the pin is an area.',
  'reillys-store-cochecton':'Wikipedia\'s coordinate, beside the railroad west of a row of buildings; the store could not be told from them, so the pin is an area.',
  'german-presbyterian-church-hortonville':'Wikipedia\'s coordinate from the Register list; the aerial shows it on a hillside cemetery with rows of stones, so the pin marks the cemetery; the church was not found on the aerial.',
  'narrowsburg-methodist-church':'OpenStreetMap\'s point for the United Methodist Church on Lake Street; the aerial shows a church-sized building under it.',
  'greenfield-meeting-house-grahamsville':'Moved 40 m from Wikipedia\'s coordinate onto the small red-roofed building beside Route 55 at a road fork, the only building of that size there (not confirmed by a source).',
}
