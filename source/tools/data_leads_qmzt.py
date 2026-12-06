# December 6, 2026: six places from the leads queue (a scheduled leads session). Each began as a lead: a Register
# listing named in an earlier note or the leads list, or a name heard in a video; the lead and the video are tips only.
# Every fact below comes from the sources linked on each place: MnDOT's historic-bridge page and the Register record
# (Split Rock Bridge); Wikipedia, the Clio entry and a photographer's 2025 blog post (Ebenezer Mill); Cinema Treasures,
# the Prebys Foundation's own announcements and Times of San Diego (California Theatre); the University of
# Nebraska-Lincoln archives (Richards Hall); two HMdb marker pages and Lost New England (the Mass Mutual building); and
# the Canadian Register of Historic Places (Regina's Land Titles Building). Pins are address points, a MnDOT point and an
# OpenStreetMap building, each looked at on the aerial.
# Red brick: none is settled from a source except the Mass Mutual building ('no', limestone over a steel frame, by its
# marker) and the Split Rock Bridge ('no', Sioux quartzite, MnDOT); Regina's Land Titles Building is 'yes' from the
# Commons photograph 'Land Titles Building.jpg' (red brick walls under stone trim); the rest are '?'.
from data_b import N
from data_ma import W

BATCH={'key':'leads_qmzt','label':'Leads settled, December 6','added':'2026-12-06 07:51'}

REC='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[
N('split-rock-bridge-ihlen','Split Rock Bridge (Bridge 5744)','Eden Township','mn','landmark','standing',43.89192,-96.36725,'exact','public','drive','','1938',
  "A single stone arch that carries County Road 54 over Split Rock Creek about a mile south of Ihlen, built by the Works Progress Administration in 1938 of local Sioux quartzite. MnDOT counts it the largest stone-arch span of any highway bridge still in use in Minnesota, and an outstanding ornamental park bridge; the WPA built the dam of Split Rock Creek State Park, just upstream, of the same stone the same year.",
  look="A 68-foot bridge of red Sioux quartzite laid in random ashlar, with a defined ring of arch stones and stepped wing walls. Still carries road traffic.",
  accn="On County Road 54, a public road owned by Eden Township, about a mile south of Ihlen in Pipestone County; see it from the road and its shoulders. Split Rock Creek State Park lies beside it (the park's own rules and fees not checked).",
  links=[['MnDOT historic bridges: Split Rock Bridge','https://www.dot.state.mn.us/historicbridges/5744.html'],['National Register record',REC+'89001823'],W('Split Rock Creek State Park')],
  arch='Albert G. Plagens',builder='Works Progress Administration',archw='National Register record: architect "Plagens, Albert G. et al."; MnDOT: built by the WPA',
  brick='no',bcol='none'),
N('ebenezer-mill-knoxville','Ebenezer Mill','Knoxville','tn','industry','standing',35.90548,-84.07382,'exact','view','drive','','c. 1870–1967',
  "A turbine-driven grist mill on Ten Mile Creek (once Sinking Creek) in west Knoxville, built about 1870 on the site of an earlier mill of about 1835; it ground corn and wheat and was later turned to sawing. The flood of 1942 took the mill dam; a gasoline engine went in the next year, and the mill ran until 1967. It was listed on the National Register in 1987 as a late nineteenth-century grist mill. Sources differ on the earlier mill's name (Mansion Mill or Heiskell Mill) and on when the dam went (1942, or about 1930 in one account).",
  look="The mill building beside the creek, much of its original machinery still inside by the Clio entry; the building was altered after the 1942 flood. Interior not checked.",
  accn="At 409 Ebenezer Road, Knoxville, on private property; the mill fronts on Ebenezer Road, so see it from the road. No visiting hours. Parking not checked: do not stop in the roadway.",
  links=[W('Ebenezer Mill'),['Clio: Ebenezer Mill','https://theclio.com/entry/3900'],['National Register record',REC+'87001037'],['A Life in Photography: Two Unusual Tennessee Mills (2025)','https://alifeinphotography.blogspot.com/2025/01/two-unusual-tennessee-mills.html']],
  conf='mixed',brick='?'),
N('california-theatre-san-diego','California Theatre','San Diego','ca','civic','standing',32.71703,-117.16140,'exact','view','walk','','1927–1990',
  "A Spanish Colonial Revival movie palace with an office building on the corner of Fourth Avenue and C Street, opened on April 22, 1927 by West Coast Theatres with more than 2,200 seats and a Wurlitzer organ. It closed as a cinema in 1976, came back as a concert hall after 1988 and shut for good in June 1990; it has stood empty since, judged weak in an earthquake. Years of demolition plans followed, and in July 2026 the Prebys Foundation bought it and said it would prepare the site for demolition; its December 2026 farewell event says the building can no longer be saved.",
  look="The theatre and its corner office block, empty and decaying. Demolition is planned: it may be gone by the time you go.",
  accn="At 1122 Fourth Avenue at C Street, downtown San Diego. Vacant and closed, owned by the Prebys Foundation: see it from the sidewalks only. Street and pay parking downtown (not checked).",
  links=[['Cinema Treasures: California Theatre','https://www.cinematreasures.org/theaters/681'],['Prebys Foundation: acquiring the California Theatre site (July 2026)','https://www.prebysfdn.org/stories/blog/news/prebys-foundation-acquires-california-theater-site-to-advance-vision-for-a-more-vibrant-downtown-san-diego'],['Times of San Diego, July 21, 2026','https://timesofsandiego.com/business/2026/07/21/prebys-buys-derelict-california-theatre-downtown-development-barrier/'],['KPBS: farewell event, December 9, 2026','https://www.kpbs.org/events/2026/12/09/the-california-theatre-honoring-the-history-imagining-whats-next']],
  arch='John Paxton Perrine',archw='Cinema Treasures: "Architects: John Paxton Perrine"',
  brick='?'),
