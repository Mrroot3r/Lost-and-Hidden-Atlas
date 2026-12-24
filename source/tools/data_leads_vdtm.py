# December 24, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: Tunnel Mill near Spring Valley, Minnesota; the Red Cloud Opera House, Nebraska;
# the octagonal barn of the Imbrie Farm, Hillsboro, Oregon; Sts. Peter and Paul Church, St. Paul Island, Alaska.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_vdtm','label':'Leads settled: a mill fed by a tunnel, Willa Cather\'s opera house, an eight-sided barn and a church in the Bering Sea','added':'2026-12-24 06:16'}

PLACES=[
N('tunnel-mill-spring-valley-mn','Tunnel Mill (J. A. Stout Mill)','Spring Valley','mn','industry','standing',43.761811,-92.380018,'area','ask','drive','','1869–1871; 1881',
  "Bear Creek swings round a limestone bluff here in a horseshoe three-quarters of a mile long. Instead of building a dam and a mill pond, the millwright J. A. Stout had a tunnel blasted under the bluff, cutting off the bend and giving a fall of about 25 feet to drive his mill. The Register form says four men took most of a year and three tons of powder over a tunnel about six feet square and six hundred feet long, and calls it the only mill in the state powered that way; a local history of 2015 says the work began in 1869, took two years and ran about 640 feet. The mill was finished in 1871, a sorghum mill was added in 1881, and it ground until the 1930s. The form calls it the last survivor of more than fifty mills built in the northwest corner of Fillmore County.",
  look="A tall timber-frame mill with clapboard siding on a base of local limestone, with twin round windows under the gable and deep eaves (the form calls the touches Italianate). In 1975 the form found it empty and decaying, with most belts and pulleys inside and the tunnel dry. The 2015 history says the roof had fallen in and was replaced, new floors were laid, and the mill is now restored and used for craft workshops, with an old millstone half buried outside.",
  hook='A miller who could not dam the creek blasted a tunnel under the hill instead.',
  accn="Privately owned; 28036 County Highway 1, about five miles north of Spring Valley. The owners hold craft workshops there (blacksmithing, iron smelting, quilting) through the summer, the mill's own history page says; at other times look from the county highway and ask before going onto the property.",
  links=[L('National Register record: Tunnel Mill (75000978)','https://npgallery.nps.gov/AssetDetail/NRIS/75000978'),L('National Register nomination form, 1975','https://npgallery.nps.gov/GetAsset/3845401d-e0c4-4201-87ef-1389a1c71191'),L('Tunnel Mill: a history written in 2015','https://tunnelmillcrafts.com/millhistory.htm')],
  conf='mixed',brick='no',bcol='none',arch='J. A. Stout',archw='The Register record and form name J. A. Stout as builder and architect'),

N('red-cloud-opera-house-ne','Red Cloud Opera House','Red Cloud','ne','theatre','standing',40.08916,-98.51969,'site','open','walk','','1885',
  "The opera house of 1885 was where the young Willa Cather saw touring companies come in on the railroad: she saw The Bohemian Girl here in 1888 played by the Andrews Opera Company, and gave her high school graduation speech on its stage in 1890. Opera houses like it figure in The Song of the Lark, My Ántonia and Lucy Gayheart. It closed as a theatre in 1919 and spent its dark years as apartments, storage and offices, owned by the Morhart family, who gave it to the Willa Cather Pioneer Memorial in 1991. A restoration costing $1.7 million, paid for by more than 600 donors, reopened it in 2003; the National Register lists it for its place in Cather's life.",
  look="A two-storey red-brick front on the main street, with tall arched windows and a small pediment, as a photograph of 2010 shows. The auditorium upstairs is restored close to its 1885 state: the old hardwood floor and stage-front panelling, with copies of the square tin ceiling panels and gas-style lamps. Next door the Moon Block of 1887, restored in 2014 to 2016, holds the Willa Cather Foundation's museum, archive and bookstore.",
  hook="Where Willa Cather watched the touring operas and gave her graduation speech.",
  accn="Owned by the Willa Cather Foundation, 413 North Webster Street on the main street; it holds performances and events, and the foundation's centre next door in the Moon Block is open to visitors. Its opening hours were not read, so check with the foundation before going. Street parking.",
  links=[L('National Register record: Opera House, Red Cloud (82004925)','https://npgallery.nps.gov/AssetDetail/NRIS/82004925'),L('Willa Cather Archive: the restored Opera House unveiled (2003)','https://cather.unl.edu/scholarship/mowerstree/wtr03/mt.wtr03.03'),L('Hear Nebraska: The Opera House, Red Cloud\'s window to the world','https://hearnebraska.org/?p=54496'),L('National Park Service: new facilities for the Cather and Wilder sites','https://www.nps.gov/articles/new-facilities-for-the-cather-and-wilder-sites.htm'),L('Willa Cather Foundation: Red Cloud Opera House','https://willacather.org/visit/red-cloud-opera-house')],
  brick='yes',bcol='red',hours='?'),

N('imbrie-farm-octagonal-barn-hillsboro','Imbrie Farm octagonal barn and house (Cornelius Pass Roadhouse)','Hillsboro','or','barn','standing',45.54948,-122.90131,'site','open','drive','','1850s granary; house 1866–1869; barn about 1900',
  "Robert Imbrie, whose family came to Oregon in the 1840s, built a granary here in the mid-1850s and then, beginning in 1866, spent three years on a three-storey Italian Villa house the family called the Gables. His son Frank turned the place into a dairy and added an eight-sided barn around 1900. The Imbries farmed it for more than a century, until 1962, and it was listed on the National Register in 1977. Since 1986 the farmstead has been McMenamins' Cornelius Pass Roadhouse: the company restored the old buildings and later bought them.",
  look="The octagonal barn stands among the trees and orchard, used for events; the Italianate house of 1866 has Victorian-era furnishings and is used for large events; the old granary holds a distillery. Imbrie Hall, the big pub nearby, was built in 2001 and is not old.",
  hook='An eight-sided dairy barn of about 1900, now a brewpub\'s party hall.',
  accn="Owned by McMenamins and run as the Cornelius Pass Roadhouse, 4045 NW Cornelius Pass Road, just south of US 26. The pubs are open to the public, and the barn is hired out for events; the opening hours were not read. Large parking lots on the grounds.",
  links=[W('Imbrie Farm'),L('McMenamins: Cornelius Pass Roadhouse','https://www.mcmenamins.com/cornelius-pass-roadhouse')],
  brick='?',hours='?'),

N('sts-peter-and-paul-church-st-paul-island','Sts. Peter and Paul Church','St. Paul, Pribilof Islands','ak','worship','standing',57.12084,-170.28093,'site','view','boat','','1907',
  "Legend says the first Russian sailors to land on St. Paul Island, in 1779, built a small chapel. A church of 1819 on the island's highest hill, with a red roof marked with white crosses, followed, and the present church was built in 1907, paid for by the Alaska Commercial Company and the sealers themselves. As built it was, the Register form says, one of the most ambitious small churches of the Byzantine tradition in Alaska, with a cupola and onion domes over the main room and the altar. The great wind storms of the Bering Sea kept damaging the domes, and they were replaced over time by plain gables.",
  look="A plain gabled church with a clock tower at the west end, then the only tower, with the high cross rising from it; a photograph of 2016 shows white clapboard walls and a small onion dome on the tower once more. The front entrance was later enclosed in a Greek Revival manner, with a pediment and square columns, and the window pediments were flattened, so that the form says it now looks rather like a New England meeting house. The main room is 33 by 26 and a half feet. Interior not checked.",
  hook='The Bering Sea gales took its onion domes; the church stayed.',
  accn="An Orthodox church in the village of St. Paul, on Church Street, on an island in the Bering Sea reached by air. People live here: see the church from the street, and arrange travel and lodging before going. No page of the parish was read for its services.",
  links=[L('National Register record: Sts. Peter and Paul Church (80000744)','https://npgallery.nps.gov/AssetDetail/NRIS/80000744'),L('National Register nomination: Russian Orthodox church buildings and sites in Alaska','https://npgallery.nps.gov/GetAsset/c4e9de48-8197-41b2-8bb4-718839fb300c')],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'tunnel-mill-spring-valley-mn':'The Register list point, beside small buildings on the creek bend below County Highway 1; the aerial is under trees and which roof is the mill could not be told, so the pin marks the area. The address point for 28036 County Highway 1 is about 100 m to the south-east.',
 'red-cloud-opera-house-ne':'Address point for 413 North Webster Street; on the aerial it falls on a two-part flat-roofed block on the west side of the main street, so the pin marks the site.',
 'imbrie-farm-octagonal-barn-hillsboro':'The Wikipedia point, moved 4 m onto a many-sided pyramid roof seen on the aerial among the trees; a cross-gabled roof about 75 m to the south-east looks like the house. Which is which was judged from the roof shapes only, so the pin marks the site.',
 'sts-peter-and-paul-church-st-paul-island':'OpenStreetMap maps a Russian Orthodox church building here on Church Street, 6 m from the point the lead gave.',
}
