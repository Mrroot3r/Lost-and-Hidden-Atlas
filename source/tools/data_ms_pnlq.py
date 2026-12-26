# December 26, 2026: four places in Panola County, Mississippi (Como, Batesville, Sardis and the country round them), claimed by
# name with choose.py --claim. Sources opened in this session: the Mississippi Department of Archives and History's inventory
# record for each building (the page that gives its name, address, construction date, style, National Register listing and the
# context written for it), read in full; and the state inventory layer for the county, which gives each building's point. The
# National Register list page for the county could not be read (the Wikipedia address answered 429 twice), so the listing dates
# come from the state records alone. Other leads are in /channel_private/panola-county-ms.md, not in this file.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'ms_pnlq','label':'Mississippi: Panola County (Como, Batesville, Sardis)','added':'2026-12-26 17:39'}

def MD(pk,t): return L('Mississippi state inventory record: '+t,'https://www.apps.mdah.ms.gov/Public/prop.aspx?id=%d&view=facts&y=900'%pk)

PLACES=[
N('como-commercial-historic-district','Como Commercial Historic District','Como','ms','town','standing',34.512200,-89.941300,'area','view','walk','',
  '1890–1915',
  'Como’s Main Street North is a small-town commercial street listed on the National Register as a historic district on July 10, 2008. The state records for its buildings give most of them dates between about 1890 and 1915. The Popular Price Store of 1899 is one of them, a two-story brick building that the record calls the only known surviving commercial building designed by Andrew Johnson with enough of its character left to be listed. The Holy Innocents church is one of its buildings. The state inventory marks some of the street’s buildings as part of the district and others as not. Not every building was looked at for this entry.',
  'Walk Main Street North from the church to the Popular Price Store and the storefronts past it.',
  'A small Mississippi main street of the 1890s to 1910s, listed in 2008.',
  'Privately owned stores on a public street. Look from the pavement; visit only the businesses that are open.',
  [MD(24813,'Popular Price Store, 215 Main Street, Como'),MD(24802,'Holy Innocents Episcopal Church, Como Commercial Historic District element')],
  conf='mixed',brick='?',stars=3,
  archw='Popular Price Store record names Andrew Johnson as its designer'),
N('batesville-historic-district','Batesville Historic District','Batesville','ms','town','standing',34.317221,-89.950869,'area','view','walk','',
  '1880s–1930s',
  'Batesville is the county seat of Panola County. Its historic district was listed on the National Register on November 12, 2003, and covers the blocks round the Public Square, with houses on Panola Avenue, Church Street and Boothe Street. The state records for buildings in it give dates from about 1880, such as the Lee House on Boothe Street, built about 1880 and credited to Andrew Johnson. The record for the Lee House gives both 1880 and “about 1888” for it, and both are kept here. The state inventory uses the district’s name for many of the houses and stores on these blocks, though the record for each was not read for this entry. The present courthouse on the square is recorded as built in 1967–68, and the square’s own older buildings were not looked at for this entry.',
  'Walk the Public Square, then Panola Avenue and Church Street. The old houses are the ones with their own front lawns.',
  'A county-seat square and the Victorian houses round it, listed in 2003.',
  'Streets are public. The houses and shops round the square are private, so look from the pavement. The square’s land belongs to the county and the city; the courthouse is a county building.',
  [MD(24731,'Lee House, 201 Boothe Street, Batesville (district element)'),MD(24742,'Panola County Courthouse, 100 Public Square, Batesville')],
  conf='mixed',brick='?',stars=3),
N('popular-price-store-como','Popular Price Store','Como','ms','shop','standing',34.512673,-89.941455,'site','view','walk','',
  '1899',
  'The Popular Price Store is a two-story brick commercial building at 215 Main Street in Como, built about 1899. The state record calls it the only known surviving commercial building designed by Andrew Johnson with enough integrity to be listed, and it was listed on the National Register on April 9, 1984. The state record gives its common name as Hope and Art Gallery and Café. Hours were not found.',
  'Look at the brick front on Main Street North.',
  'A brick Main Street store of 1899, the one commercial building in town by a local architect.',
  'Privately owned store on a public street. Visit it during its own hours, which were not found in a source read here.',
  [MD(24813,'Popular Price Store, 215 Main Street, Como')],
  conf='verified',brick='some',stars=2,arch='Andrew Johnson',
  archw='state inventory record: the only extant commercial building designed by Andrew Johnson that is listed'),
N('tait-taylor-house-como','Tait-Taylor House','Como','ms','house','standing',34.509798,-89.938323,'site','view','walk','',
  '1892',
  'The Tait-Taylor House is a Queen Anne house on Oak Avenue in Como, built in 1892 by the contractor Andrew Johnson of Sardis. It was listed on the National Register on April 9, 1984, as part of his group of buildings, and is included in the 2005 book Victorian Houses of Mississippi. The house is private, and its present condition was not checked.',
  'Look from Oak Avenue at the front of the house.',
  'An 1892 Queen Anne house by the Sardis contractor Andrew Johnson.',
  'Private house. Look from the street.',
  [MD(24785,'Tait-Taylor House, Oak Avenue, Como')],
  conf='verified',brick='?',stars=2,arch='Andrew Johnson',
  archw='state inventory record: built by Andrew Johnson, contractor, of Sardis'),
]

PIN_NOTES={
'como-commercial-historic-district':'Pin on Main Street North between the Popular Price Store and the storefronts to its south, taken as the district’s middle. On the aerial the pin is on the street block of two-story commercial buildings. Accepted as an area pin.',
'batesville-historic-district':'Pin on the Panola County Courthouse on the Public Square, taken as the district’s middle. The aerial shows the courthouse building at the pin. Accepted as an area pin.',
'popular-price-store-como':'State inventory point. On the aerial the pin is on a row of commercial buildings on the west side of Main Street North, at the store. Accepted.',
'tait-taylor-house-como':'State inventory point. The aerial shows a house with a swimming pool inside the ring at the pin. Accepted.',
}
