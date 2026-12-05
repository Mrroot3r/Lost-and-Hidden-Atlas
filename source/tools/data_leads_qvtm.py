# December 5, 2026: six places taken from the leads queue (two names heard in walk-through videos, two rows of the
# leads list and two notes' leads), each checked in sources opened for this batch: Wikipedia read as raw text, the
# Park Service's records and the Fort Mackenzie Register form, the Yale University Art Gallery's visit page, the
# First Presbyterian Church of Dallas's own page, the Georgia Historical Society's marker page and Emory's Historic
# Rural Churches collection page for Bethany, SAH Archipedia and Mississippi State University's news page for the
# Stone mill, and the VA's page for the Sheridan hospital. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_qvtm','label':'Leads: a club, an army post, a gallery bridge, two churches and a cotton mill','added':'2026-12-05 16:49'}

PLACES=[
N('athletic-club-of-columbus','Athletic Club of Columbus','Columbus','oh','civic','standing',39.96278,-82.99694,'exact','view','walk','','1915–',
  "A private social and athletic club founded in 1912 as a men's club for prominent Columbus people. It met first in the Atlas Building and moved in 1915 into this six-storey clubhouse on East Broad Street, designed by Richards, McCarty & Bulford of Columbus with Frank Packard as advisory architect, in a Spanish Renaissance Revival manner. The plan held billiard and grill rooms, dining rooms, a library, bedrooms, a swimming pool, squash courts, a gymnasium, a running track and a roof garden; women had their own entrance on the west side. The club began admitting women members in the 1980s, and the building was listed on the National Register in 2011.",
  look="A six-storey club building of brick and terracotta with windows along three sides, facing East Broad Street a block from the Statehouse. Inside is a members' club: interior not checked.",
  hook="A 1915 men's club with a pool, a running track and a separate door for women.",
  accn="A private members' club at 136 East Broad Street (Wikipedia; National Register record). Look from the public sidewalk; downtown street and garage parking.",
  links=[W('Athletic Club of Columbus'),
         L('National Register record: Athletic Club of Columbus','https://npgallery.nps.gov/AssetDetail/NRIS/11000711')],
  conf='',brick='?',hours='',
  arch='Richards, McCarty & Bulford; Frank Packard',archw="National Register record (architects: Richards, McCarty & Bulford; Packard, Frank); Wikipedia calls Packard the advisory architect.",
  th=None,thn=None,apart='columbus-club-benjamin-smith-house: a different club in a different building, 100 m away'),
N('fort-mackenzie-sheridan-wy','Fort Mackenzie (Sheridan VA Medical Center)','Sheridan','wy','fort','standing',44.82738,-106.98570,'site','view','drive','','1898–',
  "An army post set up in 1898 on a terrace above Soldier Creek on the edge of Sheridan, named for Colonel Ranald S. Mackenzie. Its first garrison of one officer and twenty men arrived in June 1899; it peaked at 601 men in 1911 and was abandoned in November 1918. From the early 1920s it became a veterans' hospital, and the Veterans Administration still runs it as the Sheridan VA Medical Center. Wikipedia notes the post was seen as a pork-barrel project after Wyoming statehood rather than a military need.",
  look="About seventy buildings in two north-south rows and along a fishhook-shaped road (Register form, 1981). Two-thirds date from the post's first decade: offices, quarters, wards, warehouses and shops, plainly built of red brick in a neo-classical manner with colonnades and porticos; the later hospital buildings were built to match. Lawns and evergreen and cottonwood trees planted from the 1920s. Interiors are a working hospital: not checked.",
  hook="A 1898 army post that has been a veterans' hospital for a hundred years.",
  accn="A working VA hospital at 1898 Fort Road, run by the Department of Veterans Affairs (VA page). The VA page says to contact the facility to confirm current visitor rules. Look from the hospital roads as a visitor would; respect patients and staff, and do not go into buildings without business there.",
  links=[W('Fort Mackenzie'),
         L('National Register record: Fort MacKenzie','https://npgallery.nps.gov/AssetDetail/NRIS/81000612'),
         L('VA: Sheridan VA Medical Center','https://www.va.gov/sheridan-health-care/locations/sheridan-va-medical-center/')],
  conf='',brick='yes',bcol='red',hours='',
  th=None,thn=None),
N('old-yale-art-gallery-high-street-bridge','Old Yale Art Gallery, Street Hall and the bridge over High Street','New Haven','ctsw','civic','standing',41.3083,-72.9302,'site','open','walk','','1866–1928',
  "Yale's art gallery grew in two older buildings before its modernist wing. Street Hall, designed by Peter Bonnett Wight in a neo-Gothic manner after 13th-century Venetian palaces, opened in 1866 as the Yale School of the Fine Arts with galleries on its upper floor; they are the oldest rooms still used by the gallery. In 1928 a new gallery by the university architect Egerton Swartwout was finished across High Street, a deliberate mix of Romanesque, Gothic and Classical features with cornices, a pitched slate roof and big windows in stone arches, and it was joined to Street Hall by an enclosed bridge over High Street. It became known as the Old Yale Art Gallery after Louis Kahn's modern addition of 1953.",
  look="The enclosed bridge spanning High Street between Street Hall and the 1928 gallery, the Gothic front of Street Hall, and the arched windows and slate roof of the Swartwout building. The gallery is free and open to all; the Kahn building next door is the modern part.",
  hook="A Gothic bridge over a city street that joins two halves of America's oldest university art museum.",
  accn="Yale University Art Gallery, entrance at 1111 Chapel Street. Free and open to the public (gallery's visit page); closed Mondays and on New Year's Day, July 4, Thanksgiving, Christmas Eve and Christmas Day. The bridge can be seen from the High Street sidewalk at any time. Metered street parking and city garages.",
  links=[W('Yale University Art Gallery'),
         L('Yale University Art Gallery: Visit','https://artgallery.yale.edu/visit')],
  conf='',brick='?',hours='Tuesday to Friday 10 a.m. to 5 p.m. (Thursday to 8 p.m., September to June); Saturday and Sunday 11 a.m. to 5 p.m.; closed Monday',
  arch='Peter Bonnett Wight; Egerton Swartwout',archw="Wikipedia: Street Hall designed by Peter Bonnett Wight; the 1928 building by Yale University architect Egerton Swartwout.",
  th=None,thn=None),
N('first-presbyterian-church-dallas','First Presbyterian Church of Dallas','Dallas','tx','worship','standing',32.77939,-96.79355,'exact','open','walk','','1911–',
  "The congregation was founded on February 3, 1856, the first Southern Presbyterian church in Dallas, and met in homes, a blacksmith shop, a lumber yard and the courthouse before building at Elm and Ervay in 1873 and at Harwood and Main in 1882, the first brick church in Dallas. The present sanctuary and educational building at Harwood and Wood were built in 1911–12 by the Alex Watson Construction Company to a Greek Revival design by C. D. Hill & Company and opened on March 2, 1913. The Children's Medical Center began as a clinic in its basement in 1921, and the Stewpot ministry for the homeless began here in 1975. It is a Dallas Landmark and part of the Harwood Street Historic District.",
  look="A Greek Revival church with a green dome (seen on the aerial), whose entrances on Harwood and Wood Streets are flanked by monolithic Corinthian columns, the first in Dallas, each shipped from Indiana on its own flatcar. The walls keep their original pictorial art-glass windows, made by the Kansas City Stained Glass Works in 1912. Inside, a modified Akron plan: a semicircular sanctuary with curved seating opening to classrooms.",
  hook="Columns that each needed a flatcar of their own, and the basement where a children's hospital began.",
  accn="A working church at 1835 Young Street, Dallas (church's own page). Visitors are welcome at Sunday worship; at other times look from the street. Downtown street and garage parking.",
  links=[W('First Presbyterian Church of Dallas'),
         L('First Presbyterian Church of Dallas','https://www.fpcdallas.org/')],
  conf='',brick='?',hours='Sunday worship 8:30, 10 and 11 a.m.',
  arch='C. D. Hill & Company',builder='Alex Watson Construction Company',archw="Wikipedia: built 1911–12 by the Alex Watson Construction Company; the Greek Revival church edifice designed by C. D. Hill & Company.",
  th=None,thn=None),
N('bethany-presbyterian-church-greene-ga','Bethany Presbyterian Church','near Union Point','ga','worship','standing',33.55616,-83.01562,'site','view','drive','','1872–',
  "Organized in 1786, the first church in Greene County, Georgia, and one of the oldest Presbyterian churches in the backcountry. Its first church was a brush arbor, then a log church that members built together, posting a guard outside during services; a better church built after 1800 was torn down in 1872 and replaced by the present sanctuary. In 1886 the Presbytery of Augusta tried Dr. James Woodrow, uncle of Woodrow Wilson and later president of the University of South Carolina, here on a charge of heresy for teaching a form of evolution; he was found not guilty, four decades before the Scopes trial. Moses Waddell's first school was here, and the church inspired Thomas E. Watson's \"Bethany\".",
  look="The 1872 country sanctuary on Bethany Church Road, photographed for Emory's Historic Rural Churches archive between 2012 and 2025, and a Georgia Historical Society marker. Interior and burying ground not checked.",
  hook="A country church where an uncle of Woodrow Wilson was tried for teaching evolution in 1886.",
  accn="On Bethany Church Road near Union Point (marker page). Whether services are still held was not checked; look from the road and the marker.",
  links=[L('Georgia Historical Society: Bethany Presbyterian Church marker','https://www.georgiahistory.com/?p=33488'),
         L('Emory Pitts Library: Bethany Presbyterian (Greene County, Ga.)','https://digital.pitts.emory.edu/s/digital-collections/item-set/32368')],
  conf='',brick='?',hours='',
  th=None,thn=None),
N('john-m-stone-cotton-mill-starkville','John M. Stone Cotton Mill (The Mill at MSU)','Starkville','ms','industry','standing',33.45722,-88.8025,'site','view','drive','','1902–',
  "A cotton mill built in 1902 under a state law that encouraged private money into such mills, named for John Marshall Stone, second president of Mississippi A&M College, and designed by Stewart W. Cramer. James W. Sanders bought it in 1911 for his statewide group of mills, and it ran until 1962. Mississippi State University bought it a few years later, renamed it the E. E. Cooley Building and used it for almost fifty years for its physical plant. Rehabilitated by Dale Partners Architects in 2014–2015, it reopened as The Mill at MSU, a conference centre and offices, and since 2025 it has also been the home of the university's Division of Development and Alumni.",
  look="A two- and three-storey brick and heavy-timber mill with rows of big windows, thirty bays wide in its first part, with its four-storey front tower that held a stair and a water tank; an eastern wing of about 1920 and a western addition of about 1940. The powerhouse that once stood behind it is not mentioned as standing.",
  hook="A 1902 cotton mill that became a university's workshops and then its front door.",
  accn="Owned by Mississippi State University, at 600 Russell Street (SAH Archipedia; university news page). A conference centre and offices: look from Russell Street and the grounds; inside only for events. Parking on site, not checked.",
  links=[W('John M. Stone Cotton Mill'),
         L('SAH Archipedia: The Mill (J. M. Stone Cotton Mill)','https://archipediavm.upress.virginia.edu/buildings/MS-02-CH16'),
         L('Mississippi State University: Historic Mill at MSU dedicated home of Division of Development and Alumni','https://www.msstate.edu/newsroom/article/2025/04/historic-mill-msu-dedicated-home-division-development-and-alumni')],
  conf='',brick='?',hours='',
  arch='Stewart W. Cramer',archw="SAH Archipedia: designed by Stewart W. Cramer (1902); rehabilitated by Dale Partners Architects (2014–2015).",
  th=None,thn=None),
]

PIN_NOTES={
 'athletic-club-of-columbus':'Wikipedia article coordinate for 136 East Broad Street; on the aerial it is on a downtown building on the block.',
 'fort-mackenzie-sheridan-wy':'ArcGIS PointAddress for 1898 Fort Road, the hospital address; the campus spreads round it.',
 'old-yale-art-gallery-high-street-bridge':'Placed on High Street between Street Hall (OpenStreetMap) and the gallery at 1111 Chapel Street (address lookup), where the bridge crosses.',
 'first-presbyterian-church-dallas':'ArcGIS PointAddress for 1835 Young Street fell on the flat-roofed building beside the church; moved 44 m north onto the green dome seen on the aerial, by the Wikipedia coordinate.',
 'bethany-presbyterian-church-greene-ga':'OpenStreetMap place of worship mapped as Bethany Presbyterian Church on Bethany Church Road.',
 'john-m-stone-cotton-mill-starkville':'Wikipedia article coordinate; on the aerial it falls on the long white-roofed mill building.',
}
