# December 10, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Six places added: the Newark Paramount Theatre; the Big Stone Beach fire control tower of Fort Saulsbury, Delaware;
# Le Mans and Holy Cross Halls at Saint Mary's College, Notre Dame, Indiana; the former La Salette seminary, Hartford;
# the Hotel Paris, Paris, Idaho; the Warehouse District with its railway depot, Danville, Kentucky.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_dpwm','label':'Leads settled: a Newark movie palace, a Delaware fire control tower, a Hartford seminary and more','added':'2026-12-10 14:54'}

PLACES=[
N('paramount-theatre-newark','Newark Paramount Theatre (Miner\'s Newark Theatre)','Newark','njn','civic','standing',40.73543,-74.17103,'site','view','walk','','1886–1986',
  "H. C. Miner's Newark Theatre opened on October 11, 1886 on Market Street as a vaudeville house. After Miner's death in 1900 his family kept it until 1916, when it was sold to Edward Spiegel, who had the theatre architect Thomas W. Lamb remodel it in 1917 as an ornate movie palace in the Adam style; it was renamed the Paramount in 1931 (Cinema Treasures; Wikipedia says about 1930). It closed on April 1, 1986, a store used the old lobby until about 2011, and the roof collapsed in 2021. Plans approved since then would pull down everything but the facade and the marquee, which are to be restored in front of a new tower; an updated plan was filed in 2026 (Wikipedia; Jersey Digs).",
  look="The facade on Market Street with its vertical PARAMOUNT sign and the NEWARK marquee, both still in place; it was made up as the theatre in front of which Arthur Fleck works in the 2019 film Joker. Behind the walls the stage and balcony were reported intact while the lobby was a store, but the interior is derelict and the roof has fallen in. Closed: see it from the street only.",
  hook='The marquee from Joker, with an 1886 vaudeville house rotting behind it.',
  accn="Privately owned and closed; the redevelopment is by the RBH Group (Jersey Digs). 195 Market Street, downtown Newark, in the Four Corners Historic District, near the Prudential Center. Look from the public sidewalk; do not enter. The building may be under demolition or construction behind the facade at any time.",
  links=[W('Newark Paramount Theatre'),L('Cinema Treasures: Paramount Theatre, Newark','https://cinematreasures.org/theaters/4603'),L('Jersey Digs: redevelopment plan for the Paramount','https://jerseydigs.com/redevelopment-plan-moving-forward-paramount-theater-newark/')],
  brick='?',arch='Thomas W. Lamb',archw="Cinema Treasures: Thomas W. Lamb remodelled the 1886 theatre in 1917 for Edward Spiegel; Wikipedia says the same of the expansion"),

N('big-stone-beach-fire-control-tower-de','Big Stone Beach fire control tower (Fort Saulsbury)','Milford (Big Stone Beach)','de','fort','standing',39.00060,-75.32838,'area','view','drive','','about 1940',
  "One of five observation towers put up along the Delaware Bay shore at South Bowers, Big Stone, Cedar, Fowler's and Broadkill Beaches to spot targets for the 12-inch guns of Fort Saulsbury, a few miles inland near Slaughter Beach. Each tower had two or three observation decks, one for each gun it served, and the soldiers there confirmed a target and passed its position to the fort. The state marker dates the towers to between the two world wars and Wikipedia to about 1940. The fort was decommissioned in 1946 and sold to a private owner in 1948; this is the only one of its five towers still standing.",
  look="A tall tower of metal frame and corrugated siding near the bay shore at Big Stone Beach, with Delaware's historical marker KC-115 (2015) at the road junction near it. The fort's two concrete gun batteries, which Wikipedia calls well preserved, are on private land with no public access and are not part of this visit.",
  hook='The last spotting tower of a coast-defence fort nobody may enter.',
  accn="The marker stands near the tower at the junction of Big Stone Beach Road and South Big Stone Beach Road, Milford (Delaware Public Archives). Who owns the tower's ground was not checked: look from the public road. Fort Saulsbury itself is privately owned with no public access (Wikipedia).",
  links=[L('Delaware Public Archives: marker KC-115, Big Stone Beach','https://archives.delaware.gov/historical-markers-map/big-stone-beach/'),W('Fort Saulsbury')],
  brick='no',bcol='none'),

N('saint-marys-college-le-mans-hall','Saint Mary\'s College: Le Mans Hall and Holy Cross Hall','Notre Dame','in','inst','standing',41.70749,-86.25780,'site','public','walk','','1903–1926',
  "Four Sisters of the Holy Cross came from Le Mans, France in 1843; in 1844 they opened a boarding academy at Bertrand, Michigan, and in 1855, under Mother Angela Gillespie, moved the school to this site, hauling the main building and an old blacksmith shop here with oxen (Wikipedia). The academy grew into Saint Mary's College, a Catholic women's college. Holy Cross Hall, once the main building, is the oldest standing on the campus: built in 1903 by the college's own catalogue, dedicated in 1906 by Wikipedia. Le Mans Hall, the largest residence hall and home of the administration, was built in 1923 (catalogue) and dedicated in 1926 (Wikipedia).",
  look="Le Mans Hall, where the pin is, and Holy Cross Hall to the south-west of it, with the Church of Our Lady of Loretto west of Bertrand Hall on the same side of campus, on a campus of 278 acres. Both halls are student residences: interior not checked and not open to callers.",
  hook='A school dragged here by oxen in 1855.',
  accn="A private Catholic college founded by the Sisters of the Holy Cross, in Notre Dame next to South Bend. Its visit page says pets are welcome in the outdoor spaces of the campus; visits inside go through the admission office (1-800-551-7621). Parking for visitors was not checked: the lots on the campus are the college's. Respect the residence halls.",
  links=[W("Saint Mary's College (Indiana)"),L("Saint Mary's College catalogue: campus and buildings",'https://catalog.saintmarys.edu/campus-buildings/'),L("Saint Mary's College: visit campus",'https://saintmarys.edu/visit')],
  conf='mixed',brick='?'),

N('la-salette-seminary-hartford','La Salette Missionaries\' seminary (former)','Hartford','cthv','inst','standing',41.75463,-72.70824,'site','view','walk','','1894–1961',
  "The Missionaries of Our Lady of La Salette, founded in France in 1852, set up their first house in North America in Hartford in 1892 and built this seminary in 1894–95, adding two wings in 1906–07 as the number of students grew (Historic Buildings of Connecticut). It was known as La Salette College and later held the order's high-school seminary; after the order bought farmland at Cheshire in 1957 a new seminary opened there, and the last class graduated in Hartford in 1961. The building then became a retirement house for the missionaries. In 2026 it was offered for sale as a redevelopment site: a historic brick building of four and a half storeys, about 49,000 square feet with 36 rooms, on almost four acres of grounds (CBRE listing).",
  look="A large red brick seminary of the 1890s, with pale trim, with its 1900s wings, set back in lawns at 85 New Park Avenue beside Our Lady of Sorrows Church. Private: look from New Park Avenue. Interior not checked.",
  hook='',
  accn="Privately owned (the La Salette Missionaries, offered for sale in 2026). 85 New Park Avenue in Hartford's Parkville neighbourhood about half a mile from the West Hartford line; parking not checked. Look from the public sidewalk only.",
  links=[L('Historic Buildings of Connecticut: Missionaries of Our Lady of LaSalette (1894)','https://historicbuildingsct.com/?p=17837'),L('La Salette Cheshire: From Farmland to Novitiate','https://lccheshire.org/2023/02/from-farmland-to-novitiate-for-religious-life/'),L('CBRE: 85 New Park Avenue redevelopment opportunity','https://www.cbre.com/properties/properties-for-lease/specialty/details/US-SMPL-217703/85-new-park-avenue-redevelopment-opportunity-85-new-park-avenue-hartford-ct-06106')],
  brick='yes',bcol='red'),

N('hotel-paris-id','Hotel Paris','Paris','id','hotel','standing',42.22657,-111.40062,'exact','view','walk','','1916–1917',
  "Paris long wanted a hotel, and the same backers and designers who were building the Browning Block got one up at the same time: the lot was bought from the church in 1916, work began that year, and both buildings were going up in 1917. The architects were Shreeve and Madsen of Ogden; the contractor, Louis Sorenson of Rigby, brought his own workers and materials. Finished, it had 22 rooms, \"elegantly furnished throughout\" (the Paris Post, March 1918, quoted in the Register form), and it was the first building on the Tabernacle block not built for the church. When it was listed on the National Register in 1982 the form said it was used as apartments; Wikipedia now says the hotel is still in operation, and no page of the hotel's own could be found to settle which.",
  look="A square two-storey building on a daylight basement at the south-east corner of Main and Center: red brick on the two street sides, rough below the window sills and smooth above, with patterns of header and inset courses, buff brick on the south side and rear, a flat porch centred on each street side on brick piers, and a broad flat metal cornice in the Prairie manner. The red sandstone tabernacle stands on the same block. Interior not checked.",
  hook='',
  accn="Privately owned. 7 South Main Street, beside the tabernacle; parking not checked. Whether it takes guests now was not confirmed: look from the street.",
  links=[W('Hotel Paris (Idaho)'),L('National Register record 82000275','https://npgallery.nps.gov/AssetDetail/NRIS/82000275'),L('National Register form (Historic Resources of Paris, site 76)','https://npgallery.nps.gov/GetAsset/fc363cc2-778a-4272-a402-bd441d0922cf')],
  conf='mixed',brick='yes',bcol='red',arch='Shreeve and Madsen',builder='Louis Sorenson',archw="National Register form: 'Shreeve and Madsen of Ogden were the architects and the contractor was Louis Sorenson of Rigby'"),

N('warehouse-district-danville-ky','Warehouse District and Southern Railway depot','Danville','ky','rail','standing',37.64480,-84.78490,'site','view','walk','','1890–1920',
  "Danville became a link in the Southern Railway once High Bridge over the Kentucky River was built in 1877, and the ground by the tracks west of downtown filled with a flour mill, a depot, agricultural warehouses and a lumber yard, uses it kept through every change of owner. The first frame depot was replaced by about 1908 with the present brick one, with overhanging eaves and a high hipped roof; a two-storey brick warehouse for grain and feed went up at Walnut and Harding, and the Cogar and Davis warehouse east of Harding Street hackled and stored hemp. By 1927 the corner warehouse sold hemp, grain and seed, and the Peoples Tobacco Warehouse had been built. The district, six old buildings on seven acres, was listed on the National Register in 1986 (the form).",
  look="Plain one- and three-storey brick warehouses with flat roofs and stone foundations, a mill of frame and pressed tin west of the tracks, and the brick depot with its deep eaves, much altered after passenger trains stopped. The three-storey red brick warehouse at Walnut and Harding, on a stone base, still carries faded painted lettering on its side wall (a 2021 photograph). In 2017 the depot and an old lever (signal) tower beside it still stood, owned by Norfolk Southern and in railroad use; the city's hope of making the depot a museum and café came to nothing (the Advocate-Messenger).",
  hook='',
  accn="Round the junction of Harding Street and West Walnut Street, west of downtown Danville; the railroad buildings belong to Norfolk Southern and the warehouses are private. Look from the streets. The line beside them is an active main line: stay off the tracks and the railroad's ground.",
  links=[L('National Register record 86000634','https://npgallery.nps.gov/AssetDetail/NRIS/86000634'),L('National Register form: Warehouse District, Danville','https://npgallery.nps.gov/GetAsset/b3d6390e-bd64-434b-9a17-108dc6d4eda5'),L('Advocate-Messenger: Danville train depot plan kaput (2017)','https://www.amnews.com/?p=19416'),L('Advocate-Messenger: depot and tower talks with Norfolk Southern','https://www.amnews.com/?p=15044')],
  brick='yes',bcol='red'),
]

PIN_NOTES={
 'paramount-theatre-newark':'Address point for 195 Market Street; Wikipedia gives nearly the same point.',
 'big-stone-beach-fire-control-tower-de':'The road junction named on the state marker page, where the marker stands near the tower; the tower itself was not found on the aerial, so the pin marks the area.',
 'saint-marys-college-le-mans-hall':'OpenStreetMap building for Le Mans Hall.',
 'la-salette-seminary-hartford':'Address point for 85 New Park Avenue.',
 'hotel-paris-id':'Address point for 7 South Main Street, at the corner of Main and Center the Register form names.',
 'warehouse-district-danville-ky':'Street junction of Harding Street and West Walnut Street, the address the National Register gives for the district.',
}
