# Newburgh (Orange County) and Beacon (Dutchess County), New York, facing each other across Newburgh Bay: the City Club ruin
# by Downing and Vaux, the 1879-1880 state armory, the Crawford House museum, Downing Park, the 1930s post office, Vaux's
# Warren House and St. Thomas, New Windsor (1848) on the Newburgh side; on the Beacon side Withers's Eustatia, Trinity
# Methodist (Springfield Baptist), Tioronda (Craig House, now an inn), the DuBois house, the Nabisco carton plant (Dia
# Beacon), the Matteawan Manufacturing buildings (the Roundhouse), the Tioronda Hat Works ruins and the Tompkins Hose firehouse.
# Read from Wikipedia, the National Register records, the Historical Society of Newburgh Bay, the National Park Service's
# Olmsted page, Dia, Mirbeau, the Roundhouse, Hudson Beach Glass, the Poughkeepsie Public Library, Vassar's People's
# Geography of the Hudson Valley, a New York State DEC brownfield fact sheet, Hospitality Net and the Historical Marker Database.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'nbg_ihxd','label':'Newburgh and Beacon, New York','added':'2026-12-17 17:49'}

PLACES=[
N('city-club-newburgh','City Club ruin (Dr. William A. M. Culbert House)','Newburgh','midh','landmark','ruins',41.50344,-74.00907,'exact','view','walk','renewal,burned','1851–1852, burned 1981',
  'Dr. William Culbert, a homeopathic physician, had Andrew Jackson Downing and Calvert Vaux design this house and office on Grand Street about the time of his marriage in October 1852; it is Design No. 22 in Vaux\'s Villas and Cottages, and one of the earliest Second Empire houses in the country. The City Club, a gentlemen\'s club formed in 1891, bought it in 1904. It escaped urban renewal in the 1970s, when the club meant to sell it for demolition, and an Irish restorer, Brian Thompson, rescued it and filled it with offices; on December 6, 1981 a fire that started in the basement, called suspicious at the time, burned it to its outer walls. Plans to rebuild it, often paired with the Dutch Reformed Church next door, have never been carried out.',
  look='The roofless brick shell at the corner of Grand and Second Streets, its walls braced with steel beams placed after the fire, with plants growing inside. The mansard roof, the floors and the interior are gone.',
  hook='Downing and Vaux\'s Second Empire house, roofless since an arson-suspected fire in 1981.',
  accn='A ruin at 120 Grand Street, at Second Street, across from the Newburgh Free Library and beside the Dutch Reformed Church. The walls are braced and unsafe: look from the sidewalk only.',
  links=[W('City Club (Newburgh, New York)'), L('Historic American Buildings Survey: Dr. William A. M. Culbert House, 120 Grand Street','https://www.loc.gov/item/ny1053/')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Andrew Jackson Downing; Calvert Vaux', archw='Wikipedia: designed by Calvert Vaux and Andrew Jackson Downing; Design No. 22 in Vaux\'s Villas and Cottages, marked D&V'),

N('new-york-state-armory-newburgh','New York State Armory (Newburgh)','Newburgh','midh','civic','standing',41.49972,-74.01361,'site','view','walk','','1879–1880',
  'John A. Wood designed this armory on Broadway for the local unit of the New York National Guard; the Park Service\'s record gives 1879 and Wikipedia says it was built in 1880. The Guard moved to a newer armory on South William Street in the 1930s, and the city-owned building stood empty until a fire in the 1970s nearly gutted it. Listing on the National Register in 1981 helped save it; in the late 1990s the city sold it to Orange County for a dollar and the county\'s old courthouse, and a developer restored it.',
  look='The restored armory, now offices of the Orange County Department of Social Services, its probation officers and the district attorney; Wikipedia notes a $28,000 mahogany front door from the restoration. The inside is working county offices.',
  hook='A burned-out armory saved for a dollar and an old courthouse.',
  accn='Orange County offices on Broadway at Johnston Street, in the East End Historic District. Look from the street; the offices are for people with business there.',
  links=[W('New York State Armory (Newburgh)'), NR('81000411','New York State Armory')],
  conf='mixed', th=None, thn=None, brick='?', hours='',
  arch='John A. Wood', archw='National Register record (architect Wood, John A.) and Wikipedia'),

N('david-crawford-house-newburgh','Captain David Crawford House','Newburgh','midh','landmark','standing',41.50877,-74.00795,'exact','open','walk','','1830–1831',
  'David Crawford made his money shipping on the Hudson: in 1829 he bought the steamer Baltimore, which ran freight from his wharf to New York, and on March 8, 1830 he leased this lot from the trustees of the Glebe for 900 years. His house mixes the Greek Revival with the late Federal style. In 1953, when it was to be auctioned and a neighbouring funeral home was expected to buy it for a parking lot, the Historical Society of Newburgh Bay and the Highlands bought it, and it has been the society\'s museum and headquarters since.',
  look='A pediment with a Palladian window on four tall Ionic columns. Inside, a free-standing stair with mahogany balusters and a newel post carved as a dolphin\'s head, black marble mantels, laurel carving over the doors and pine doors painted to look like finer wood. The society shows period furniture, boat prints and models from Crawford\'s shipping business, and a Gothic chimney saved from Andrew Jackson Downing\'s demolished house.',
  hook='A river captain\'s mansion with a dolphin on the newel post.',
  accn='The Historical Society of Newburgh Bay and the Highlands, 189 Montgomery Street. In December 2026 its page gave no weekly schedule: the house opens for events (such as a holiday visit) and for private, group and school tours by appointment, at (845) 561-2585. Street parking.',
  links=[W('David Crawford House'), NR('72000899','David Crawford House'), L('Historical Society of Newburgh Bay and the Highlands','https://newburghhistoricalsociety.org/')],
  conf=None, th=None, thn=None, brick='?', hours='By appointment, (845) 561-2585, and on event days, such as Sunday, December 20, 2026, 1 to 4 p.m.'),

N('downing-park-newburgh','Downing Park','Newburgh','midh','inst','standing',41.50595,-74.01792,'site','public','walk','','1889–1897',
  'Frederick Law Olmsted and Calvert Vaux drew this park free of charge in 1889, on condition that it be named for their mentor Andrew Jackson Downing, the Newburgh landscape designer who died in a steamboat fire on the Hudson in 1852; it was their last collaboration, and the only known commission on which both their sons, John Charles Olmsted and Downing Vaux, worked. The city bought the Smith family\'s 25-acre farm, later added ten acres, began work in 1894 and opened the park in 1897. The Smiths\' farmhouse became a smallpox hospital and was burned in 1908; the observatory Downing Vaux designed on the high point was torn down in 1961 under urban renewal.',
  look='Thirty-five acres in the middle of the city: the Polly, a pond of two and a half acres, with Gordon Marvel\'s stone Shelter House of 1934 where skaters once warmed up; a pergola by Frank Estabrook (1908) on the old farmhouse\'s foundations; a rise with a view over the Hudson where the observatory stood; an amphitheater, and a daylily garden. In 2022 the city council agreed to put a memorial to the Newburgh Colored Burial Ground, whose remains were found under the old Broadway School in 2008, in the park.',
  hook='Olmsted and Vaux\'s last park together, given free to honour Downing.',
  accn='A City of Newburgh park between Robinson Avenue (US 9W), South Street, Dubois Street and Third Street, split by Carpenter Avenue. The National Park Service names the Downing Park Conservancy as its manager. No hours or rules were read. No public lot is mapped beside it: park on the surrounding streets.',
  links=[W('Downing Park (Newburgh, New York)'), L('National Park Service: Downing Park','https://www.nps.gov/places/downing-park.htm')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Frederick Law Olmsted; Calvert Vaux', archw='National Park Service and Wikipedia: designed by Frederick Law Olmsted and Calvert Vaux, plans delivered 1889'),

N('post-office-newburgh','United States Post Office (Newburgh)','Newburgh','midh','civic','standing',41.50311,-74.01063,'site','open','walk','','1931–1932',
  'Newburgh\'s main post office, two blocks north of Broadway, was built in the early 1930s to the designs of the Treasury Department\'s office under its supervising architect James A. Wetmore. It is a two-story brick building in the Colonial Revival style, still serving the 12550 ZIP code, and stands inside the Montgomery–Grand–Liberty Streets Historic District.',
  look='A two-story Colonial Revival post office, still in use; the lobby is open in post office hours. Interior not checked.',
  hook='',
  accn='215–217 Liberty Street. A working post office: no hours were read here; check the Postal Service\'s locator.',
  links=[W('United States Post Office (Newburgh, New York)'), NR('88002367','US Post Office--Newburgh')],
  conf=None, th=None, thn=None, brick='?', hours='?',
  arch='James A. Wetmore', archw='National Register record (architects Wetmore, James A., US Treasury Department) and Wikipedia'),

N('warren-house-newburgh','W. E. Warren House','Newburgh','midh','landmark','standing',41.50934,-74.00736,'exact','view','walk','','1853–1854',
  'Calvert Vaux designed this Gothic Revival house for William Edward Warren, a deputy comptroller of New York City and treasurer of the Delaware, Lackawanna and Western Railroad, who had begun as a clerk for David Crawford; it was built in 1853 and finished early in 1854, and Vaux published it in Villas and Cottages. The Coldwell family, makers of lawn mowers, owned it next, and in 1953 the Hodge family bought it for a funeral home; in 2007 they offered it for sale for $1,000,000.',
  look='The "gingerbread house" of the district: bargeboards pierced with quatrefoils, trefoils and fleurs-de-lis on every gable and dormer, a recessed porch with a small balcony above, and cresting on the roof, painted maroon, pale orange and greens in colours taken from Olana. First stuccoed, it was sandblasted down to the brick. A historical marker to Andrew Jackson Downing stands outside. Private: interior not open.',
  hook='Calvert Vaux\'s gingerbread villa on the bluff.',
  accn='196 Montgomery Street, private. Look from the sidewalk. The Crawford House is a few doors south.',
  links=[W('W. E. Warren House')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='Calvert Vaux', archw='Wikipedia: one of several houses in the district built by Calvert Vaux, published in his Villas and Cottages'),

N('st-thomas-episcopal-new-windsor','St. Thomas Episcopal Church, New Windsor','New Windsor','midh','worship','standing',41.47077,-74.01722,'exact','view','drive','','1846–1848',
  'The congregation began meeting about 1728 in Colonel Thomas Ellison\'s store and built its first church on land he left it; St. George\'s in Newburgh grew out of it. After that church burned in 1845, the Ellisons had the New York architect Owen G. Warren, once a draftsman for A. J. Davis, build a copy of St. Michael\'s Church at Longstanton in Cambridgeshire, from plans brought by a Philadelphia clergyman; it was begun in 1846 and consecrated on September 14, 1848, and became known as the first medieval Gothic church in the United States.',
  look='A small church of granite blasted out of Breakneck Mountain for the Hudson River Railroad\'s tunnel, 47 by 33 feet. Inside, beams stained to look old on Downing\'s advice, a Tiffany Studios landscape window, "Calvary" (1906), windows by D. Maitland Armstrong, and Lee Woodward Zeigler\'s altar mural of the Ascension (1914). Interior not checked.',
  hook='An English village church of 1230, rebuilt in Hudson Highlands granite.',
  accn='An active Episcopal church on Old Route 9W (River Road) in New Windsor, south of the Newburgh city line. No service times were read; look from the road or go to a service.',
  links=[W('St. Thomas Episcopal Church (New Windsor, New York)'), NR('06000566','St. Thomas Episcopal Church')],
  conf=None, th=None, thn=None, brick='no', hours='',
  arch='Owen G. Warren', archw='Wikipedia and the National Register record (which names Owen G. Warren and James Gerard)'),

N('eustatia-beacon','Eustatia (John J. Monell House)','Beacon','midh','landmark','standing',41.51356,-73.98241,'exact','view','drive','','1867',
  'Frederick Clarke Withers designed this High Victorian Gothic cottage in 1867, from the office of Vaux, Withers and Co., for his friend Judge John J. Monell, who had married Caroline DeWindt Downing, the widow of Andrew Jackson Downing. It stands on land her father gave them near the DeWindt family cottage, and is named for Eustatia Island in the British Virgin Islands, where the DeWindts had lived. It appeared in the 1873 edition of Downing\'s Cottage Residences.',
  look='Red Hudson River brick banded with cream Milwaukee brick, as Withers specified, an original veranda on the river side and a keystone carved with the Monells\' initials intertwined. Inside, Wikipedia says, a tiled marble entry floor and dark walnut mouldings survive. The garden by Henry Winthrop Sargent is gone. Private.',
  hook='Downing\'s widow\'s polychrome brick cottage above the Hudson.',
  accn='12 Monell Place, a private house at the northwest corner of Beacon. Look from the street.',
  links=[W('Eustatia'), NR('79001576','Eustatia')],
  conf=None, th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Frederick Clarke Withers', archw='National Register record (architect Withers, Frederick C.) and Wikipedia'),

N('trinity-methodist-church-beacon','Trinity Methodist Church (Springfield Baptist Church)','Beacon','midh','worship','standing',41.50823,-73.97293,'exact','view','walk','','1849–1895',
  'Built about 1849 as the Associate Presbyterian Church, it was enlarged and remodelled in 1864, 1887, 1891 and 1895, and served as Trinity Methodist Church before it became the Springfield Baptist Church. The Park Service\'s record names James Taylor as architect and calls the style Gothic and Queen Anne.',
  look='A large nave under a steep gable roof, with a bell tower and spire of several stages set to one side of the front. Interior not checked.',
  hook='',
  accn='8 Mattie Cooper Square, near Main Street. An active church; no service times were read. Look from the square.',
  links=[W('Trinity Methodist Church (Beacon, New York)'), NR('09001227','Trinity Methodist Church')],
  conf=None, th=None, thn=None, brick='?', hours='',
  arch='James Taylor', archw='National Register record (architect Taylor, James)'),

N('tioronda-craig-house-beacon','Tioronda (Craig House), now Mirbeau Inn & Spa','Beacon','midh','inst','standing',41.48888,-73.96703,'exact','open','drive','','1859–1861',
  'Frederick Clarke Withers designed this Gothic mansion for General Joseph Howland and his wife Eliza: commissioned in 1859 and finished by 1861, with grounds laid out by Henry Winthrop Sargent and a music room by Richard Morris Hunt (1872-1873) for a pipe organ. Eliza Howland gave the estate in 1911 to the University Settlement for a camp, and most of it was sold to Dr. Clarence J. Slocum, who opened the Craig House sanatorium in 1915; Zelda Fitzgerald stayed in the 1930s, and Rosemary Kennedy was sent there after her 1941 lobotomy. It declined after Slocum\'s son retired in 1984 (the inn\'s history gives 1999 for the closing), stood empty for some twenty years, and reopened in May 2026 as Mirbeau Inn & Spa.',
  look='The Withers mansion and Hunt\'s music room wing, now part of a 72-room inn with a new spa building; the inn\'s history page says the music room keeps an 1873 Johnson & Company organ. Interior not checked.',
  hook='Zelda Fitzgerald\'s sanatorium, a Withers mansion, reopened as a spa.',
  accn='Mirbeau Inn & Spa Beacon, 11 Mirbeau Lane, off Route 9D at the south end of Beacon. A hotel: Hospitality Net\'s announcement says the spa takes day visitors as well as guests; for the restaurant and access call 1-877-647-2328. No hours were given on its page.',
  links=[L('Mirbeau Beacon: history','https://beacon.mirbeau.com/history'), L('Poughkeepsie Public Library: Hidden Mansions, Tioronda / Craig House','https://poklib.org/hidden-mansions-tioronda-craig-house/'), L('Hospitality Net: Mirbeau Inn & Spa debuts in Beacon (May 11, 2026)','https://www.hospitalitynet.org/announcement/41014435/mirbeau-inn-spa-debuts-in-beacon-blending-historic.html')],
  conf='mixed', th=None, thn=None, brick='?', hours='?',
  arch='Frederick Clarke Withers; Richard Morris Hunt', archw='Mirbeau Beacon history page and the Poughkeepsie Public Library: house by Withers, music room (1872-1873) by Hunt'),

N('dubois-house-beacon','Peter C. DuBois House','Beacon','midh','landmark','standing',41.48367,-73.97311,'exact','view','drive','','c. 1840',
  'Peter C. DuBois, of a Huguenot family from Kingston, built this house about 1840 on his 280-acre farm, of brick made from local clay and granite from the Hudson Highlands; Wikipedia calls it the last Hudson Valley manor house in the Greek Revival style, at a time when Downing was turning taste to the Gothic cottage. In 1927 his grandson sold it with 67 acres to Dr. Clarence Slocum of the neighbouring Craig House sanatorium, who added a third floor in matching brick. The sanatorium became a nursing home and closed in the 1980s; the house stood empty and is a home again.',
  look='A brick Greek Revival house with granite trim on a rise looking at the Highlands, with its matching 1927 third story. Private.',
  hook='',
  accn='36 Slocum Road, Dutchess Junction, private. Look from the road.',
  links=[W('Peter C. DuBois House'), NR('03001512','Peter C. DuBois House')],
  conf=None, th=None, thn=None, brick='?', hours=''),

N('nabisco-carton-plant-dia-beacon','National Biscuit Company carton plant (Dia Beacon)','Beacon','midh','industry','standing',41.50013,-73.98256,'exact','open','walk','','1929',
  'Nabisco built this plant in 1929 to make and print the cartons for its biscuits; the Park Service\'s record names Louis N. Wirsching Jr. and the John W. Cowpers Co. The Dia Art Foundation converted it with the artist Robert Irwin and the architects of OpenOffice and opened it in 2003 as Dia Beacon, a museum for its collection of art from the 1960s on, about 240,000 square feet of galleries.',
  look='The long factory on 31 acres by the river, lit by more than 34,000 square feet of skylights; the galleries keep the factory floors and hold large works such as Richard Serra\'s steel Torqued Ellipses and Michael Heizer\'s pits, North, East, South, West.',
  hook='A Nabisco box factory lit by an acre of skylights.',
  accn='Dia Beacon, 3 Beekman Street, a five-minute walk from the Metro-North station. Dia\'s visit page (December 2026): open Friday to Monday, 10 a.m. to 4 p.m.; advance reservations suggested, not required; free tours Saturday and Sunday at noon and 1:30 p.m.',
  links=[W('Dia Beacon'), NR('03000253','National Biscuit Company Carton Making and Printing Plant'), L('Dia: Visit','https://www.diaart.org/visit/visit')],
  conf=None, th=None, thn=None, brick='?', hours='Friday to Monday 10 a.m. to 4 p.m.',
  arch='Louis N. Wirsching Jr.; John W. Cowpers Co.', archw='National Register record (architects Wirsching, Louis N. Jr.; Cowpers, John W., Co.)'),

N('roundhouse-beacon-falls','Matteawan Manufacturing Company buildings (The Roundhouse)','Beacon','midh','industry','standing',41.50264,-73.96243,'exact','open','walk','','1800s',
  'Beside the falls of Fishkill Creek, these are among Beacon\'s first factory buildings, put up for the Matteawan Manufacturing Company, which Wikipedia says was the first in the area devoted to hat making, with 500 workers; the hotel\'s own page names dyes, textiles and lawn mowers among the businesses that used them. The buildings stood dormant and decaying for decades before they were restored as a hotel, restaurant and event rooms.',
  look='Brick factory buildings with wooden beams and big factory windows, one with a curved wall built for ventilation, beside the falls. The restaurant is open to the public.',
  hook='Beacon\'s first mill, by the falls, now a hotel.',
  accn='The Roundhouse at Beacon Falls, 2 East Main Street at Main Street. Its about page lists these hours without saying which part of the business they are for: Monday and Thursday 3 to 9 p.m., Friday 3 to 10, Saturday 11:30 a.m. to 10, Sunday 11:30 to 8, closed Tuesday and Wednesday. The Roundhouse Trail by the creek is next to it.',
  links=[L('The Roundhouse: about','https://roundhousebeacon.com/about/'), W('Beacon, New York')],
  conf='mixed', th=None, thn=None, brick='?', hours='Monday and Thursday 3 to 9 p.m.; Friday 3 to 10 p.m.; Saturday 11:30 a.m. to 10 p.m.; Sunday 11:30 a.m. to 8 p.m.; closed Tuesday and Wednesday'),

N('tioronda-hat-works-beacon','Tioronda Hat Works ruins (Beacon Terminal)','Beacon','midh','industry','ruins',41.48852,-73.97620,'site','view','drive','','1878 or 1897 – 1995',
  'Lewis Tompkins, owner of the Dutchess Hat Works, put up the Tioronda Hat Works near the mouth of Fishkill Creek, in a town that once had dozens of hat factories: Wikipedia says he tore down a grist and saw mill on the old cotton-mill site in 1878 to build it, and Vassar\'s People\'s Geography of the Hudson Valley gives 1897. Atlas Fibers bought it in 1949 for textile reprocessing; the state says hats and then chemicals were made and stored here until 1995. Fire struck the empty buildings in January 2017.',
  look='Overgrown, burned factory buildings on a vacant 10.5-acre lot. The state\'s cleanup began in November 2023, and the site is planned for town houses, with some old buildings to be renovated; what still stands was not checked.',
  hook='Beacon\'s hat-making past, burned and waiting for town houses.',
  accn='Private land at 555 South Avenue, a state brownfield site under cleanup and redevelopment: closed, no trespassing. Look from South Avenue. The Tioronda Bridge abutments are just south.',
  links=[W('Beacon, New York'), L('People\'s Geography of the Hudson Valley (Vassar): Tioronda Hat Works Factory','https://peoplesgeographyofthehudsonvalley.vassarspaces.net/beacon/tioronda-hat-works-factory/'), L('NYS DEC fact sheet, Beacon Terminal site (November 2023)','https://extapps.dec.ny.gov/data/DecDocs/C314117/Fact%20Sheet.BCP.C314117.2023-11-08.RA_Commencement.pdf')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('tompkins-hose-firehouse-beacon','Lewis Tompkins Hose Company firehouse (Hudson Beach Glass)','Beacon','midh','civic','standing',41.50848,-73.97575,'exact','open','walk','','1885–1906',
  'The Lewis Tompkins Hose Company was formed in Fishkill Landing in 1886, largely paid for by Lewis Tompkins of the Dutchess Hat Works, and took his name when he died in 1894. Its firehouse at 162 Main Street had a tower and fire bell; the sources disagree on its date (Wikipedia gives 1885 and also 1893, the plaque on the building 1890), and voters approved a third story in 1905. The company kept the only fire horse in the two villages, Ben, from 1903 to 1918, moved to South Avenue in 1982, and the building became the Hudson Beach Glass gallery in 2000.',
  look='The old firehouse on Lower Main Street, now a glass gallery with a glassblowing studio; a plaque of 2008 honours the company\'s members.',
  hook='Ben the fire horse\'s firehouse, now full of blown glass.',
  accn='Hudson Beach Glass, 162 Main Street, in the Lower Main Street Historic District. Its contact page (December 2026): open every day, Monday to Saturday 10 a.m. to 6 p.m., Sunday 11 a.m. to 6 p.m. Wikipedia ties this building to a Register listing that the Park Service\'s record gives to Beacon Engine Company No. 1 at 57 East Main Street.',
  links=[W('Lewis Tompkins Hose Company No. 1 Firehouse'), L('HMdb: Lewis Tompkins Hose Company','https://www.hmdb.org/m.asp?m=124889'), L('Hudson Beach Glass: about and contact','https://hudsonbeachglass.com/pages/contact')],
  conf='mixed', th=None, thn=None, brick='?', hours='Monday to Saturday 10 a.m. to 6 p.m.; Sunday 11 a.m. to 6 p.m.'),
]

PIN_NOTES={
 'city-club-newburgh':'ArcGIS geocoder, 120 Grand Street (the address in the Historic American Buildings Survey title); aerial checked.',
 'new-york-state-armory-newburgh':'Wikipedia coordinate, on the south side of Broadway; the aerial shows a block of large buildings and row houses there, and no source read singled out which is the armory, so the pin is the block (site).',
 'david-crawford-house-newburgh':'ArcGIS geocoder, 189 Montgomery Street (point address); aerial checked.',
 'downing-park-newburgh':'OpenStreetMap park feature (nom.py), the middle of the park; aerial checked.',
 'post-office-newburgh':'ArcGIS geocoder, 215 Liberty Street (an interpolated street address); the pin falls on Liberty Street between two large buildings, so it is left as site.',
 'warren-house-newburgh':'ArcGIS geocoder, 196 Montgomery Street (point address); aerial checked.',
 'st-thomas-episcopal-new-windsor':'OpenStreetMap place of worship, Saint Thomas Episcopal Church on Old Route 9W (nom.py); aerial checked.',
 'eustatia-beacon':'ArcGIS geocoder, 12 Monell Place (point address); aerial checked.',
 'trinity-methodist-church-beacon':'ArcGIS geocoder, 8 Mattie Cooper Square (point address); aerial checked.',
 'tioronda-craig-house-beacon':'The geocoder did not know 11 Mirbeau Lane; placed by hand on the aerial (an image taken during the building work) on the slate-roofed Gothic mansion in the middle of the construction site, west of Route 9D, with the new spa building being framed to its south.',
 'dubois-house-beacon':'ArcGIS geocoder, 36 Slocum Road (point address); aerial checked.',
 'nabisco-carton-plant-dia-beacon':'ArcGIS geocoder, 3 Beekman Street (point address); aerial checked.',
 'roundhouse-beacon-falls':'ArcGIS geocoder, 2 East Main Street, matching the OpenStreetMap hotel point; aerial checked.',
 'tioronda-hat-works-beacon':'ArcGIS geocoder, 555 South Avenue (point address); aerial checked.',
 'tompkins-hose-firehouse-beacon':'ArcGIS geocoder, 162 Main Street (point address), at Cross Street where HMdb places the marker; the aerial shows the corner building.',
}
