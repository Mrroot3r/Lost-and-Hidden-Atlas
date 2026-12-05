# December 5, 2026: a leads session (leadq.py next 12). Five leads from the queue that stood up as places: the old
# Sagamore Hotel in Rochester, the Davy House site in Old Salem, the Union Street Railway carbarn in New Bedford and Ninth Street Missionary Baptist Church in Lawrence, Kansas.
# Sources opened in the session: Wikipedia as raw text, the Park Service record and forms, HMdb marker pages, the
# Lawrence Journal-World, the Standard-Times (on Yahoo News), Fun 107, RocWiki and a Rochester blog.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def HM(n,t): return L('HMdb: '+t,'https://www.hmdb.org/m.asp?m=%d'%n)
BATCH={'key':'leads_mkpk','label':'Leads finished: Rochester, Old Salem, New Bedford, Lawrence','added':'2026-12-05 17:51'}
NPS='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[
N('sagamore-hotel-rochester','Sagamore Hotel (One Eleven on East), Rochester','Rochester','wny','hotel','standing',43.15662,-77.60126,'exact','view','walk','hotels','1921–1925',
  'The Sagamore was a hotel on East Avenue in Rochester\'s East End, built in the early 1920s to designs by John Armstrong of Chicago with the Rochester firm Gordon & Kaelber. The sources differ on the date: RocWiki gives 1921, a local history blog "between 1921 and 1925". It later became the East Avenue Commons and, after new owners renovated it in the 2010s, One Eleven on East, with shops on the ground floor and apartments above.',
  'The old hotel building at 111 East Avenue, from the street. Inside are private apartments; how much of the hotel\'s interior survives was not checked. The newer condominium building called The Sagamore on East, at 130 East Avenue, is a different building of about 2005.',
  '',
  'Privately owned apartment building with shops on the ground floor; look from the sidewalk on East Avenue. Street parking and downtown garages nearby.',
  [L('RocWiki: One Eleven on East','https://rocwiki.org/One_Eleven_on_East'),L('Bennel blog: The Sagamore Hotel in Rochester, New York (2012)','https://bennel.blogspot.com/2012/06/sagamore-hotel-in-rochester-new-york.html?m=1')],
  conf='mixed',th=None,thn=None,brick='?',arch='John Armstrong; Gordon & Kaelber',archw='RocWiki and the Bennel blog both name John Armstrong of Chicago, with Gordon & Kaelber'),

N('davy-house-site-salem','Davy House site (1835)','Winston-Salem (Old Salem)','nc','landmark','marker',36.08872,-80.24112,'site','public','walk','','1835–before 1900',
  'An enslaved African American man named David, called Davy, was bought by the Wachovia Administration in 1805 and became the gardener of the administrator, the botanist Ludwig von Schweinitz, who wrote in 1821 that without his help the garden could not be kept. Baptized in 1824 as Brother Christian David, he became sexton of Salem\'s African church. In 1835 a small one-room house of timber frame with brick nogging was built for him in the yard of Lot 7; he lived there until his death in 1839 and is buried in the Negro God\'s Acre at the south end of Church Street. The house was gone by 1900, and a dig in 1978 found its foundation.',
  'Old Salem\'s marker on South Church Street, south of East Bank Street (near 513 South Church Street). Whether the foundation is marked out on the ground or was covered again was not checked.',
  '',
  'Old Salem Museums & Gardens put up the marker; it stands by South Church Street, a street of the historic district, which is open to walk; Old Salem\'s FAQ welcomes leashed pets on its streets and sidewalks and sells tickets only for the interpreted buildings.',
  [HM(172141,'Davy House (1835)'),L('Old Salem Museums & Gardens: FAQs','https://www.oldsalem.org/faqs/')],
  conf='',th=None,thn=None,brick='?',apart='second-house-site-salem: the outline of Salem\'s second house on South Main Street, 125 m away; this is a different lot and house'),

