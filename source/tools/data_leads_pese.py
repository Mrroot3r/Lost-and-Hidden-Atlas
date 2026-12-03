# December 3, 2026: two places taken from the leads queue (names heard in walk-through videos) and each checked in
# sources opened for this batch: the Wisconsin Historical Society's Architecture and History Inventory and Urban
# Milwaukee for the Safety Building; SUNY Buffalo State's own history pages, the Buffalo Architecture Index,
# Preservation Ready Sites and Wikipedia for the Normal School building. Nothing in an entry comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_pese','label':'Leads: Milwaukee Safety Building and the Buffalo Normal School','added':'2026-12-03 21:19'}

PLACES=[
N('milwaukee-county-safety-building','Milwaukee County Safety Building','Milwaukee','wi','civic','standing',43.04250,-87.92235,'site','view','walk','','1927–1929',
  "A large limestone building on MacArthur Square, put up for the city and county police, courts and jail; the state inventory gives 1927 as the year built and also says 1928 and 1929, and Urban Milwaukee says 1929. It held police headquarters for the county and the city until 1967, and still holds criminal courtrooms, the district attorney and the sheriff's office. In 2025 the county decided to pull it down and build a new criminal courthouse on the site, with work expected to begin at the end of 2026.",
  look="A big stone block in the Art Deco or Art Moderne manner (the state inventory uses both words), designed by Albert Randolph Ross and Rubens F. Clas, facing MacArthur Square beside the neoclassical Milwaukee County Courthouse. Interior not checked. It may not stand for long: see it before demolition begins.",
  hook="A 1929 police and court building on the list to be torn down.",
  accn="Owned by Milwaukee County and in use as a court building; seen from the public sidewalks of State Street and MacArthur Square. Street parking and paid garages downtown (no particular lot checked). Demolition was planned to begin about the end of 2026, so it may already be fenced or gone.",
  links=[L('Wisconsin Historical Society property record 111205','https://www.wisconsinhistory.org/Records/Property/HI111205'),
         L('Urban Milwaukee: When Safety Building is razed (December 2025)','https://urbanmilwaukee.com/2025/12/09/when-safety-building-is-razed-where-will-criminal-cases-be-heard/'),
         L('Urban Milwaukee: Supervisors cut courthouse budget (September 2026)','https://urbanmilwaukee.com/2026/09/24/mke-county-supervisors-cut-tens-of-millions-from-courthouse-project-budget/')],
  conf='mixed',brick='no',bcol='none',arch='Albert Randolph Ross; Rubens F. Clas',builder='Bently Bros.',
  archw="Wisconsin Historical Society property record 111205: 'designed by Albert R. Ross and Rubens F. Clas'; 'Builder was Bently Bros.'"),
N('buffalo-state-normal-school-1914','Buffalo State Normal School building (Grover Cleveland High School)','Buffalo','wny','civic','standing',42.90378,-78.88472,'site','view','walk','','1913–1914',
  "The second home of the Buffalo Normal School, the teachers' college that is now Buffalo State University. The state architect Herman W. Hoefer modelled it on Independence Hall; the cornerstone was laid on October 9, 1913 and classes began in September 1914, after which the school's first building of 1869 to 1871 on the same block was taken down. The college moved to Elmwood Avenue and from 1931 the building was Grover Cleveland High School, which closed in 2011; after a renovation it reopened in 2013 for the International Preparatory School.",
  look="A steel-framed Colonial Revival building filling a whole city block between Fourteenth Street, Normal Avenue, York Street and Jersey Street, faced in red brick with stone and terra cotta; a one-storey brick wing was added on the northwest side in 1960. It is a working public school. Interior not checked.",
  hook="The teachers' college that copied Independence Hall.",
  accn="A Buffalo public school building: seen from the public sidewalks around the block; not open to visitors. Street parking on the side streets (no particular spot checked).",
  links=[L('SUNY Buffalo State: New Buffalo Normal School replaces outgrown original','https://suny.buffalostate.edu/news/new-buffalo-normal-school-replaces-outgrown-original'),
         L('Buffalo Architecture Index: State Normal School / Grover Cleveland High School','https://buffaloah.com/a/fourteenth/110/'),
         L('Preservation Ready Sites: Grover Cleveland High School','https://www.preservationready.org/Buildings/100FourteenthStreet'),
         W('Grover Cleveland High School (Buffalo, New York)')],
  brick='yes',bcol='red',arch='Herman W. Hoefer',builder='Eastern Concrete Steel Company',
  archw="SUNY Buffalo State history page: 'Herman W. Hoefer, recently appointed state architect, planned a building modeled after Philadelphia's Independence Hall'; 'erected by Eastern Concrete Steel Company of Buffalo between 1913 and 1914'"),
]

PIN_NOTES={
 'milwaukee-county-safety-building':'The address point for 821 West State Street from the ArcGIS geocoder, checked on the aerial.',
 'buffalo-state-normal-school-1914':'The address point for 110 Fourteenth Street from the ArcGIS geocoder, checked on the aerial.',
}
