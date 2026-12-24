# December 24, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def R(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def RF(u): return ['National Register nomination form',u]

BATCH={'key':'leads_hsed','label':'Leads settled: a Superior townhouse row, a Canton school, a Bay Roberts cable street and more','added':'2026-12-24 04:57'}

PLACES=[
N('roosevelt-terrace-superior','Roosevelt Terrace','Superior','wi','house','standing',46.71323,-92.10292,'site','view','walk','','1890',
  "An L-shaped row of eleven three-storey townhouses, built in 1890 to designs by the Superior architect Carl Wirth in the Richardsonian Romanesque style. James Roosevelt bought the corner of Ogden Avenue and 21st Street that year and paid for the building, put up by the Land and River Improvement Company of New York during the city's boom of 1888 to 1892, when eastern money expected Superior to become the next Chicago. The Register form calls the multi-unit townhouse a rare kind of building in Wisconsin.",
  look="Brick walls over a rusticated stone base, with sandstone courses, sills and lintels, a metal cornice over decorative brickwork, and heavy brick-arched porticos; the middle of the 21st Street front projects under a three-arch stone entrance. One portico (number 1708) was glassed in as a porch about 1920. The form of 2004 found the building in good condition. The units are private homes: interior not open.",
  hook="A Roosevelt's Superior: built when the town was to be the next Chicago.",
  accn="1700 to 1714 21st Street and 2105 to 2109 Ogden Avenue. Private homes; look from the sidewalk and do not enter the courtyard.",
  links=[R('04001483'),RF('https://npgallery.nps.gov/GetAsset/ecc2337c-1270-4cd3-bfa7-2d00cef42c9b'),W('National Register of Historic Places listings in Douglas County, Wisconsin')],
  brick='?',arch='Carl Wirth',builder='Land and River Improvement Company',archw='National Register form (2004): "designed by local architect Carl Wirth"; "built by the Land and River Improvement Company of New York"'),
N('old-mckinley-high-school-canton','Old McKinley High School','Canton','oh','school','standing',40.80364,-81.37206,'site','view','walk','','1916–1918',
  "Canton's high school, built in 1916 on Market Avenue North and named for Anna McKinley, the sister of President William McKinley, who taught in the city's schools for thirty years. It was first used in 1918 with 877 pupils; Wikipedia's article on the present school gives its opening as March 27, 1918, when the students of Central and North high schools moved in. The National Register record names George F. Hammond as architect and gives 1916 and 1921 as its years. It was listed in 1982, was replaced by the present McKinley High School on 17th Street NW, and is now a health care center.",
  look="A large school building on Market Avenue North. The health care center inside is not open to sightseers; interior not checked.",
  accn="800 Market Avenue North. A working health care center: look from the street.",
  links=[W('Old McKinley High School'),W('McKinley High School (Canton, Ohio)'),R('82003649')],
  brick='?',arch='George F. Hammond',archw='National Register record (Park Service): Architects: Hammond, George F.'),
N('cable-avenue-heritage-district-bay-roberts','Cable Avenue Heritage District','Bay Roberts','nl','town','standing',47.59728,-53.25605,'site','public','walk','','1913–',
  "A street the Western Union Telegraph Company laid out for its staff after it chose Bay Roberts in 1910 as the repeater station for its Atlantic cables. Building began in 1913: a superintendent's house facing Water Street, duplexes for married staff down both sides of Cable Avenue, and a staff house for single men at the top, with set-back sidewalks, curbs, concrete pillar streetlights and chestnut trees. The cable station itself, the Cable Building on Water Street, is part of the district. The Heritage Foundation of Newfoundland and Labrador made it a Registered Heritage District.",
  look="Two-storey staff houses, similar but not alike: Dutch Colonial Revival duplexes on the upper part of the street and plainer ones with low gambrel roofs; the superintendent's house on the corner of Water Street; the original streetlights and the chestnut trees. The Cable Building, with its museum, is at the foot of the street.",
  hook="A company street built for the men who relayed the transatlantic cables.",
  accn="Cable Avenue runs up from Water Street across from Bay Roberts harbour. A public street: the houses are private homes, so look from the sidewalk.",
  links=[L('Canadian Register of Historic Places: Cable Avenue Heritage District','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=19611')],
  brick='?',apart='cable-building-bay-roberts: the cable station is one building in the district; this entry is the street of staff houses'),
N('hamilton-stone-house-anniston','Charles A. Hamilton stone house','Anniston','al','mansion','standing',33.66295,-85.82031,'site','view','walk','','c. 1925',
  "A large two-storey stone house of about 1925 with Tudor and Gothic Revival touches, built by the iron pipe industrialist Charles A. Hamilton on what was then a big lot in a park-like setting. By 1993, when the East Anniston district form was written, it stood empty, many windows boarded, and belonged to the Board of Education, on the high school grounds.",
  look="Steep cross-gabled slate roof over two-storey wings, a one-storey porte-cochere on the north, arched fanlights over long first-floor windows, and two massive outside stone chimneys capped with brick. A stone garage and servants' quarters with a steep hip roof stands behind it, joined by a stone wall (Register form, 1993). Its present use was not found.",
  accn="1415 Woodstock Avenue, on school board land: look from the street, and keep off the grounds during school hours.",
  links=[R('93000418'),RF('https://npgallery.nps.gov/GetAsset/NRHP/93000418_text')],
  conf='mixed',brick='?'),
N('rosewood-lunenburg-va','Rosewood','Lunenburg','va','tavern','standing',36.96112,-78.26618,'exact','open','walk','','1799',
  "The oldest building at Lunenburg Courthouse, built in 1799. It has been a tavern, an inn, a judge's house, a residence, the post office and a store. Paul and Kathy Davies bought it in 2017 and after a year of work opened it on May 5, 2018 as the Rosewood Café and Tea Room, serving lunches and afternoon tea.",
  look="A colonial house across the street from the Lunenburg County Courthouse. Inside, refurbished café and tea rooms.",
  hook="Afternoon tea in a 1799 courthouse tavern.",
  accn="11426 Courthouse Road, across from the courthouse. A working café and tea room; afternoon tea by reservation (The Crooked Road's listing). Opening hours were not found on a page of its own: check before going.",
  links=[W('Lunenburg Courthouse Historic District'),L('The Crooked Road: Rosewood','https://thecrookedroadva.com/plan/rosewood/'),L('Kenbridge Victoria Dispatch, July 15, 2021: Tea room offers a spot of tea in historic setting','https://kenbridgevictoriadispatch.com/?p=26764')],
  brick='?',hours='?'),
N('cedar-creek-bridge-haynes','Cedar Creek Bridge','Haynes','nd','bridge','standing',46.05056,-102.22694,'site','public','drive','','1908',
  "A riveted Pratt through truss of 1908 carrying a county section road over Cedar Creek, a branch of the Cannonball River, built by the Twin City Bridge Company. The Register form calls it one of the two oldest bridges known in Adams County by a company that won most of the county's bridge contracts year after year, a pattern of the time.",
  look="A steel truss about 115 feet long with an 18-foot deck on concrete, and a steel-stringer approach span at its north end (Register form).",
  accn="On an unnamed county road about 6 miles north and 11 miles east of Haynes. The Register form says it carries a county section road, so it is seen from the public road; a dirt road on the aerial. Whether it is still open to cars was not checked.",
  links=[W('Cedar Creek Bridge (Haynes, North Dakota)'),R('97000168'),RF('https://npgallery.nps.gov/GetAsset/NRHP/97000168_text')],
  brick='no',builder='Twin City Bridge Company',archw='National Register form: "constructed by a long-term county bridge builder, the Twin City Bridge Company"'),
]

PIN_NOTES={
 'roosevelt-terrace-superior':'Address point for 1706 North 21st Street; the aerial shows the dark-roofed row at the corner under the pin. The Register list gives a point about 230 m north, which was not used.',
 'old-mckinley-high-school-canton':'Moved 50 m east from the address point for 800 Market Avenue North onto the large dark-roofed building east of the street, which the aerial shows; Wikipedia gives a point on the same block.',
 'cable-avenue-heritage-district-bay-roberts':'Point for Cable Avenue from an address search; the aerial shows the street with houses on both sides under the pin.',
 'hamilton-stone-house-anniston':'Address point for 1415 Woodstock Avenue; the aerial shows a large house on a curving drive under the pin, with a school building to the south.',
 'rosewood-lunenburg-va':'Address point for 11426 Courthouse Road; the aerial shows a house on the corner across from the courthouse square.',
 'cedar-creek-bridge-haynes':'Point from the county list of National Register listings on Wikipedia; the aerial shows a truss crossing Cedar Creek where a dirt road meets it, under the pin.',
}