N('richards-hall-unl-lincoln','Richards Hall (Mechanical Engineering Laboratories)','Lincoln','ne','civic','standing',40.81879,-96.70627,'exact','view','walk','','1908–1910',
  "The University of Nebraska's mechanical engineering laboratories, designed by C. R. Richards, then associate dean in charge of engineering, and built from the spring of 1908; it was occupied toward the end of 1910. It held wood and machine shops, a foundry and laboratories for heat, steam, gas, forging and hydraulics. Renamed for Richards after alumni asked in 1944, it was renovated and enlarged in 2000 and has long held studios and galleries of the Department of Art and Art History.",
  look="Lincoln iron-spot pressed brick with terra cotta trim, a Ludowici-Celadon tile roof and copper cornices; called Roman-Doric in 1908, and the university's archives call it the only Italianate or Renaissance Revival building on the city campus. Interior not checked.",
  accn="At 560 Stadium Drive on the University of Nebraska-Lincoln city campus. A working college building: see it from the campus walks. Campus pay parking (not checked).",
  links=[['UNL Archives: Mechanical Engineering Laboratories (Richards)','https://archives-spec.unl.edu/unl-historic-buildings/mechanical-engineering-lab-richards']],
  arch='C. R. Richards',archw='UNL Archives: the Regents accepted Richards as the architect of the new building in June 1907',
  brick='?'),
N('mass-mutual-building-springfield','Massachusetts Mutual Life Insurance Building (State Building)','Springfield','pv','civic','standing',42.10056,-72.58715,'exact','view','walk','','1908',
  "Springfield's first steel-framed skyscraper, built for the Massachusetts Mutual Life Insurance Company at the corner of Main and State streets and finished in 1908 to designs by Trowbridge and Livingston of New York. Its 125 feet caused such a stir that the city passed a height limit of 125 feet that held until 1970. The company soon moved on; in 1928 and 1929 the Springfield Republican bought it, made it into offices and renamed it the State Building. It took the place of the old Foot Block, where the company had begun in 1851.",
  look="Eight storeys in the Classical Revival style, clad in limestone over the steel frame. A marker is mounted on the building near its northwest corner, facing Main Street. Interior not checked.",
  accn="At 1200 Main Street, at the southeast corner of Main and State streets, downtown Springfield. Offices: see it from the street. Street and garage parking downtown (not checked).",
  links=[['HMdb: Mass Mutual Building','https://www.hmdb.org/m.asp?m=136696'],['HMdb: Massachusetts Mutual Life Insurance Building','https://www.hmdb.org/m.asp?m=137171'],['Lost New England: Massachusetts Mutual Life Insurance Company','https://lostnewengland.com/2019/04/massachusetts-mutual-life-insurance-company-springfield-mass/']],
  arch='Trowbridge and Livingston',archw='HMdb marker text, Mass Mutual Building: designed by the New York firm Trowbridge and Livingston',
  brick='no',bcol='none'),
N('land-titles-building-regina','Land Titles Building, Regina','Regina','sk','civic','standing',50.44686,-104.61280,'exact','view','walk','','1907–1910',
  "The first public building commissioned by the new province of Saskatchewan, tendered late in 1906 once land records passed from the federal government to the province, and finished in 1910. Darling and Pearson of Toronto, briefly the provincial architects, designed it in the Classical Revival style and built it to be fireproof, with much reinforced concrete, stone and metal window and door frames, a pattern for the land titles offices built across the province over the next decade. It held the records of the Regina Land District until 1977 and was made a Provincial Heritage Property in 1978.",
  look="Two storeys of brick and stone set back behind a lawn, facing Victoria Park, with Kootenay marble from British Columbia on the outside, a metal cornice, a stone entablature and carved stonework round the front door. Present use and interior not checked.",
  accn="At 2205 Victoria Avenue, across from Victoria Park in downtown Regina: see it from the street and the park. Street parking downtown (not checked).",
  links=[['Canadian Register of Historic Places: Land Titles Building','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=1337']],
  arch='Darling and Pearson',archw='Canadian Register: designed by the Toronto firm of Darling and Pearson',
  brick='yes',bcol='red'),
]

PIN_NOTES={
 'split-rock-bridge-ihlen':"MnDOT's historic-bridge page gives the bridge's latitude and longitude; checked on the aerial.",
 'ebenezer-mill-knoxville':'ArcGIS PointAddress for 409 Ebenezer Road (the address in the Clio entry); checked on the aerial.',
 'california-theatre-san-diego':'ArcGIS PointAddress for 1122 Fourth Avenue; checked on the aerial.',
 'richards-hall-unl-lincoln':'OpenStreetMap building mapped as Richards Hall, 560 Stadium Drive; checked on the aerial.',
 'mass-mutual-building-springfield':'ArcGIS PointAddress for 1200 Main Street (the address on the HMdb marker page); checked on the aerial.',
 'land-titles-building-regina':'ArcGIS PointAddress for 2205 Victoria Avenue (the Canadian Register address); checked on the aerial.',
}
