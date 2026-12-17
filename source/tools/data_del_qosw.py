# Delaware County, New York: National Register listings and reservoir works the Atlas did not yet have, round Delhi,
# Downsville and the Pepacton, Margaretville, Fleischmanns and Arkville, Kelly Corners, Bovina, Bloomville, West Meredith,
# Franklin and Sidney, and the covered bridge that was carried out of Shavertown before the Pepacton drowned it.
# Read from Wikipedia (raw text), the National Register records and two Register forms (Maxbilt Theatre, McNaught Family
# Farm) through NPGallery, the New York State Covered Bridge Society and coveredbridges.net pages for the Lower Shavertown
# bridge, After the Final Curtain and Cinema Treasures for the Maxbilt, the Historical Society of the Town of Middletown's
# Kelly Corners page and its Hubbell Homestead marker on HMdb, and Construction Equipment Guide on the Downsville Dam.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'del_qosw','label':'Delaware County, New York','added':'2026-12-17 18:15'}

PLACES=[
N('lower-shavertown-bridge-methol','Lower Shavertown Covered Bridge (Campbell\'s Bridge)','Methol','cat','landmark','standing',41.92337,-75.01307,'exact','ask','drive','drowned','1877',
  'Anson Jenkins and Augustus Neidig built this short covered bridge in 1877 in the hamlet of Shavertown, where it crossed Lower Beech Hill Brook. When New York City\'s Pepacton Reservoir was about to drown Shavertown, Carl Campbell of Roscoe bid $1,000 for it in 1953 and moved it here in the late summer of 1954 to be the entrance to his hunting grounds, so for a time it was called Campbell\'s Bridge. It now crosses Trout Creek at Methol, in the town of Hancock, and was listed on the National Register in 1999.',
  look='A single 32-foot span with a gabled roof and plank sides, framed with a Town lattice truss. On July 10, 2001 a loaded fuel truck broke through the deck into the creek bed (nobody was hurt); the new floor rests on two steel I-beams with oak planks, so the truss no longer carries the bridge and the Covered Bridge Society now counts it as a historic stringer. The bridge is one of the few things left from Shavertown.',
  hook='Bought for $1,000 and carried out of a village before the water came.',
  accn='Privately owned; the owner uses it for private traffic. The New York State Covered Bridge Society says visitors are usually given permission to see it if they ask politely, and asks people not to trespass: ask first, or look from the public road. On Methol Road in the town of Hancock, north of Roscoe by way of County Route 96 and Tennanah Lake (the Society\'s directions).',
  links=[W('Lower Shavertown Bridge'), NR('99000504','Lower Shavertown Covered Bridge'), L('New York State Covered Bridge Society: Lower Shavertown','https://www.nycoveredbridges.org/?p=183'), L('Covered Bridges: Lower Shavertown','https://coveredbridges.net/new-york-bridges/lower-shavertown')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  builder='Anson Jenkins; Augustus Neidig', archw='National Register record (Jenkins, Anson; Neidig, Augustus) and the New York State Covered Bridge Society (built by Anson Jenkins and August Neidig)'),

N('mcarthur-martin-barn-bloomville','McArthur-Martin Hexadecagon Barn (sixteen-sided barn)','Bloomville','cat','landmark','standing',42.37157,-74.77898,'site','view','drive','','1883',
  'A sixteen-sided dairy barn built in 1883 on a hill farm above Bloomville: a three-storey frame barn about 100 feet across, near enough to round to be counted among the round barns. The listing takes in the sixteen-sided barn, a calf wing and driveway, the ramp up to the upper floor on a stone embankment, two round silos and a later frame addition. It was listed on the National Register in 1984.',
  look='The many-sided barn with its two round silos and the stone-walled ramp to the upper floor. On the leaf-off state aerial the barn\'s grey roof looks ragged and broken beside the two round silos; its present condition was not checked in any source. Interior not checked.',
  hook='A barn with sixteen sides and a hundred feet across, on a Catskill hill farm.',
  accn='On McArthur Hill Road, a private farm: look from the road and do not go onto the land. No parking area; pull off only where it is safe.',
  links=[W('McArthur-Martin Hexadecagon Barn'), NR('84002237','McArthur-Martin Hexadecagon Barn')],
  conf='mixed', th=None, thn=None, brick='no', hours='',
  arch='John W. McArthur; John Muir', archw='National Register record, architect/builder field: McArthur, John W.; Muir, John'),

N('maxbilt-theatre-fleischmanns','Maxbilt Theatre','Fleischmanns','cat','civic','standing',42.15639,-74.53056,'exact','view','walk','','1929',
  'The New Mountain Casino of 1910 stood here until it partly burned, and its remains were burned off in March 1929. Max Silberman, a Russian Jewish immigrant who came to Fleischmanns in 1912 and became one of the biggest property dealers of the resort country, put up the Maxbilt in its place; it opened over the Fourth of July weekend of 1929 with a prize fight, then showed first-run talking pictures with the latest Western Electric sound, and held boxing, beauty pageants and stage shows. It was later the Whipple Theatre (about 1940) and the Onteora (from 1950), declined with the resorts and closed in the early 2000s; several plans to reopen it have come to nothing.',
  look='A two-storey brick front with corbelled brickwork, a recessed entrance under the marquee, glass storefronts either side and apartments above, and a vertical "Maxbilt" sign put up in 2018; behind it the long auditorium of brick, concrete block and stucco. The Register form (2014) found the Art Deco painting, bas-reliefs, light fixtures and fabrics inside nearly complete, with water damage from the roof. Closed: interior not open.',
  hook='A 1929 talkie house in a Catskill resort village, its Art Deco hall shut and waiting.',
  accn='The Register form names the Village of Fleischmanns as owner (2014); present owner not checked. On Main Street (NY 28 business route) in the village: look from the sidewalk. Street parking.',
  links=[W('Maxbilt Theatre'), NR('14001019','Maxbilt Theatre'), ['National Register form: Maxbilt Theatre','https://npgallery.nps.gov/GetAsset/a6849a47-da4b-4835-b340-53195b9e2b46'], L('After the Final Curtain: The Maxbilt Theatre (2026)','https://afterthefinalcurtain.net/2026/05/26/the-maxbilt-theatre-fleischmanns-ny/'), L('Cinema Treasures: Fleischmanns Theater','https://www.cinematreasures.org/theaters/2921')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('pakatakan-colony-arkville','Pakatakan Artists Colony','Arkville','cat','town','standing',42.1425,-74.625,'area','view','drive','','1886–1930',
  'In 1886 the landscape painter John Francis Murphy persuaded Peter F. Hoffman, an Arkville businessman, to build the Hoffman House, a hotel for artists, on the mountainside above the Ulster and Delaware Railroad. Painters of the Catskill Mountain School followed, among them Alexander Wyant, George Smillie, Parker Mann and Edward Loyal Field, and built studios and summer houses round the Pakatakan Lodge. The district, listed in 1989, holds 33 buildings from 1886 into the 1960s; Wikipedia says the name Pakatakan, the mountain\'s, is believed to mean "meeting of the waters".',
  look='Shingled studios and cottages of 1886 to 1930 with steep roofs, open eaves, brick fireplaces and big many-paned studio windows facing the view, set into the hillside. Private houses: interiors not open.',
  hook='Where the Catskill painters built their own studios in the woods.',
  accn='Private homes on the hillside near the junction of NY 28 and Dry Brook Road at Arkville. Look from the public road only; do not walk onto the lots. Pin is the Register list\'s point for the district.',
  links=[W('Pakatakan Artists Colony Historic District'), NR('89000046','Pakatakan Artists Colony Historic District')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('first-presbyterian-delhi','First Presbyterian Church, Delhi','Delhi','cat','worship','standing',42.27444,-74.92194,'site','view','walk','','1880–1882',
  'A large frame church on a cut-stone foundation, designed by Isaac G. Perry, the Binghamton architect best known for the State Capitol, and built in 1880 to 1882. The Register record gives later significant years of 1908 and 1910 and names A. M. Meeker among others beside Perry. It was listed on the National Register in 2006.',
  look='A big Victorian wooden church on a stone base on Clinton Street, a block from the courthouse square. Interior not checked.',
  hook='',
  accn='On Clinton Street in the village of Delhi. Whether a congregation still worships here, and service times, not checked: look from the street. Street parking.',
  links=[W('First Presbyterian Church (Delhi, New York)'), NR('05001616','First Presbyterian Church')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Isaac G. Perry', archw='Wikipedia (designed by Isaac G. Perry) and the National Register record (Perry, Isaac G.; Meeker, A.M., et al.)'),

N('delhi-post-office','Delhi Post Office and its Down-Rent War mural','Delhi','cat','civic','standing',42.27800,-74.91772,'exact','view','walk','','1938–1940',
  'One of the post offices of the 1930s drawn in the office of the Supervising Architect of the Treasury under Louis A. Simon, built in 1938 in the Colonial Revival style. Inside is a mural of 1940 by Mary Earley, "Down-Rent War, Around 1845". It was listed on the National Register in 1988.',
  look='A one-storey brick building on a stone water table, its front under a copper-clad gable with a square cupola, flat-topped, with Doric pilasters and round-arched vents on each face. The mural is inside. Whether it is still the post office, and its hours, not checked.',
  hook='A New Deal mural of the tenant farmers\' rent war, in a small-town post office.',
  accn='10 Court Street, Delhi, beside the courthouse square. Look from the street; the inside, if it is still a working post office, is open in its own hours (not checked). Street parking.',
  links=[W('United States Post Office (Delhi, New York)'), NR('88002477','US Post Office--Delhi')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Louis A. Simon', archw='Wikipedia (designed by the Office of the Supervising Architect of the Treasury, Louis A. Simon) and the National Register record (Simon, Louis A.)'),

N('union-free-school-downsville','Union Free School, Downsville','Downsville','cat','civic','standing',42.08306,-74.99806,'site','view','drive','','1903–1906',
  'Downsville\'s school, built in 1903 to 1906 to designs by Andrew J. Fairbanks: a big T-shaped frame building on a raised base of concrete and bluestone. It was listed on the National Register in 2004; Wikipedia counts it among the county\'s defunct schools.',
  look='The main block is two and a half storeys under a hipped roof with an ornamental belfry. Present use and interior not checked.',
  hook='',
  accn='At 218 NY 206 in Downsville. Owner and present use not checked: look from the road.',
  links=[W('Union Free School (Downsville, New York)'), NR('04001345','Union Free School')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Andrew J. Fairbanks', archw='National Register record (architect Fairbanks, Andrew J.)'),

N('first-presbyterian-margaretville','First Presbyterian Church of Margaretville','Margaretville','cat','worship','standing',42.14926,-74.65173,'exact','open','walk','','1894',
  'The congregation was formed in 1891, partly for New Kingston farmers who had retired to the village, met first in the Baptist church, chose this lot on what was then Doolittle Avenue in 1892 and finished the church in 1894. Wikipedia, from the Register form, says the design is very close to one in a pattern book of Benjamin Price designs, and the tower an exact copy of the one at St. Mark\'s Baptist Church in Highland Falls. A Sunday school wing was added at the back in 1964; otherwise little has changed. It is now the Margaretville New Kingston Presbyterian Church.',
  look='A clapboarded church on a rusticated stone foundation, with fish-scale shingles in the gables, trefoil vergeboards, and a square corner bell tower with lancet balustrades, pinnacles and a crocketed spire. Inside, an "open plan" auditorium: curved pews in three sets with radiating aisles, beadboard walls, a low platform, and what seem to be the original Eastlake chairs and communion table, under stained glass with Bible, cross and dove motifs.',
  hook='',
  accn='At Orchard and Mountain Streets in the village, with a parking lot on the Mountain Street side (Wikipedia). An active congregation; service times not checked.',
  links=[W('First Presbyterian Church of Margaretville'), NR('04000348','First Presbyterian Church of Margaretville')],
  conf=None, th=None, thn=None, brick='no', hours='?'),

N('hubbell-homestead-kelly-corners','Hubbell Homestead and Kelly\'s Corners Cemetery','Kelly Corners','cat','landmark','standing',42.19105,-74.59796,'site','view','drive','','1848–2001',
  'Milow and Polly (Faulkner) Hubbell settled north of the crossroads at Kelly Corners in 1848, and the family has kept the homestead for more than 160 years. From its houses, barns and shops it has run a farm, a sawmill and cider mill, a building-supply business, car and bicycle dealerships and lately construction and equipment rental, with a freight siding and the passenger depot of the Ulster and Delaware Railroad. The listed district (2001) counts 19 old buildings, among them a dairy barn of 1858, a carriage house of the 1860s, a blacksmith shop of the 1880s, a hardware store and machine shop of 1884, a "Cornell approved" business outhouse of about 1910 and a powder magazine, and the cemetery, with about 150 burials from 1875 on.',
  look='A roadside cluster of farmhouses, barns, shops and sheds of the 1850s to the 1930s, with the Historical Society\'s Hubbell Homestead marker (2009) on the east side of NY 30 beside a water vat; the Kelly Corners (Eureka) Cemetery is nearby. The buildings are a family\'s working property: interiors not open.',
  hook='One family\'s farm, mill and store at a Catskill crossroads since 1848.',
  accn='Private, at 46174 NY 30 north of Kelly Corners; the marker is beside the highway. Look from the road. The Kelly Round Barn, where the Pakatakan Farmers Market meets, is about a kilometre north.',
  links=[W('Hubbell Family Farm and Kelly\'s Corners Cemetery'), NR('01000892','Hubbell Family Farm and Kelly\'s Corners Cemetery'), L('Historical Society of the Town of Middletown: Kelly Corners','https://mtownhistory.org/kelly-corners/'), ['HMdb: Hubbell Homestead','https://www.hmdb.org/m.asp?m=24676']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('west-meredith-cemetery','West Meredith Cemetery','West Meredith','cat','burial','standing',42.346667,-75.026667,'area','view','drive','cemeteries','1807',
  'The burying ground of a former Baptist congregation at West Meredith, where many of the town of Meredith\'s first settlers lie; the earliest stone is dated 1807. It was listed on the National Register in 2003.',
  look='Old headstones in a rural cemetery beside County Route 14. The Amos Bristol Tavern is about a kilometre away.',
  hook='',
  accn='Beside County Route 14 at West Meredith. Who keeps it and whether visitors may walk in not checked; look from the road.',
  links=[W('West Meredith Cemetery'), NR('03001119','West Meredith Cemetery')],
  conf=None, th=None, thn=None, brick='no', hours=''),

N('mcnaught-farm-bovina','McNaught Family Farm','Bovina','cat','landmark','standing',42.3000,-74.7418,'site','view','drive','','about 1817–1962',
  'John and Janet McNaught came from Dunbartonshire, Scotland, about 1817 with at least eight of their nine children, part of the Lowland Scottish movement out of a countryside being cleared and enclosed, and leased Lot 88 of the Hardenburgh Patent, 202 acres, in a valley of the Little Delaware. The family farmed it until Marshall McNaught died in 1962; then the land was cut into some forty lots. The Register listing (2019) keeps about 21 acres round the house.',
  look='A farmhouse of about 1870 that takes in a settlement-period wing of about 1820, the stone loading dock of a milkhouse, the banked stone foundations of the main barn and the horse barn of about 1870 (the outbuildings were lost soon after 1962), and part of the massive stone wall that bounded Lot 88. Private home: interior not open.',
  hook='A Scottish settlers\' farm whose barns are now stone foundations.',
  accn='Private, at 289 McNaught Hill Road where it meets the New Road, town of Bovina. Look from the road and do not go onto the land.',
  links=[NR('100004241','McNaught Family Farm'), ['National Register form: McNaught Family Farm','https://npgallery.nps.gov/GetAsset/e22f85b4-a97c-497f-91f5-d80d9ec1735c']],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('sidney-historic-district','Sidney Historic District','Sidney','cat','town','standing',42.31564,-75.39282,'area','public','walk','','1771 on',
  'The northern half of the village of Sidney, settled from about 1771, listed in 2013 with 906 buildings: Greek Revival to bungalow houses, the Johnston-Clum House (1798), the Smith-Cable house (1808) and Ezra Clark house (about 1820), the First Congregational Church of 1808, the Spencer Block and Fairbanks Building, the municipal building (1909), the library, the Elks lodge (about 1915), the high school (1929), the Methodist church (1931), the MacDonald Hose Company (1943), and Prospect Hill Cemetery. It also holds an archaeological site used from about 850 BC to 1400 AD.',
  look='Village streets of nineteenth- and early twentieth-century houses and civic buildings north of the railroad. The Pioneer Cemetery and the 1808 church, at Main and Bridge Streets, have their own entry.',
  hook='',
  accn='The streets are the Village of Sidney\'s public streets; the houses and most buildings are private. Street parking.',
  links=[W('Sidney Historic District'), NR('13000679','Sidney Historic District')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='sidney-pioneer-cemetery: the cemetery and church are one corner of this 906-building district'),

N('franklin-village-historic-district','Franklin Village Historic District','Franklin','cat','town','standing',42.34,-75.166111,'area','public','walk','','19th century',
  'The village of Franklin on the old Catskill Turnpike, listed in 1984 with 242 buildings: mostly houses, with three churches, twelve commercial buildings, an industrial building, five public buildings, four old cemeteries and a monument. One church, of board and batten, is said by Wikipedia to have been designed by Richard Upjohn and his son Richard M. Upjohn in 1865. The railroad passed Franklin by except for the Ontario and Western\'s Franklin Depot.',
  look='Federal and Italianate houses and churches along the village streets, with Stone Hall of the Delaware Literary Institute (its own entry) and Chapel Hall, home of the Franklin Stage Company.',
  hook='',
  accn='The streets are the Village of Franklin\'s public streets; the houses and most buildings are private. Street parking.',
  links=[W('Franklin Village Historic District'), W('Franklin (village), New York'), NR('84002220','Franklin Village Historic District')],
  conf=None, th=None, thn=None, brick='?', hours='',
  apart='franklin-stone-hall: Stone Hall is one building in this village district'),

N('downsville-dam','Downsville Dam (Pepacton Reservoir)','Downsville','cat','water','standing',42.07427,-74.96789,'site','view','drive','drowned','1950–1954',
  'New York City dammed the East Branch of the Delaware at Downsville to make the Pepacton Reservoir, its largest by volume, which drowned the hamlets of Arena, Pepacton, Shavertown and Union Grove and moved 974 people. A Walsh and Perini joint venture drove the river diversion tunnel and the concrete cut-off wall; the earth and rock dam itself went to four Massachusetts contractors (Carlo Bianchi, Central Construction, Munroe-Langstroth and G. L. Rugo) on a low bid of $17,902,275 opened January 17, 1950. The dam was finished in 1954 and the reservoir full in 1955.',
  look='A long earth and rock embankment across the valley above Downsville, with its spillway, and the reservoir behind it. The Downsville covered bridge is a little downstream in the hamlet.',
  hook='The dam that drowned four Catskill hamlets.',
  accn='A New York City Department of Environmental Protection works. See it from the public roads at Downsville (NY 30); whether people may walk or drive on the dam was not checked, and the reservoir has its own rules (no motor boats; tagged boats only).',
  links=[W('Pepacton Reservoir'), W('Downsville, New York'), L('Construction Equipment Guide: Downsville Dam keeps water flowing to New York City','https://www.constructionequipmentguide.com/throwback-thursday-downsville-dam-keeps-water-flowing-to-new-york-city/29226')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  builder='Carlo Bianchi & Co.; Central Construction Co.; Munroe-Langstroth Inc.; G. L. Rugo & Sons', archw='Construction Equipment Guide: the low bid of January 17, 1950 for the dam, by a joint venture of these four Massachusetts firms'),
]

PIN_NOTES={
 'lower-shavertown-bridge-methol':'coveredbridges.net position (N41 55.402 W75 00.784), beside the Register list point, and 2 m from an OpenStreetMap service-road bridge; the bridge is under trees on the aerial.',
 'mcarthur-martin-barn-bloomville':'The Register list point was in an empty field; moved about 90 m north-east onto a large grey roof beside two round silos on the leaf-off aerial, which match the listing\'s barn and two silos.',
 'maxbilt-theatre-fleischmanns':'The Register list point fell on an empty lot 180 m west; moved to the long dark-roofed building running back from Main Street at the OpenStreetMap point for Whipples Theatre (its old name), 30 m north of that point.',
 'pakatakan-colony-arkville':'Register list point for the district.',
 'first-presbyterian-delhi':'OpenStreetMap place of worship on Clinton Street (nom.py); it falls between buildings on the aerial, so prec site.',
 'delhi-post-office':'OpenStreetMap address point for 10 Court Street (nom.py).',
 'union-free-school-downsville':'Wikipedia point; the school could not be told from its neighbours on the aerial, so prec site.',
 'first-presbyterian-margaretville':'OpenStreetMap address point for 169 Orchard Street (nom.py).',
 'hubbell-homestead-kelly-corners':'OpenStreetMap address point for 46174 NY 30 (nom.py), 30 m from the HMdb marker position.',
 'west-meredith-cemetery':'Register list point; it falls in a field south of the road and no cemetery could be picked out on the aerial within 200 m, so prec area.',
 'mcnaught-farm-bovina':'Register list point.',
 'sidney-historic-district':'The Register list point was on the riverbank; moved 170 m east into the village streets (pix.py), prec area.',
 'franklin-village-historic-district':'Register list point for the district.',
 'downsville-dam':'OpenStreetMap dam line (nom.py); on the grassed face of the embankment on the aerial.',
}
