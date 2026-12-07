# Leads settled from the queue, December 7, 2026 (tools/leadq.py). Each place read in its own sources, named in its links.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_spzh','label':'Leads settled, December 2026 (spzh)','added':'2026-12-07 02:50'}

NPS='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[
N('united-illuminating-building-new-haven','United Illuminating Company Building','New Haven','ctsw','civic','standing',41.30548,-72.92794,'site','view','walk','','1909–',
  'Headquarters of the United Illuminating Company, the electric company formed in 1899 out of New Haven\'s first lighting firms. Yale\'s New Haven building archive gives 1909 and the architect R. W. Foote; Lost New England has the company moving in about 1910 and names the New Haven firm Foote & Townsend. Built two storeys high, it gained a third floor and a wing about 1916. The company moved a block south in 1940 and the building became a bank, and later a run of bars and restaurants.',
  'A small, richly decorated Renaissance Revival front of marble and terra cotta on the northwest corner of Temple and Crown Streets, across from the Green. The big cornice over the second floor is the original top; the plainer one above it belongs to the 1916 storey. It is in the Chapel Street Historic District on the National Register. Interior not checked.',
  '',
  'Privately owned, at 124 Temple Street; look from the sidewalk. Yale\'s archive (2018) lists a restaurant in it; whether one is there now was not checked. Street parking and downtown garages; fees not checked.',
  [L('Lost New England: United Illuminating Company Building','https://lostnewengland.com/?p=16541'),
   L('New Haven Building Archive (Yale): 124 Temple Street','https://nhba.yale.edu/building?id=215')],
  conf='mixed',brick='?',arch='Foote & Townsend',archw='Lost New England: designed by the New Haven firm of Foote & Townsend; Yale\'s New Haven Building Archive gives the architect as R. W. Foote'),

N('hubbell-house-mantorville','Hubbell House','Mantorville','mn','hotel','standing',44.06700,-92.75489,'exact','open','walk','hotels','1856–',
  'John Hubbell opened a two-room log inn in Mantorville in 1854, the year the town was founded, a stop on the stage road west from the Mississippi. In 1856 he put up the present three-storey building of local limestone in its place (SAH Archipedia gives 1855 to 1856). It became a saloon and stopping place; Paul Pappas bought it in 1946 and made it a restaurant, which it still is. It is in the Mantorville Historic District on the National Register.',
  'Three storeys of rough local limestone laid in random ashlar, with flat stone lintels over the windows on the west and south fronts. The restaurant says the worn stone threshold at the southwest corner is the original saloon door, and that old papers and objects are shown in its Senator Ramsey, Pappas, Old Hubbell and Stagecoach rooms. Diners may go in.',
  '',
  'A working restaurant on North Main Street (Highway 57); its own site says it is closed Mondays and Tuesdays and takes reservations. Street parking in town; not checked further.',
  [W('Hubbell House'),L('The Hubbell House: history','https://www.hubbellhouserestaurant.com/history'),
   L('The Hubbell House (restaurant)','https://www.hubbellhouserestaurant.com/'),
   L('SAH Archipedia: Hubbell House','https://sah-archipedia.org/node/15563')],
  conf='mixed',brick='?',hours='Wednesday to Sunday; closed Mondays and Tuesdays (times not given on its own page)',
  apart='dodge-county-courthouse-mantorville: the county courthouse is a separate building up the street'),

