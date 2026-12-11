# Leads settled from the queue, December 11, 2026: a monument of salvaged depot columns in Evansville, the Coffee Run
# burying ground in Hockessin, Utica's downtown Genesee Street district and a Chenango Canal marker near Norwich.
from data_b import N
from data_ma import W

BATCH={'key':'leads_bxfx','label':'Leads: Evansville depot columns, Coffee Run, downtown Utica, a Chenango Canal lock','added':'2026-12-11 02:50'}

PLACES=[
N('four-freedoms-monument-evansville','Four Freedoms Monument (columns of the C&EI depot)','Evansville','in','curio','standing',37.96767,-87.57407,'site','view','walk','stations','1907; monument 1976',
  'Four limestone columns on the Evansville riverfront, each carved with one of the Four Freedoms. They came from the passenger depot on SE 8th Street, built in 1907 and later the Chicago and Eastern Illinois depot, which served as the city\'s USO club in the Second World War. '
  'The depot was razed for the downtown Civic Center (the University of Southern Indiana\'s archives give 1965; one Clio page gives both 1961 and 1965), the columns were saved and stored, and the architect Rupert Condict set them up as the Bicentennial monument, dedicated in 1976.',
  'Four Ionic columns of Indiana limestone, about 24 feet tall (Evansville Living says 26), ringed by fifty blocks, one for each state with its seal and the year it joined the Union. The columns are all that is left of the depot.',
  accn='On the riverfront at 200 SE Riverside Drive, beside the riverfront walk; a monument in the open, seen from the riverfront walk and the street, no hours. Who owns the ground was not confirmed. A round plaza about 100 m south on the riverbank may be the monument; the pin is the address point. Street parking and downtown lots on Locust and Main Streets, a few minutes\' walk.',
  links=[['The Rise and Fall of Two Railroad Stations (University of Southern Indiana archives)','https://amusingartifacts.org/2024/07/01/the-rise-and-fall-of-two-railroad-stations/'],
         ['Four Freedoms Monument (Clio)','https://theclio.com/entry/77285'],
         ['The Columns Remember (Evansville Living)','https://www.evansvilleliving.com/?p=43306'],
         W('Four Freedoms Monument')],
  brick='no', bcol='none', arch='Rupert Condict', archw='Wikipedia and Clio: designed by Evansville architect Rupert Condict (the monument, 1976)'),
N('coffee-run-mission-cemetery-hockessin','Coffee Run Cemetery (Coffee Run Mission Site, St. Mary\'s)','Hockessin','de','burial','standing',39.76887,-75.65935,'site','view','drive','cemeteries','c. 1790',
  'The burying ground of the first Catholic church in Delaware, a log mission church of about 1790 usually called Coffee Run, from which the Diocese of Wilmington grew. The site was listed on the National Register in 1973 with the 1812 stone house of its priest, Father Kenney, and a stone barn. '
  'The house was demolished in 2010 after an arson; the barn, damaged too, was taken down in 2016 and its stone kept for the front of a new church on the site.',
  'The cemetery, about 66 by 183 feet, with over fifty carved headstones and twelve uncut field stones. A small cinder-block building with an altar stands on the spot of the log church. An iron gate lettered Coffee Run and a state marker stand at the entrance on Lancaster Pike.',
  accn='On Lancaster Pike (Delaware Route 48), about 0.3 mile south of Loveville Road, on the west side heading south; the marker stands at the cemetery gate. Who owns the cemetery and whether visitors may walk in was not confirmed: look from the gate. No parking lot is mapped; take care pulling off the highway.',
  links=[W('Coffee Run Mission Site'),['Coffee Run (St. Mary\'s) Church marker (HMdb)','https://www.hmdb.org/m.asp?m=43694'],
         ['Coffee Run Cemetery (MidAtlantic Roots)','https://mail.midatlanticroots.com/drupal/node/398']],
  brick='?'),
N('downtown-genesee-street-historic-district-utica','Downtown Genesee Street Historic District','Utica','mohw','town','standing',43.1007,-75.2327,'area','public','walk','renewal','1825–1972',
  'Utica\'s old commercial core along Genesee Street, from Oriskany Street (the bed of the Erie Canal) south to South Street, listed on the National Register in 2018. Its buildings span the canal and railroad years from about 1825, the boom after the Civil War and the early 1900s, and the Urban Renewal projects of 1957 to 1972. '
  'Most of the city\'s first congregations are still inside it, among them the Westminster Moriah Olivet Presbyterian Church (1854, William Ellis), Grace Episcopal Church (1856–60, Richard Upjohn) and St. John\'s Catholic Church (1869–72); the Masonic Temple at 251 Genesee Street went up in 1897–98 beside the Fort Schuyler and New Century clubs.',
  'Walk Genesee Street for Greek Revival, round-arched, Romanesque, classical and Art Deco fronts in stone and brick, the churches named above and the Masonic Temple at 251 Genesee. The district also takes in the 1960s and 1970s Urban Renewal blocks at its edges. Interiors not checked.',
  accn='Public city streets; the buildings are privately and publicly owned, look from the sidewalks. Street parking and city lots downtown.',
  links=[['Downtown Genesee Street Historic District (National Register record and form)','https://npgallery.nps.gov/AssetDetail/NRIS/100002668']],
  brick='?'),
N('chenango-canal-lock-feeder-norwich','Chenango Canal lock and feeder pond (marker)','Norwich','scho','canal','marker',42.46156,-75.56537,'area','view','drive','canal','',
  'A Bicentennial marker of 1976 on Route 12 south of Norwich says that east of the road are the remains of a lock and a feeder pond of the Chenango Canal, where it passed through farm country.',
  'The marker on the east side of Route 12 heading north. The lock remains are said to lie east of the road; their exact spot was not found and their state was not checked.',
  accn='State Route 12, on the right heading north. The ground east of the road is not known to be public: look from the roadside. Pull well off the highway.',
  links=[['Chenango Canal marker (HMdb)','https://www.hmdb.org/m.asp?m=92595']],
  brick='?', conf='mixed'),
]

PIN_NOTES={
 'four-freedoms-monument-evansville':'Clio\'s map point for 200 SE Riverside Drive, on the street; on the aerial a round plaza about 100 m south on the riverbank may be the monument, not confirmed, so the pin was left.',
 'coffee-run-mission-cemetery-hockessin':'The marker at the cemetery gate, as HMdb gives it (39° 46.132\' N, 75° 39.561\' W).',
 'downtown-genesee-street-historic-district-utica':'The National Register point for the district; the district runs along Genesee Street.',
 'chenango-canal-lock-feeder-norwich':'The marker\'s position as HMdb gives it; the lock itself was not located.',
}
