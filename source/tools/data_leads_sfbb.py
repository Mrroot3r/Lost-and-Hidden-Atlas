# December 7, 2026: leads from the queue (tools/leadq.py), one scheduled session.
# Sources read: National Register records and forms (tools/form.py, NPGallery text PDFs read with tools/page.py: the 2000
# Downtown Concord Historic District form 00000652, the Raton Armory form 96000260), Wikipedia (tools/wiki_raw.py),
# Travel Monroe's page on Cook's Old Mill (written by its owners), West Virginia Explorer, Fort Stanton Inc.'s
# cemeteries page, the New Mexico Department of Veterans Services cemetery list and the HMdb marker page 102809.
from data_b import N
from data_ma import W
BATCH={'key':'leads_sfbb','label':'Leads: Cook\'s Mill, Raton Armory, Fort Stanton cemetery and others','added':'2026-12-07 10:58'}

def NR(ref,label):
    return [label+' (National Register nomination)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/%s_text'%ref]
def NRR(ref,label):
    return [label+' (National Register record)','https://npgallery.nps.gov/AssetDetail/NRIS/%s'%ref]

PLACES=[
N('cooks-mill-greenville-wv','Cook\'s Mill (Cook\'s Old Mill)','Greenville','wv','industry','standing',37.5451,-80.6868,'exact','open','drive','','1857',
  'A grist and saw mill on Indian Creek, built in 1857 on the stone foundation of an earlier mill of about 1796. The Cook family, who settled here in 1773 and built Cook\'s Fort nearby, ran the mill until 1877. The mill, its dam, millpond, tailrace and stream were listed on the National Register as a small district in 1989.',
  look='A two-and-a-half-storey mill of hand-hewn timbers pegged at the joints, with its dam and waterfall, the spring-fed millpond and the tailrace. A small double-roller mill stands outside the main doors, and you can see where the water wheel turned. A log house of about 1843, moved here in 1990, and a 1980s forge stand on the grounds. Interior not checked; the owners open the mill when they are working there.',
  hook='A mill on a 1796 foundation where the owners still invite you to picnic by the dam.',
  accn='Privately owned by Fred and Barbara Ziegler, who live in the yellow Miller\'s House across the road. Their page invites travellers to walk the grounds, take pictures, picnic and fish in the millpond; the mill is open when they are working there and can be opened on request. It is private property: take your rubbish with you. On Route 122, a quarter of a mile west of Greenville; park by the road. No set hours were given.',
  links=[W('Cook\'s Mill'),NRR('88001857','Cook\'s Mill'),['Travel Monroe: Cook\'s Old Mill','https://travelmonroe.com/?p=478'],['West Virginia Explorer: Cook\'s Old Mill','https://wvexplorer.com/2018/09/27/cooks-old-mill-centerpiece-historic-landscape']],
  brick='?',hours='?',arch='James Humphries',archw='The National Register record names James Humphries under architects'),

N('raton-armory-nm','Raton Armory (Raton Convention-Recreation Center)','Raton','nm','fort','standing',36.89233,-104.44379,'exact','view','drive','','1940–1941',
  'A National Guard armory paid for through the WPA in 1940 and finished in 1941, in the last years of the WPA, when public works were turning towards readiness for war; it gave jobs in Raton and modern quarters to the New Mexico National Guard. In the late 1980s the city made it a convention and recreation centre. It was listed on the National Register in 1996 with four Raton schools of the same years.',
  look='An Art Deco building of poured concrete: a barrel-vaulted hall with large window bays between five concrete piers that rise through the parapet, the board marks of the forms showing in the painted walls (the form), "NEW MEXICO NATIONAL GUARD" in raised letters over the doors (a picture on Wikimedia Commons), a stepped entrance with glass-block windows, and a stepped office wing to the south. The 1996 form says the conversion dropped the hall ceiling and divided some rooms. Interior not checked.',
  accn='The 1996 form says the city converted it; it stands beside the city ball fields and the high school stadium on South 3rd Street; its present use and opening hours were not checked. Look from the street.',
  links=[NRR('96000260','Raton Armory'),NR('96000260','Raton Armory')],
  brick='no',builder='WPA',archw='The 1996 nomination: a WPA project funded in 1940 and completed in 1941; it gives the architect as unknown'),

N('fort-stanton-merchant-marine-cemetery-nm','Fort Stanton Merchant Marine Cemetery and State Veterans Cemetery','Fort Stanton','nm','burial','standing',33.49000,-105.51503,'area','public','drive','cemeteries','1899–',
  'When Fort Stanton became a tuberculosis hospital for merchant seamen in 1899, a cemetery was begun on a hillside overlooking the fort. Some 5,000 sailors were treated here between 1899 and 1953, and about 1,500 of them are buried in this maritime cemetery. A state veterans cemetery was added beside it with a federal grant and opened on November 6, 2017.',
  look='Rows of headstones on the hillside above the old fort, with American Merchant Marine memorials of 1993 and 1995, one of them a five-ton anchor from the ship Drake Victory.',
  hook='Fifteen hundred sailors buried in the New Mexico desert, a thousand miles from the sea.',
  accn='Run by the New Mexico Department of Veterans Services as the Fort Stanton State Veterans Cemetery, 1398 Highway 220, Fort Stanton. The marker stands on State Road 220 a short way south of Black Jack Pershing Road. Fort Stanton Inc. posts the cemetery\'s rules: no glass vases, and decorations only in the seasons it gives. Visiting hours not checked. The fort itself is its own entry.',
  links=[['Fort Stanton Inc.: the cemeteries','https://www.fortstanton.org/cemeteries'],['New Mexico Department of Veterans Services: state veterans cemeteries','https://www.dvs.nm.gov/?p=159'],['HMdb: American Merchant Marine Monuments','https://www.hmdb.org/m.asp?m=102809']],
  brick='?',apart='fort-stanton-nm: the fort and its museum; this is the hospital cemetery on the hill south of it'),

N('hunt-wood-terrace-concord-nh','Hunt-Wood Terrace','Concord','nhs','civic','standing',43.20276,-71.53565,'exact','view','walk','','1907',
  'A three-storey brick block built in 1907 for Woodbury E. Hunt\'s firm, Huntwood Prints, which made calendars and copies of well-known paintings by the platinum process, finished by hand in sepia and watercolour. Offices and the shipping room were on the first floor, a vault for the plates in the basement, the studio floor above, then storage and the photographers, and a sun room at the top, with bachelor flats besides. The firm had closed by 1920; the block was sold in 1938 to the Farm Bureau Mutual Insurance Company and belonged to the Salvation Army from 1961 to 1975.',
  look='A brick front, much of it under ivy, with brick quoins and quoined piers in three bays, a copper modillion cornice with a three-part parapet, and a segmental-arched entrance up granite steps. The door and sidelights are replacements. It stands a little back from South Main Street behind a small lawn. Interior not checked.',
  accn='Private offices. Look from the South Main Street sidewalk; downtown street and lot parking.',
  links=[NR('00000652','Downtown Concord Historic District, entry 48')],
  brick='?',arch='Forrest & Cunningham',builder='Charles L. Fellows & Company',archw='The 2000 Downtown Concord Historic District nomination: designed by Forrest & Cunningham; the contractors were Charles L. Fellows & Company'),

N('washingtonian-hall-endwell-ny','Washingtonian Hall (Amos Patterson House)','Endwell','cny','landmark','standing',42.11112,-76.00386,'site','view','drive','','1799–1800',
  'A two-storey, five-bay Federal house built in 1799 and 1800 for Amos and Ann Patterson, who had bought 600 acres in the Boston Ten Townships for their farm. It was moved a short way from its first site in 1924 and remodelled in the Colonial Revival style, when steam heat and electricity came in. Its 1920s barns and picket fence were pulled down after the 2006 flood. It was listed on the National Register in 1996.',
  look='A frame house of 20 rooms over the Susquehanna, keeping its Federal mouldings and Palladian windows, with a brick drive, a garden house and a pergola of the 1920s. The Patterson-Hooper family cemetery nearby is listed too. Interior not checked.',
  accn='A private home at 3725 River Road. Look from the road only and do not go up the drive.',
  links=[W('Washingtonian Hall'),NRR('96000134','Washingtonian Hall')],
  brick='?'),
]

PIN_NOTES={
 'cooks-mill-greenville-wv':'ArcGIS geocoder point "Cooks Old Mill"; within a few metres of the Wikipedia coordinate.',
 'raton-armory-nm':'ArcGIS geocoder point address for 901 South 3rd Street.',
 'fort-stanton-merchant-marine-cemetery-nm':'Moved into the fenced cemetery ground seen on the aerial beside State Road 220, by the HMdb position of the Merchant Marine memorials. An earlier OpenStreetMap point about 1 km west fell on open scrub with no graves to be seen. Whether the old seamen\'s rows lie inside this ground or elsewhere on the hill could not be told from the aerial, so the pin marks the area.',
 'hunt-wood-terrace-concord-nh':'ArcGIS geocoder point address for 28 South Main Street.',
 'washingtonian-hall-endwell-ny':'ArcGIS geocoder point address for 3725 River Road.',
}
