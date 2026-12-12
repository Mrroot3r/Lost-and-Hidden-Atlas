# December 12, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: the Sam Cohodas Lodge on Lake Michigamme, the Church of
# the Purification at Sharon, Georgia, and Locust Grove Cemetery nearby, and the Tabernacle (the former Baptist
# Tabernacle) in Atlanta.
# Sources opened: Wikipedia as raw text, National Register records and forms (Park Service copies), the Mining Journal,
# the Georgia Bulletin (the Archdiocese of Atlanta's newspaper), Vanishing Georgia and the Purification Heritage Center's
# own front page.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_jern','label':'Leads settled: the Cohodas Lodge, Georgia\'s first Catholic church and the Atlanta Tabernacle','added':'2026-12-12 15:52'}
PLACES=[
N('sam-cohodas-lodge-champion','Sam Cohodas Lodge','Champion, Michigan','mi','landmark','standing',46.52583,-88.00417,'site','view','drive','','1934–1935',
  "A great two-storey log lodge at the east end of Lake Michigamme, built in 1934 and 1935 for Sam Cohodas, a produce merchant and banker of the Upper Peninsula, as his home and a place to entertain business guests. The architect was David E. Anderson; Finnish craftsmen built it of logs and stone gathered within 15 miles, under the log builder Nestor Kallioinen. It was the family's wilderness camp until 1972 and later a bed and breakfast. Wikipedia calls it one of the largest log buildings in Michigan that stands without a separate frame; it is a Michigan State Historic Site (1990) and on the National Register (1991).",
  look="A symmetrical front with an enclosed central entrance porch under a dormer, between two-storey gable ends, all of round logs; inside, a two-storey great room with the other rooms round it in a U (Wikipedia). The Mining Journal (2023) reports exterior log restoration and replacement in 2023. Interior not checked.",
  hook="A depression-era fruit king's log palace on a north-woods lake.",
  accn="Private property, offered for sale in recent years; not open to the public. Look only from the public way. Wikipedia places it off US 41; the aerial shows the lodge on a point on the lake shore at the end of a private drive, well back from the road, so it may be seen best from the water. Whether it can be seen from the highway was not checked.",
  links=[W('Sam Cohodas Lodge'),L('The Mining Journal: Then and Now, the Cohodas Lodge (2023)','https://www.miningjournal.net/news/local/2023/12/then-and-now-the-cohodas-lodge/'),L('National Register record 91000331','https://npgallery.nps.gov/AssetDetail/NRIS/91000331')],
  conf='mixed',brick='no',bcol='none',hours='',
  arch='David E. Anderson',builder='Nestor Kallioinen',archw="Wikipedia: Cohodas hired the local architect David E. Anderson in 1934; Finnish craftsmen built it under the direction of Nestor Kallioinen."),
N('church-of-the-purification-sharon-ga','Church of the Purification of the Blessed Virgin Mary','Sharon, Georgia','ga','worship','standing',33.56361,-82.79352,'exact','open','drive','','1883',
  "The church of Georgia's first Catholic congregation. English Catholics from Maryland settled at Locust Grove, near Sharon, about 1790 and built a log church there, which the Georgia Bulletin and Vanishing Georgia call the first Catholic church in the state; a larger frame church replaced it in 1821. When the railroad came two miles to the west the settlers moved toward the new town of Sharon, and the present wooden frame church was built there in 1883. By 2001 it had lost its parish status and stood nearly abandoned; restoration began with a groundbreaking in May 2016, and in 2017 the archdiocese named the church, the Locust Grove cemetery and the land the Purification Heritage Center.",
  look="A small wooden frame church of 1883 in Sharon. What survives inside after the restoration was not checked.",
  hook="Georgia's oldest Catholic congregation, in a wooden church in a town of a hundred people.",
  accn="Owned by the Archdiocese of Atlanta and run as part of the Purification Heritage Center, whose own page invites visitors to the church and to Locust Grove Cemetery and offers retreats. The Georgia Bulletin (2019) gives three regular Masses a year. Parking not checked.",
  links=[L('Purification Heritage Center','https://purificationheritagecenter.org/'),L('Georgia Bulletin: groundbreaking for the restoration (2016)','https://georgiabulletin.org/news/2016/04/groundbreaking-may-5-restoration-states-first-catholic-church/'),L('Georgia Bulletin: historic Catholic center thrives (2019)','https://georgiabulletin.org/news/2019/11/historic-catholic-center-thrives-in-east-georgia/'),L('Vanishing Georgia: Church of the Purification, 1883','https://vanishinggeorgia.com/2016/02/24/church-of-the-purification-1883-sharon/')],
  brick='no',hours='Masses on the Feast of the Purification, All Souls\' Day and Christmas Eve (Georgia Bulletin, 2019); visits arranged by the heritage center'),
N('locust-grove-cemetery-sharon-ga','Locust Grove Cemetery','Sharon, Georgia','ga','burial','standing',33.54221,-82.77656,'site','open','drive','','1790s–1882',
  "The burying ground of Locust Grove, the first Catholic settlement in Georgia, and all that is left of it. The Georgia Bulletin says the settlers began a cemetery beside their log church after deaths in 1794; the Register form says the first, now unmarked, burial is thought to have been by 1809. Many stones of the second wave of settlers, from Ireland, give their birthplaces. The log church and the rock wall that once enclosed the two-acre tract are gone. Listed on the National Register in 2006.",
  look="About half an acre of marble headstones inside a low granite retaining wall, under deciduous and evergreen trees, about 100 yards west of Locust Grove Road SE on a gravel road marked by a sign for the first Catholic settlement in Georgia (Register form).",
  accn="On a 206-acre property of the Archdiocese of Atlanta, part of the Purification Heritage Center, whose page invites visitors to walk the cemetery grounds. Reached by the signed gravel road off Locust Grove Road SE. Hours not given; parking not checked.",
  links=[L('National Register form (2006), Park Service','https://npgallery.nps.gov/GetAsset/48d25152-b142-41f2-a6b0-35da0a4b7c91'),L('National Register record 06001119','https://npgallery.nps.gov/AssetDetail/NRIS/06001119'),L('Purification Heritage Center','https://purificationheritagecenter.org/'),L('Georgia Bulletin: groundbreaking for the restoration (2016)','https://georgiabulletin.org/news/2016/04/groundbreaking-may-5-restoration-states-first-catholic-church/')],
  conf='mixed',brick='no',bcol='none',hours='?'),
N('tabernacle-atlanta','The Tabernacle (Baptist Tabernacle)','Atlanta, Georgia','ga','civic','standing',33.75874,-84.39139,'exact','open','walk','','1909–1911',
  "Built as the Baptist Tabernacle, the church that Len G. Broughton founded in 1898, to designs by the Chattanooga architect Reuben Harrison Hunt. Ground was broken on August 17, 1909, the cornerstone was laid on March 9, 1910, after a sermon by F. B. Meyer, and the church opened on September 3, 1911; it cost $125,000. The congregation passed 3,000 in the 1950s and then dwindled; services ended after a vote in December 1991 and the building was sold in 1994. It reopened as a House of Blues for the 1996 Olympics and has been a concert hall, the Tabernacle, since 1998. A tornado badly damaged it in March 2008, and it was repaired in under two months.",
  look="A four-storey brick church in classical style with white trim, facing Centennial Olympic Park. The cornerstone reads 'BAPTIST TABERNACLE AND INSTITUTE BUILDING. 1910. LEN G. BROUGHTON, FOUNDER.' (Wikipedia). Inside, the balconies and the painted ceiling of the concert hall; the ceiling plaster damaged in 2008 was re-created in drywall and moulding.",
  hook="A Baptist megachurch of 1911 that became one of the best-known rock halls in the South.",
  accn="A working concert hall owned by Live Nation, at 152 Luckie Street NW across from Centennial Olympic Park; inside only with a ticket to a show. The venue's own page could not be opened when this was written, so show times are not given. City parking decks and lots nearby; not checked.",
  links=[W('Tabernacle (concert hall)')],
  brick='?',hours='?',
  arch='Reuben Harrison Hunt',archw="Wikipedia: designed by the Chattanooga architect Reuben Harrison Hunt.",
  stone='BAPTIST TABERNACLE AND INSTITUTE BUILDING. 1910. LEN G. BROUGHTON, FOUNDER.',stonew="Wikipedia, the picture of the cornerstone and its caption (cornerstone placed March 1910)."),
]
PIN_NOTES={
 'sam-cohodas-lodge-champion':'Register list coordinate, as Wikipedia gives it; the aerial shows the lodge under the pin, on a point on the lake shore.',
 'church-of-the-purification-sharon-ga':'OpenStreetMap point; the aerial shows a white church beside the road under the pin.',
 'locust-grove-cemetery-sharon-ga':'OpenStreetMap outline of the cemetery, which agrees with the Register form\'s map reference; the aerial shows only tree cover, so the pin marks the site.',
 'tabernacle-atlanta':'Wikipedia coordinate; the aerial shows the building under the pin, across from Centennial Olympic Park.',
}
