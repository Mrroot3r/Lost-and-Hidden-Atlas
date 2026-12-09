# December 9, 2026: places from the leads queue (a scheduled leads session). Each began as a lead: a row in the leads
# list, an earlier session's note or a name in a video; the lead is a tip only. Every fact below comes from the sources
# linked on each place: the National Register record and nomination, Wikipedia and the Historical Marker Database (the
# Donnelly House); Wikipedia, the Connecticut nomination of 2020 and WSHU (the New Haven Armory); McGill University's
# bicentennial page and its library's own pages (the Macdonald-Stewart Library Building); Wikipedia, the Maryland
# Historical Trust's Register summary, the National Park Service's page and Visit Dorchester (Hughes A.M.E. Chapel).
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_ezxt','label':'Leads settled December 9, 2026','added':'2026-12-09 08:50'}

PLACES=[
N('donnelly-house-mount-dora','Donnelly House (Mount Dora Lodge No. 238)','Mount Dora','fl','landmark','standing',28.80102,-81.64504,'exact','view','walk','','1893–present',
  "John P. Donnelly, who came to Mount Dora from Pittsburgh in 1879 and married the landholder Annie Stone in 1881, built this Queen Anne house in 1893; between them their land became most of the town. He was the city's first mayor in 1910, and in 1924 sold the city the park beside the house, named for his wife. Mount Dora's Masonic lodge, No. 238, F.&A.M., owns the house and was its owner when it was listed on the National Register in 1975.",
  look="A tall wooden house with a steep hipped roof, many gables, porches and balconies, and a six-sided turret at the southeast corner. The trim is large, carved and turned in the Eastlake manner: spindles, brackets, bargeboards, knobs and pendants, with arches from pointed to ogee. A wide veranda with thick spindle posts wraps two sides. The 1975 nomination found the roof cresting original and the inside little changed, with some windows bordered in coloured glass; it says the house may have been designed by George F. Barber of Knoxville, without proof. Interior not checked since; a 2023 magazine article says a private ghost-tour business runs tours inside.",
  hook='A gingerbread house built by the man who made the town, owned by the Masons for half a century.',
  accn="Owned by Mount Dora Lodge No. 238, F.&A.M., at 535 North Donnelly Street, beside the city's Donnelly Park. Look from the street or the park. Tours inside are sold by a private ghost-tour business (Lake & Sumter Style, 2023); their times were not checked. Street parking downtown.",
  links=[W('Donnelly House (Mount Dora, Florida)'),
         L('National Register record 75000560','https://npgallery.nps.gov/AssetDetail/NRIS/75000560'),
         L('National Register nomination (1974)','https://npgallery.nps.gov/GetAsset/b9a5d338-3817-43d7-b5a4-78737ba59bde'),
         L('Historical Marker Database: John P. Donnelly House','https://www.hmdb.org/m.asp?m=72779'),
         L('Lake & Sumter Style (2023): Lake County has a spooky side','https://lakeandsumterstyle.com/lake-county-has-a-spooky-side-you-may-want-to-explore/')],
  conf='',brick='no',th=None,thn=None,hours=''),
N('new-haven-armory-goffe-street','New Haven Armory (Goffe Street Armory)','New Haven','ctsw','fort','standing',41.3187,-72.9391,'site','view','walk','','1928–present',
  "Built in 1928 to 1930 to replace the condemned castle-style armory of 1882 on Meadow Street, for the Connecticut National Guard's 102nd Regiment and the Second Company Governor's Foot Guard, the colonial-era ceremonial guard of New Haven, which had a wing of its own with a lounge and ballroom. It was dedicated in September 1930. It also served the city as a hall for auto, dog and boat shows, conventions, balls and concerts, and in 1970 was the staging ground for the Guard during the Black Panther trial protests. The units moved to Branford in 2009 and the state gave the building to the city; it was listed on the National Register in 2021, and in January 2026 the state put $6.75 million toward restoring and reopening it.",
  look="A long, fortress-like Romanesque Revival block of mottled red brick laid in Flemish bond, with basket-weave brick over the entrances, blind arcades under a moulded cornice, narrow round-arched windows and a four-storey entry tower lettered \"State Armory\". The Foot Guard wing reaches about 75 feet west along Hudson Street. Behind the head house is a vaulted drill hall of about 30,000 square feet under steel trusses. The Foot Guard's murals, light fixtures and panelling were taken to Yale, a veterans' museum and the Branford armory about 2010. Closed; interior not open.",
  hook="The Governor's Foot Guard had its own wing and ballroom here; now the city wants it back in use.",
  accn="Owned by the City of New Haven, at 270–290 Goffe Street between Hudson and Ashmun streets, opposite Bowen Field, in the Dixwell neighbourhood. Closed pending restoration: look from the street. Street parking.",
  links=[W('New Haven Armory'),
         L('Connecticut State Historic Preservation Office: National Register nomination (2020)','https://portal.ct.gov/-/media/decd/historic-preservation/06_about_shpo/state-review-board/dec-4-2020/new-haven-armory-nr.pdf'),
         L('WSHU (January 13, 2026): CT funds restoration of the Goffe Street Armory','https://www.wshu.org/connecticut-news/2026-01-13/ct-funds-restoration-of-new-havens-goffe-street-armory')],
  conf='',brick='yes',bcol='red',th=None,thn=None,hours='',
  arch='Payne and Keefe; Dwight Smith',builder='Abbadessa and Brothers, Inc.',archw='Connecticut nomination (2020): designed by Architects Payne and Keefe with Dwight Smith, constructed by Abbadessa and Brothers, Inc.'),
N('macdonald-stewart-library-mcgill','Macdonald-Stewart Library Building (old Macdonald Physics Building)','Montreal (McGill University)','qc','civic','standing',45.50494,-73.57537,'exact','view','walk','','1893–present',
  "Built in 1893 as the Macdonald Physics Building by Andrew Taylor with his partners Hogle and Davis. Because of the experiments to be done in it, no iron or steel was used anywhere, not even in the radiators: it was built of wood and masonry with copper, bronze and brass for nails and fittings, to keep magnetic interference down. Ernest Rutherford did the research here from 1898 to 1907 that won him the Nobel Prize in Chemistry in 1908. A weather station was put on the roof in 1930 and a fourth floor in 1941; in 1982 it became a science and engineering library, today the Schulich Library.",
  look="A Richardsonian Romanesque building of irregular shape, with a large tower at the northwest corner and a symmetrical south front. Carved mottoes are set about it: the columns of the old main entrance read \"Power\" and \"Knowledge\", and the mantel of the entrance-hall fireplace says \"Prove all things\". Inside, heavy brick arches, many now filled in. Interior otherwise not checked.",
  hook='A physics lab built without a single iron nail, where Rutherford earned his Nobel Prize.',
  accn="McGill University, 809 rue Sherbrooke Ouest (the library's own page), on the downtown campus, whose grounds are open. Seen from the campus walks. The building is the Schulich Library; whether visitors from outside McGill may go in was not checked. McGill metro station.",
  links=[L('McGill Bicentennial: Macdonald-Stewart Library Building','https://200.mcgill.ca/history/macdonald-stewart-library-building/'),
         L('McGill Library: About the Schulich Library','https://www.mcgill.ca/libraries/locations/schulich/about'),
         L("The History of McGill University's Buildings: Macdonald-Stewart Library",'https://digital.library.mcgill.ca/campus/items/cb028.html')],
  conf='',brick='no',bcol='none',th=None,thn=None,hours='',
  arch='Andrew Taylor',archw="McGill Bicentennial page: in 1893 Sir Andrew Taylor, with his partners Morley Hogle and Huntley Davis, built the Macdonald Physics Building"),
N('hughes-ame-chapel-bucktown','Hughes A.M.E. Chapel (Nause-Waiwash Longhouse)','Bucktown (near Cambridge)','md','worship','standing',38.45056,-76.07145,'exact','ask','drive','','1894–present',
  "A small frame church built between 1894 and 1900 for the Trinity Methodist Episcopal congregation and later Hughes A.M.E. Chapel, one of several modest churches of African-American and mixed-race congregations in the Bucktown district of western Dorchester County, the country where Harriet Tubman was born. It was given in 1998 to the Nause-Waiwash Band of Indians, a nonprofit of people of Nanticoke descent, who use it as their longhouse, a ceremonial and cultural centre; the National Park Service's page says it was built in 1897 with timber their ancestors gave.",
  look="A plain, front-gabled rural church of wood: weatherboard siding, two-over-two sash windows with small crown mouldings over them, a wood shingle roof with exposed rafter ends under the eaves, and inside an open seating area and a raised chancel. Its gable faces the road crossing. The Park Service's page says renovation work is under way. Interior not checked.",
  hook='A tiny Eastern Shore chapel that became a longhouse.',
  accn="Owned by the Nause-Waiwash Band of Indians, Inc., at 4201 Maple Dam Road, at the corner of Greenbrier Road, about ten miles south of Cambridge. The National Park Service's page says the longhouse is open to the public by appointment and lists parking; otherwise look from the road. The band also holds an annual Native American Festival.",
  links=[W('Hughes A.M.E. Chapel'),
         L("Maryland Historical Trust: Maryland's National Register Properties, Hughes A.M.E. Chapel",'https://apps.mht.maryland.gov/nr/NRDetail.aspx?NRID=1692'),
         L('National Park Service: Nause-Waiwash Longhouse','https://www.nps.gov/places/nause-waiwash-longhouse.htm'),
         L('Visit Dorchester: Nause-Waiwash Band of Indians','https://visitdorchester.org/listing/nause-waiwash-band-of-indians-inc')],
  conf='mixed',brick='no',bcol='none',th=None,thn=None,hours=''),
N('cedar-point-furnace-port-henry','Cedar Point furnace site and tailings-block warehouse','Port Henry','adk','industry','traces',44.04159,-73.45816,'area','view','drive','','1872–1971',
  "The Cedar Point Iron Company was formed in 1872 by Silas and Jonathan Witherbee and George R. Sherman, and its blast furnace on the Port Henry shore, finished in 1874 at a cost of $600,000, was the first in Moriah to rely on the new railroad down from the mines; the Panic of 1873 kept it out of blast until August 1875. Thomas Witherbee, its ironmaster until 1887, put up what the Lakes to Locks Passage tour calls the first Whitwell firebrick stoves erected in the country, with brick and castings brought from England. Over 45 years the furnace went from 41 to 250 tons of pig iron a day. Republic Steel's Mill No. 6 went into blast here in the summer of 1940; when Republic closed the mines in 1971 the works were mostly demolished, the mill taken off the shore and the elevated ore trestle levelled.",
  look="The only building left, the tour says, is a warehouse of concrete blocks made from mine tailings, now used by the marina. Nothing of the furnace itself stands. The pin marks the marina, not the warehouse, which was not picked out on the aerial.",
  hook='A blast furnace that lit the night over Lake Champlain, gone but for one block warehouse made of its own waste.',
  accn="Private marina ground: the 2017 Moriah waterfront plan gives the Van Slooten marina as privately owned (it now trades as Bridgeview Harbour Marina). The Lakes to Locks Passage tour sends visitors by the marina sign off Route 22 south of the village ('stay left at the V'); look from the marina drive and ask at the marina before walking round the yard. Public parking at the Port Henry beach and boat launch, about a kilometre north.",
  links=[L('Lakes to Locks Passage: The Story of Iron in Crown Point & Moriah, 27. The Cedar Point Iron Company','https://passageport.org/journey/the-story-of-iron-in-crown-point-moriah/27-the-cedar-point-iron-company/'),
         L('Town of Moriah: Waterfront Economic Development Plan (2017)','https://www.townofmoriahny.gov/wp-content/uploads/2026/04/2017_Special-Meeting-Waterfront-Economic-Development-Plan-4-20-17.pdf'),
         L('Visit Adirondacks: Bridgeview Harbour Marina','https://visitadirondacks.com/recreation/bridgeview-harbour-marina')],
  conf='',brick='no',th=None,thn=None,hours=''),
N('old-bethel-cemetery-stony-brook','Old Bethel Cemetery','Stony Brook (Setauket)','nyc','burial','traces',40.93157,-73.13307,'site','view','walk','','1848–1934',
  "In 1848 three trustees of the African Methodist Episcopal Society of Setauket and Stony Brook, David Tobias, Abraham Tobias and Richard Akerley, bought a third of an acre of rocky land here with a small building on it for $24, as the group's first church and burying ground; more land was added in 1865. The church had burned by 1874, and the congregation built a larger one further south at Christian Avenue and Locust Street, across from the Laurel Hill burial ground. Burials went on here until 1934. The National Register listed it in 2017 as a cemetery of the African and Native American community of Setauket.",
  look="A small graveyard of about a fifth of an acre behind a double-rail wooden fence, with mature trees along the road. The headstones are modest marble and granite tablets, mostly rectangular or arched; one, for Pierro and Eunice Young, has a carved border of a flower and leaves. Many of the earliest markers are lost, and nothing of the first church remains.",
  hook="The first church and burying ground of Setauket's African and Native American community.",
  accn="At the northwest corner of Christian Avenue and Woodfield Road. Owner not checked. Seen from the road over the fence; the nomination mentions a gap in the fence on Christian Avenue, but no page read says visitors are welcome, so look from the road. Roadside only; no parking checked.",
  links=[L('National Register record 100001810','https://npgallery.nps.gov/AssetDetail/NRIS/100001810'),
         L('National Register nomination: Old Bethel Cemetery','https://npgallery.nps.gov/GetAsset/a6d2e58a-6b17-4384-83e0-6b86c2911f8f')],
  conf='',brick='no',th=None,thn=None,hours=''),
]

PIN_NOTES={
 'cedar-point-furnace-port-henry':"Placed on the marina yard among the boats on the aerial; the tailings-block warehouse could not be told apart from the marina's other buildings, so the pin marks the marina only.",
 'old-bethel-cemetery-stony-brook':"The leads list's point, about 20 m north of the Christian Avenue and Woodfield Road crossing, at the corner the nomination names; looked at on the aerial.",
 'donnelly-house-mount-dora':"Address point for 535 North Donnelly Street, the address the Historical Marker Database gives for the marker at the house; the nomination's own point (28°48'02\" N, 81°38'42\" W) falls about 50 m south, in the street.",
 'new-haven-armory-goffe-street':"Wikipedia's coordinate, about 20 m from the address point for 290 Goffe Street.",
 'macdonald-stewart-library-mcgill':"OpenStreetMap point for the Schulich Library on rue University.",
 'hughes-ame-chapel-bucktown':"Address point for 4201 Maple Dam Road, the address the Maryland Historical Trust and the National Park Service give; on the aerial it sits on a small building at the road crossing, where the trust places the chapel (the corner of Greenbrier and Maple Dam roads).",
}