N('central-louisiana-state-hospital-dairy-barn','Central Louisiana State Hospital Dairy Barn','Pineville','la','inst','standing',31.33361,-92.44083,'site','view','drive','','1923–',
  'A dairy barn for the state hospital\'s herd, completed in 1923 to designs by Joseph H. Carlin, who died that November. The Register form calls it an architectural folly: a midwestern dairy barn turned into a show piece, with a curved gambrel roof, oversized vent stacks and a Serlian (three-part arched) attic vent, a barn designed by an architect, which is rare in Louisiana. Cattle went from it to their pasture through a tunnel under the old Highway 71; the dairy stopped in the late 1950s when Buhlow Lake was made, and the barn was then used for storage and as a paint shop.',
  'A two-storey frame barn with one-storey wings on a knoll above Buhlow Lake. Listed among the state\'s most endangered sites in 2009; a volunteer group, Save the Dairy Barn at Buhlow Lake, has been restoring it since 2015 and had a new red shingle roof on it by May 2023. Interior not open.',
  '',
  'On Central Louisiana State Hospital land (Louisiana Department of Health); the hospital moved to new buildings in 2024, and who now looks after the old grounds was not found. Look from the public road; which road gives the best view was not checked.',
  [W('Central Louisiana State Hospital Dairy Barn'),L('National Register record',NPS+'86001078'),
   L('Rapides Parish Journal: new shingles, May 2023','https://rapidesparishjournal.com/2023/05/10/dairy-barn-gets-new-red-shingles-donations-needed-as-restoration-project-moves-toward-phase-2/'),
   L('National Barn Alliance: Saving the Dairy Barn at Buhlow Lake','https://www.barnalliance.org/?p=3545')],
  brick='no',arch='Joseph H. Carlin',archw='National Register record: architect Carlin, Joseph H.; the Rapides Parish Journal names Joseph Hermance Carlin',
  apart='central-louisiana-state-hospital-pineville-la: the barn stands apart from the old hospital campus, on its own knoll by Buhlow Lake'),

N('chester-waterside-station','Chester Waterside Station (The Wharf at Rivertown)','Chester','pae','industry','standing',39.82879,-75.38339,'site','view','walk','','1916–1981',
  'A coal-fired power station on the Delaware River, built by the Philadelphia Electric Company with its first section in 1916, designed by the architect John T. Windrim and the engineer William C. L. Eglin with Beaux-Arts fronts; a turbine hall annex followed in 1939 to 1942. PECO left the plant in 1981. After a cleanup the developer turned the 400,000-square-foot building into offices, The Wharf at Rivertown, and opened the site\'s half mile of riverfront to the public.',
  'The boiler house with its coal towers, the turbine hall and the switch house, with Beaux-Arts fronts; on the same ground a two-storey red brick machine shop of 1925, made into an indoor sports training space in 2016. On the National Register since 2007, and recorded in photographs and drawings by the Historic American Engineering Record. Interior is private offices.',
  '',
  'Private offices at 2501 Seaport Drive; Pennsylvania\'s brownfield report says the redevelopment opened the riverfront and a river walk to the public. Look from Seaport Drive and the river walk. Parking not checked.',
  [W('Chester Waterside Station of the Philadelphia Electric Company'),L('National Register record',NPS+'07000467'),
   L('Pennsylvania DEP: The Wharf at Rivertown','https://files.dep.state.pa.us/environmentalcleanupbrownfields/BrownfieldRedevelopment/BrownfieldRedevelopmentPortalFiles/success_stories/2022/The%20Wharf%20at%20Rivertown.pdf')],
  brick='some',arch='John T. Windrim',archw='National Register record: architects Windrim, John T. and Eglin, William C.L. (Wikipedia: Eglin was the engineer)'),

N('michigan-league-ann-arbor','Michigan League (Lydia Mendelssohn Theatre)','Ann Arbor','mi','inst','standing',42.27932,-83.73759,'exact','open','walk','','1927–1929',
  'The University of Michigan\'s union building for women. Ground was broken on June 18, 1927, the building opened on May 4, 1929 and was dedicated on June 14, 1929. It was designed by Pond and Pond, Martin and Lloyd, the firm that had done the Michigan Union, and built by Lovering and Longbotham.',
  'Five floors of soft red brick with white stone trim on North University Avenue: a central tower block with lounges and a concourse, a wing of dining rooms and a ballroom, and the Lydia Mendelssohn Theatre in the north wing, with a walled garden court on the east. The university\'s page speaks of its stained glass windows. The building is open to visitors; hours change by day.',
  '',
  'University of Michigan, 911 North University Avenue. The building\'s page gives no fixed hours; it lists a desk number for the day\'s hours.'+' The university\'s own lots need a permit; park in a downtown structure and walk. Fees not checked.',
  [L('Bentley Historical Library: Michigan League / Lydia Mendelssohn Theater','https://bentley.umich.edu/legacy-support/campus_tour/michiganleague.php'),
   L('University Unions: the Michigan League','https://uunions.umich.edu/league'),
   L('Ann Arbor District Library wiki: Pond Brothers','https://localwiki.org/ann-arbor/Pond_Brothers')],
  brick='yes',bcol='red',hours='?',arch='Pond and Pond, Martin and Lloyd',builder='Lovering and Longbotham',
  archw='Bentley Historical Library campus tour: architects Pond and Pond, Martin and Lloyd; construction by Lovering and Longbotham'),

