# Leads finished from the queue (tools/leadq.py), December 10, 2026. Each fact below comes from a source opened for
# this batch: the National Register records (National Park Service), Wikipedia, HMdb marker pages, SAH Archipedia,
# Decatur County's own page, the Town of Smyrna's page, the Montana Historical Society's list of new listings and a
# Western Montana news article. Interiors were not visited by any source opened unless the entry says so.
from data_b import N
from data_ma import W

BATCH={'key':'leads_tpcb','label':'Leads: Smyrna, Billings, Las Vegas NM, Philadelphia, Brownsport Furnace','added':'2026-12-10 23:53'}

PLACES=[
N('smyrna-opera-house-old-town-hall','Smyrna Opera House and Old Town Hall','Smyrna','de','civic','standing',39.29956,-75.60475,'site','open','walk','','1869–1870',
  'Smyrna\'s town commissioners approved a town hall in the spring of 1869, and the architect Richard Mitchell gave it a public hall on the second floor. Ground was broken on July 15, 1869 and the building opened the next spring; the ground floor held the commissioners\' room, the library, a jail and an engine house, and a Masonic lodge met on the top floor. Frederick Douglass spoke in the hall in 1880 and William Jennings Bryan in 1900. A wing of 1886 or 1887 (the sources differ) added a stage and room for the hose company; later the hall showed films, and a fire on Christmas Day 1948 destroyed the upper floor and the tower.',
  look='A brick hall with a mansard roof and a central tower with a cupola, both put back in a restoration of 1998 to 2002 by the Smyrna Clayton Heritage Association, which also added a four-storey brick wing with a glass stair tower. The upper hall is again a theatre, and the building is also an art gallery; the Delaware state marker (KC-77) stands outside. Interior not checked.',
  hook='The town hall where Frederick Douglass spoke, rebuilt after the 1948 fire.',
  accn='107 South Main Street, at South Street. A theatre and art gallery: the Town of Smyrna\'s page gives no opening hours and points to the Opera House\'s events calendar and its telephone. Street parking in the town centre.',
  links=[['HMdb: Smyrna Opera House and Old Town Hall marker','https://www.hmdb.org/m.asp?m=39030'],['SAH Archipedia: Smyrna Opera House and Old Town Hall','https://archipediavm.upress.virginia.edu/buildings/DE-01-KT11'],['Town of Smyrna: Culture and entertainment','https://smyrna.delaware.gov/285/Culture-Entertainment']],
  conf='mixed', brick='?', hours='?', arch='Richard Mitchell', archw='HMdb marker text (Delaware Public Archives, 2003) and SAH Archipedia: designed by architect Richard Mitchell'),

N('carpenter-paper-company-billings','Carpenter Paper Company warehouse','Billings','mt','industry','standing',45.78564,-108.49619,'exact','view','walk','','1917',
  'A large warehouse designed in 1917 by the Billings architect Curtis Oehme. It first served the Western Newspaper Union and then the Carpenter Paper Company, which supplied paper goods from here to Montana, northern Wyoming and western North Dakota until 1994. It was added to the National Register of Historic Places on December 29, 2025.',
  look='A red brick warehouse at 2019 Montana Avenue, beside the railway through Billings. What it is used for now, and its inside, were not checked.',
  accn='Private building at 2019 Montana Avenue: see it from the street. Street parking nearby (no particular spot checked).',
  links=[['Montana Historical Society: Listed in the National Register 2025 to 2026','https://mhs.mt.gov/Shpo/articles/active/Listed-nr-2025-2026'],['Western Montana News: six historic properties seek National Register status (September 2025)','https://www.westernmt.news/2025/09/07/six-historic-montana-properties-including-century-old-businesses-and-bridges-seek-national-register-status']],
  brick='yes', bcol='red', arch='Curtis Oehme', archw='Western Montana News, September 2025: "designed by prominent architect Curtis Oehme in 1917"'),

N('st-pauls-memorial-episcopal-las-vegas-nm','St. Paul\'s Memorial Episcopal Church and Guild Hall','Las Vegas','nm','worship','standing',35.59637,-105.21828,'site','view','walk','','1886–1888, finished 1950',
  'An Episcopal church built of local red sandstone from 1886 to 1888. It stood unfinished for decades: the sanctuary and chancel were completed only in 1950, to designs by John Gaw Meem. The church and its guild hall were added to the National Register of Historic Places in 1976.',
  look='A red sandstone church with its guild hall on National Avenue. Whether it still holds services, and its inside, were not checked.',
  accn='714 to 716 National Avenue: see it from the street. Street parking (no particular spot checked).',
  links=[W('St. Paul\'s Memorial Episcopal Church and Guild Hall'),['National Register record 76001198','https://npgallery.nps.gov/AssetDetail/NRIS/76001198']],
  brick='no', arch='John Gaw Meem', archw='Wikipedia: the 1950 work completing the sanctuary and chancel was designed by John Gaw Meem'),

N('fidelity-philadelphia-trust-building','Fidelity-Philadelphia Trust Company Building (Wells Fargo Building)','Philadelphia','pae','civic','standing',39.94967,-75.16355,'exact','view','walk','','1927–1928',
  'A 30-storey bank and office tower built for the Fidelity-Philadelphia Trust Company, formed by a merger in 1926, on the site of the Forrest Theatre. Simon and Simon designed it in the Beaux-Arts manner; construction began in 1927 and it opened on June 1, 1928. It was long the city\'s premier office address, lost tenants in the 1980s, and was later named for Wachovia and then Wells Fargo, the trust company\'s successors.',
  look='A limestone and granite tower, H-shaped above the fifth floor. At street level look for seven medallions, mostly of early American coins, and the bronze doors with high-relief panels on the history of commerce, with carved figures above them; the sculpture is by the Piccirilli Brothers. Inside is a banking hall two and a half storeys high with much marble. Interior opening hours not checked.',
  hook='Coins, bronze doors and Piccirilli carving on South Broad Street.',
  accn='123 South Broad Street, between Walnut and Sansom streets: see it from the sidewalk. Paid parking in Center City.',
  links=[W('Wells Fargo Building (Philadelphia)'),['National Register record 78002447','https://npgallery.nps.gov/AssetDetail/NRIS/78002447']],
  brick='no', arch='Simon and Simon', archw='National Register record and Wikipedia: Simon & Simon, with sculpture by the Piccirilli Brothers'),

N('philadelphia-high-school-for-girls-1933','Philadelphia High School for Girls, 1933 building (Masterman School)','Philadelphia','pae','civic','standing',39.96354,-75.16574,'exact','view','walk','','1932–1933',
  'The Girls\' High School, begun in 1848 as the first public secondary school for women in Pennsylvania, moved in 1876 into a large new building at Seventeenth and Spring Garden streets. In 1933 this Classical Revival building, designed by Irwin T. Catharine, replaced it on the same site. Girls\' High used it until 1958; it is now the Julia R. Masterman School, and it was added to the National Register of Historic Places in 1986 under the girls\' school\'s name.',
  look='The 1933 school building at Seventeenth and Spring Garden streets, red brick with pale stone trim and a columned entrance portico. Nothing of the 1876 building is left. A working public school: interior not checked.',
  accn='1699 Spring Garden Street: a working public school, seen from the sidewalks. Street parking nearby (no particular spot checked).',
  links=[W('Philadelphia High School for Girls'),W('Julia R. Masterman School'),['National Register record 86003302','https://npgallery.nps.gov/AssetDetail/NRIS/86003302']],
  brick='yes', bcol='red', arch='Irwin T. Catharine', archw='National Register record 86003302: architect Catharine, Irwin T.'),

N('brownsport-furnace','Brownsport Furnace','Decaturville','tn','industry','ruins',35.51898,-88.01858,'area','public','walk','','1830s or 1848 to 1878',
  'An iron furnace near the Tennessee River, in a tract of about 12,000 acres known as "the Coalings"; it was the first hot-blast furnace built in Tennessee and for years one of the largest in the state. The state marker says it was built in 1848, while Decatur County\'s page says it began in the 1830s. It was not burned in the Civil War (a Navy report of March 1863 noted its owners were Unionists), ran for about thirty years, and closed in 1878 after a long lawsuit; its machinery, bricks and timber were later sold off.',
  look='The remains of the furnace stack, beside Old Furnace Road. Workers lived in log cabins nearby and the company store became a house; what is left of those was not checked.',
  accn='Decatur County Parks and Recreation looks after the furnace stack and some of the land round it, and says it is open to the public. It is about 13 miles southeast of Decaturville, off Old Furnace Road (a gravel county road). No parking lot is mapped; hours not checked.',
  links=[['Decatur County: Attractions and outdoor recreation','https://decaturcountytn.gov/?p=40'],['HMdb: Brownsport Furnace marker','https://www.hmdb.org/m.asp?m=63127'],['National Register record 88001144','https://npgallery.nps.gov/AssetDetail/NRIS/88001144']],
  conf='mixed', brick='?'),
]

PIN_NOTES={
 'smyrna-opera-house-old-town-hall':'The address point for 107 South Main Street; on the aerial it falls at the corner of South Main and South Street beside the large building, so the pin marks the site.',
 'carpenter-paper-company-billings':'The address point for 2019 Montana Avenue, checked on the aerial.',
 'st-pauls-memorial-episcopal-las-vegas-nm':'The address point for 714 National Avenue, beside the Wikipedia coordinate; on the aerial it is among trees and buildings on the block, so the pin marks the site.',
 'fidelity-philadelphia-trust-building':'The address point for 123 South Broad Street, checked on the aerial.',
 'philadelphia-high-school-for-girls-1933':'The address point for 1699 Spring Garden Street, at the Wikipedia coordinate; checked on the aerial.',
 'brownsport-furnace':'A position for the furnace given by Waymarking (as an earlier note recorded it), about 120 m from Old Furnace Road in OpenStreetMap; the stack cannot be seen through the trees on the aerial, and the bare-ground shading shows only a ridge, so the pin marks the area only.',
}