N('union-street-railway-carbarn-new-bedford','Union Street Railway Carbarn (Car Barn Apartments)','New Bedford','south','rail','standing',41.65226,-70.93001,'exact','view','walk','','1910–',
  'The carbarn of the Union Street Railway, built in 1910 at Purchase and Weld streets in Weld Square, was the hub of New Bedford\'s streetcar network, which ran from 1872 to 1947. It is a large one-storey brick building filling nearly half a city block. Beside it stood the company\'s repair shop of 1897, which served first as the hall of the city\'s Semi-Centennial Industrial Exposition; it was firebombed in 1970 and later demolished, between 1978 and 2003 by Wikipedia\'s account. The carbarn is now the Car Barn Apartments.',
  'The long brick carbarn at 1959 Purchase Street and its round brick chimney, which a local radio station calls one of the city\'s best-known landmarks. The 1978 Register form describes a round-arched portal about 20 feet high, segmental-arched windows on granite sills and Doric pilasters at the corner. Interior not checked.',
  '',
  'An apartment building; look from Purchase and Weld streets. Street parking.',
  [W('Union Street Railway Carbarn, Repair Shop'),['National Register record: Union Street Railway Carbarn, Repair Shop',NPS+'78000431'],L('Standard-Times (Yahoo News): How New Bedford celebrated its first 50 years in a repair shop','https://news.yahoo.com/curious-southcoast-bedford-celebrated-first-080125416.html'),L('Fun 107: How New Bedford\'s Car Barn building got its name','https://fun107.com/how-new-bedfords-car-barn-building-got-its-name/')],
  conf='',th=None,thn=None,brick='yes'),

N('ninth-street-baptist-church-lawrence-ks','Ninth Street Missionary Baptist Church','Lawrence','ks','worship','standing',38.96774,-95.24076,'exact','view','walk','','1872–',
  'The congregation was begun in 1862 for Black residents of Lawrence by members of the New England Emigrant Aid Society. It first met on Massachusetts Street, in rooms the 2002 Journal-World says burned in Quantrill\'s raid of 1863, then moved to this lot (in 1865, says the 2013 Journal-World) and worshipped in a wooden building until the present church was finished in 1872. Long called Warren Street Baptist Church, it took the street\'s new name, Ninth Street. The vaudeville star George "Nash" Walker\'s funeral was held here in 1911, and Langston Hughes wrote of the Sunday forum held in the church. It was added to the National Register in the 2020s.',
  'The church at 847 Ohio Street, at Ninth Street. The tower on the southeast corner was added between 1910 and 1930, when the stained glass windows were also given; the pastor said in 2013 that students of the University of Kansas gave them. Look from the street; service times were not checked.',
  '',
  'An active church; look from the street. Street parking.',
  [L('Lawrence Journal-World: 150-year-old church integral to city\'s history (2013)','https://www2.ljworld.com/news/2013/mar/03/150-year-old-church-integral-citys-history/'),L('Lawrence Journal-World: Ninth Street Baptist prepares to celebrate 140th anniversary (2002)','https://www2.ljworld.com/news/2002/nov/30/ninth_street_baptist/'),W('National Register of Historic Places listings in Douglas County, Kansas')],
  conf='mixed',th=None,thn=None,brick='no',bcol='none'),
]

PIN_NOTES={
 'sagamore-hotel-rochester':'Address lookup of 111 East Avenue (point address).',
 'davy-house-site-salem':'HMdb position of the Old Salem marker "Davy House (1835)" on South Church Street; on the aerial it falls in the yard behind the houses on the east side of the street, so the precision is site.',
 'union-street-railway-carbarn-new-bedford':'Address lookup of 1959 Purchase Street (point address).',
 'ninth-street-baptist-church-lawrence-ks':'Address lookup of 847 Ohio Street (point address); the Register list gives 38.9677, -95.2407, the same spot.',
}