N('endicott-batteries-fort-wadsworth','Endicott batteries, Fort Wadsworth (Battery Catlin and others)','Fort Wadsworth','nyc','fort','ruins',40.60669,-74.05646,'area','public','walk','forts','1890–1910',
  'Concrete gun batteries built round Fort Wadsworth from the 1890s to about 1910 after the Endicott Board of 1885 set out to modernise the country\'s harbour defences. The Park Service lists twelve: Duane, Ayers, Richmond, Barry, Upton, Dix, Mills, Hudson, Barbour, Turnbull, Bacon and Catlin, armed with disappearing guns of 6 to 12 inches and rapid-fire guns. After the First World War anti-aircraft guns were added.',
  'Empty concrete gun emplacements scattered across the fort grounds. The Park Service names Battery Catlin, on the tour route beside North Weed Road, as one of them; OpenStreetMap also marks Battery Duane near Tompkins Street, Battery Barbour on South Weed Road and Battery Hudson on the shore road. Which of the others can be walked up to was not checked.',
  '',
  'Gateway National Recreation Area (National Park Service). Fort Wadsworth is open daily 6 a.m. to 9 p.m.; the visitor center Saturday and Sunday 10 a.m. to 4 p.m. The S51 bus from the St. George ferry terminal stops at the park entrance on Bay Street.',
  [L('NPS: Fort Wadsworth\'s Endicott Era Defenses','https://home.nps.gov/gate/learn/historyculture/ftwadsworthendicott.htm'),
   L('NPS: Battery Catlin','https://www.nps.gov/places/battery-caitlin.htm'),
   L('NPS: Fort Wadsworth (hours)','https://www.nps.gov/gate/learn/historyculture/fort-wadsworth.htm')],
  brick='no',hours='Grounds daily 6 a.m. to 9 p.m.; visitor center Saturday and Sunday 10 a.m. to 4 p.m.',
  apart=['battery-weed-fort-wadsworth: Battery Weed is the 1845 to 1861 masonry fort at the water; these are the later concrete batteries on the grounds',
         'fort-tompkins-staten-island: Fort Tompkins is the 1847 to 1861 masonry fort on the hill; these are the later concrete batteries']),
]

PIN_NOTES={
 'united-illuminating-building-new-haven':'Address lookup of 124 Temple Street (the address in Yale\'s building archive); the building is on the northwest corner of Temple and Crown Streets.',
 'hubbell-house-mantorville':'Address lookup of 502 North Main Street, the restaurant\'s address; Wikipedia gives 44.06686, -92.755.',
 'central-louisiana-state-hospital-dairy-barn':'Wikipedia coordinate; on the aerial the pin sits on a large red-roofed barn on a knoll beside the highway.',
 'chester-waterside-station':'Moved onto the large power-station building seen on the leaf-off aerial near the Wikipedia coordinate (39.82917, -75.38389); an address lookup of 2501 Seaport Drive fell on the Commodore Barry Bridge, about 700 m north-east.',
 'michigan-league-ann-arbor':'Address lookup of 911 North University Avenue.',
 'endicott-batteries-fort-wadsworth':'OpenStreetMap point of Battery Catlin; the other batteries are spread over the fort grounds, so the pin marks one of a group.',
}
