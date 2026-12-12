# Leads settled from the queue, December 12, 2026: seven places that stood up.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NR(t,n): return ['National Register record: '+t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]

BATCH={'key':'leads_cxyf','label':'Leads settled: Port Deposit, Yaphank, Summerside, Tampa, Willcox, Dallas, Washington','added':'2026-12-12 14:51'}

PLACES=[
N('port-deposit-historic-district','Port Deposit Historic District','Port Deposit','md','town','standing',39.60881,-76.11952,'area','public','walk','','1725–1890s',
  'A river town squeezed between granite bluffs and the Susquehanna, listed whole on the National Register in 1978. Granite quarried at the north end of town from before the Revolution went into bridges, canal works and many of its own buildings. Jacob Tome, who arrived penniless and became a banker, founded the Tome School for Boys on Main Street in 1889; the Conowingo Dam of 1927 ended the river traffic the town had lived on.',
  'Main Street (Route 222) runs about 1.4 miles from Bainbridge Road north to the quarry, lined with buildings of local granite and brick; the oldest are of 1725 and most are of 1830 to the 1890s, in Georgian, Second Empire and Queen Anne styles. Adams Hall, once part of the Tome Institute, is the town hall, and a granite doorway between Main Street and a parking lot is all that is left of the institute\'s Washington Hall. Interiors not checked.',
  'A granite town on a ledge of the Susquehanna.',
  'Public streets through a working town; most buildings are private homes and businesses, seen from the street. The Tome School for Boys campus on the bluff above town is a separate, closed property (the Bainbridge Development Corporation posts it against trespassers) and is not part of this entry.',
  [NR('Port Deposit','78001452'),W('Port Deposit, Maryland'),W('Tome School')],
  conf='',th=None,thn=None,brick='some',bcol='red',hours=''),

N('mary-louise-booth-girlhood-house','Mary Louise Booth Girlhood House','Yaphank','nyc','landmark','standing',40.8367,-72.9157,'site','open','walk','','c. 1829',
  'A small Long Island "half house" of about 1829 where Mary Louise Booth, born here in 1831, lived until her family left in 1844 or 1845; she became a translator and writer and the first editor of Harper\'s Bazaar. Empty for some twenty years and decaying, it was given up by its owners in 1998 and moved about a tenth of a mile across East Main Street onto Suffolk County parkland, where the county and the Yaphank Historical Society restored it. It was listed on the National Register in 2015.',
  'A one-and-a-half-storey frame house in wood shakes with a central brick chimney (partly rebuilt after it collapsed in the move), the original six-panel front door and transom, and an original nine-over-six window; a kitchen garden, a reproduction outhouse and a picket fence on East Main Street. Open for tours by appointment.',
  '',
  'Owned by Suffolk County Parks and run as a house museum by the Yaphank Historical Society, on the south side of East Main Street in Yaphank. The society\'s page says it is open to the public for tours by appointment; it also shows the house on its own house tours.',
  [NR('Mary Louise Booth Girlhood House','14001219'),L('Yaphank Historical Society: Booth House Museum','https://yaphankhistorical.org/?p=2106'),W('Mary Louise Booth')],
  conf='',th=None,thn=None,brick='some',bcol='red',hours='Tours by appointment with the Yaphank Historical Society'),

N('holman-department-store-summerside','Holman\'s Department Store (250 Water Street)','Summerside','pe','civic','standing',46.39137,-63.79022,'exact','view','walk','','1874–1919',
  'The biggest building on Water Street: R. T. Holman\'s four-storey brick warehouse of 1874 and the three-storey department store built beside it in 1894 and 1895 to plans by the local architect George E. Baker, of brick made at Bedeque. Additions followed in 1909 and 1910, and in 1919 the contractor Peter G. Clark closed the gap between store and warehouse and gave the front new shop windows and entrances. Holman\'s, once the largest retailer on Prince Edward Island, went into receivership in 1985; the building carried on as Dominion Square, shops and offices, and was sold in 2007 to the Summerside Regional Development Corporation.',
  'A flat-roofed four-storey brick block with brick chimneys, stone sills, arched Italianate brickwork over many windows, a corbelled top, a shopfront with cornice, transoms and recessed doors, an elaborate corner entrance with a hint of the letter H in the brickwork, and round-arched freight doors on the harbour side facing the Trans Canada Trail. Interior and present use not checked: the register\'s photograph shows it under redevelopment.',
  'The store that was called the largest in the world for the size of its town.',
  'Private building on the south side of Water Street, downtown; seen from the street and from the Trans Canada Trail behind it.',
  [HP('250 Water Street',10088)],
  conf='',th=None,thn=None,brick='?',hours='',arch='George E. Baker',builder='Jenkins, McDuff, Gormley and Blanchard; Peter G. Clark',archw='Canadian Register of Historic Places, 250 Water Street: Holman hired local architect George E. Baker in 1893; the Charlottetown masons Jenkins, McDuff, Gormley and Blanchard laid the foundations and walls; the 1919 expansion was by Summerside contractor Peter G. Clark'),

N('centro-espanol-west-tampa','El Centro Español of West Tampa','Tampa','fl','civic','standing',27.96176,-82.4832,'exact','view','walk','','1912',
  'The West Tampa branch of El Centro Español, the Spanish mutual-aid society of Ybor City, built in 1912 to plans by Fred J. James with the dues of cigar workers. Members of either club could use its gym, game room, café and clinic, and its Royal Theater put on stage shows and later films. Long empty, it was restored by the City of Tampa and housed the Tampa Museum of Art while a new museum was built; in 2010 the city leased it for ten years to the Hillsborough Education Foundation, which moved its offices and its free supply store for teachers in.',
  'A Mediterranean Revival club building with Moorish details at 2306 North Howard Avenue. What it is used for now was not checked (the lease read ran from 2010 for ten years); interior not checked.',
  '',
  'Owned by the City of Tampa; seen from North Howard Avenue.',
  [NR('El Centro Espanol of West Tampa','74000632'),W('El Centro Español of West Tampa')],
  conf='',th=None,thn=None,brick='?',hours='',arch='Fred J. James',archw='National Register record and Wikipedia both name Fred J. James',
  apart='centro-espanol-de-tampa: the society\'s main clubhouse in Ybor City, a different building about 3 km away'),

N('willcox-womens-club','Willcox Women\'s Club','Willcox','az','civic','standing',32.25474,-109.83456,'exact','view','walk','','1936',
  'The town\'s community hall, built in 1936 as a WPA project. The Women\'s Club had been raising money for a clubhouse since the 1920s; to get the WPA to build it they gave the city three lots and $3,500, and federal money and the Arizona governor\'s fund paid the rest. The 1986 survey found it unaltered, still the only community centre in Willcox and the town\'s only public building in the Pueblo Revival style.',
  'A one-storey Pueblo Revival building of stuccoed adobe on a concrete footing, with a curving parapet, projecting vigas, a chimney, wood and metal casement windows and a panelled door with sidelights and transom; the survey noted intact wood floors and trim inside. Interior not checked.',
  '',
  'Owned by the City of Willcox, 312 West Stewart Street; seen from the street. Whether it can be visited outside events was not checked.',
  [NR('Willcox Women\'s Club','87000740')],
  conf='',th=None,thn=None,brick='no',hours='',builder='WPA',archw='National Register survey form (1986): "WPA project, designer unknown"'),

N('cliff-towers-hotel-dallas','Cliff Towers Hotel (Lake Cliff Tower)','Dallas','tx','hotel','standing',32.75861,-96.82046,'area','view','walk','','1926–1932',
  'Oak Cliff\'s first high-rise, at North Zang and East Colorado boulevards facing Lake Cliff Park. It was begun in 1926 as a ten-storey apartment house to designs by Thompson and Swaine; the project failed with the building half done, and in 1929 E. W. Morten and Charles Mangold revived it, Albert S. Hecht and Robert C. Williams redesigned it as a hotel, and the original contractor, Bellows Maclay, finished it in 1932. When the Lake Cliff district was nominated as a Dallas landmark it was the Lake Park Nursing Home; a 2019 neighbourhood history calls it Lake Cliff Tower, built in 1929, now 54 condominiums.',
  'A tall, richly detailed Mediterranean building set back behind a lawn across the boulevard from the lake. The landmark nomination counts it at 13 storeys and the 2019 article at 12; the sources were not reconciled. Interior not checked.',
  'A half-built apartment tower rescued as a hotel.',
  'Private condominiums; seen from East Colorado Boulevard and from Lake Cliff Park, a city park across the street.',
  [L('City of Dallas: Lake Cliff landmark nomination form','https://dallascityhall.com/departments/sustainabledevelopment/historicpreservation/HP%20Documents/Districts%20Page/Lake%20Cliff%20Landmark%20Nomination%20Form%201%20of%202.pdf'),L('CandysDirt: Lake Cliff, the gateway to Oak Cliff (2019)','https://candysdirt.com/2019/05/22/lake-cliff-the-gateway-to-oak-cliff-has-a-colorful-history/')],
  conf='mixed',th=None,thn=None,brick='yes',bcol='red',hours='',arch='Thompson and Swaine; Albert S. Hecht; Robert C. Williams',builder='Bellows Maclay',archw='Lake Cliff landmark nomination form: planned in 1926 by Thompson and Swaine, redesigned in 1929 by Albert S. Hecht and Robert C. Williams; the original contractor Bellows Maclay completed it in 1932'),

N('hubbard-memorial-hall-dc','Hubbard Memorial Hall (National Geographic Society)','Washington','dc','civic','standing',38.90494,-77.03692,'site','view','walk','','1902–1932',
  'The first headquarters of the National Geographic Society, a Classical Revival hall by Hornblower & Marshall paid for by the Bell and Hubbard families and meant as both office and meeting room for learned talks. Wikipedia gives 1902 for it and the DC Preservation League 1904. Arthur B. Heaton added a Renaissance Revival wing in 1913 and the neoclassical administration building next door, finished in 1932; they were listed on the National Register in 2023.',
  'Hubbard Hall and the 1932 administration building on 16th Street at M Street, joined by a brick-paved courtyard with granite steps. The society\'s white-marble headquarters of 1963 on 17th Street, by Edward Durell Stone, is a modern building and not the subject here. Interiors not checked.',
  '',
  'Offices of the National Geographic Society, seen from 16th and M streets. The society\'s museum, which reopened on June 26, 2026 as the National Geographic Museum of Exploration, is entered at 1145 17th Street; its hours were not checked.',
  [W('Sixteenth Street Historic District'),L('DC Preservation League: National Geographic Society Headquarters','https://historicsites.dcpreservation.org/items/show/1148'),W('National Geographic Society')],
  conf='mixed',th=None,thn=None,brick='?',hours='',arch='Hornblower & Marshall; Arthur B. Heaton',archw='Wikipedia, Sixteenth Street Historic District, and the DC Preservation League: Hubbard Hall by Hornblower & Marshall; the 1913 addition and 1932 administration building by Arthur B. Heaton'),
]

PIN_NOTES={
 'port-deposit-historic-district':'National Register list point for the district, moved about 30 m west onto Main Street, where the aerial showed it on the wooded bluff; the district runs about 1.4 miles along the street.',
 'mary-louise-booth-girlhood-house':'Point given with the lead on East Main Street; checked on the aerial.',
 'holman-department-store-summerside':'Canadian Register map point for 250 Water Street; checked on the aerial.',
 'centro-espanol-west-tampa':'Address lookup for 2306 North Howard Avenue; checked on the aerial.',
 'willcox-womens-club':'Address lookup for 312 West Stewart Street; checked on the aerial.',
 'cliff-towers-hotel-dallas':'Address lookup for the corner of North Zang and East Colorado boulevards, where the landmark form puts the hotel; the aerial does not show which of the tall buildings near the corner it is, so the pin marks the corner.',
 'hubbard-memorial-hall-dc':'Address lookup for 1156 16th Street NW, which fell in the street; moved about 27 m west onto the buildings on the aerial.',
}
