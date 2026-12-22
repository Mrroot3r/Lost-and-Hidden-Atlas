# Leads settled on December 22, 2026 (a scheduled leads run). Every fact below is from a page read that day:
# Wikipedia (Omni William Penn Hotel; Grand Lodge of Massachusetts; Davidsonville Historic State Park; G.L. Stocker
# Blacksmith Shop), the Encyclopedia of Alabama (Southside Baptist Church), the Canadian Register of Historic Places and the
# City of Greenwood (Greenwood Courthouse), Arkansas State Parks (Davidsonville), the University of Arkansas Davidsonville
# project page, the National Register record for the Stocker shop and Missouri River Tourism's Dakota Sunset Museum page.
from data_b import N
from data_ma import W

BATCH={'key':'leads_tdkr','label':'Leads settled (Dec 22)','added':'2026-12-22 14:52'}

PLACES=[
N('omni-william-penn-hotel-pittsburgh','Omni William Penn Hotel','Pittsburgh','paw','hotel','standing',40.44065,-79.99656,'site','open','drive','hotels','1915–',
  'A big downtown hotel on Mellon Square, built in 1915 and 1916 for about $6 million and opened on March 11, 1916, with the Pittsburgh Chamber of Commerce gala on its first night. The first building took the western half of the block; Eugene Eppley paid for an addition in 1929 that filled the eastern half, brought the rooms to 1,600 and put an Art Deco ballroom by the designer Joseph Urban on top. It was listed on the National Register in 1985 and is still a working hotel.',
  look='The hotel at 530 William Penn Place, facing Mellon Square. The Terrace Room restaurant dates from 1916 and has a mural the length of a wall, "The Taking of Fort Pitt". What else survives inside was not checked.',
  accn='A working hotel (Omni Hotels); the lobby and restaurant are open to guests and diners. Downtown street parking and garages. Its own page was not read, so hours were not checked.',
  links=[W('Omni William Penn Hotel')],hours='?',brick='?'),
N('masonic-temple-boston','Masonic Temple (Grand Lodge of Massachusetts)','Boston','bos','lodge','standing',42.35250,-71.06416,'site','view','walk','',
  '1898–',
  'The home of the Grand Lodge of Masons in Massachusetts, at the corner of Tremont and Boylston Streets facing the Common. The Grand Lodge had laid a cornerstone for an earlier temple at Tremont Street and Temple Place in 1830, then bought the Winthrop House on this corner in 1859. That building burned on April 6, 1864, and its replacement, dedicated on June 24, 1867, was partly burned in 1895. The present building was begun with a cornerstone in June 1898 and dedicated on December 27, 1899.',
  look='The building at the corner of Tremont and Boylston Streets. For years shops took the street floor; in 2017 it became a restaurant, and the Masonic entrance is on Boylston Street. Interior not checked.',
  accn='The Grand Lodge\'s own building; look from the street or the Common. The restaurant on the street floor is open to its diners; the lodge rooms were not checked for visits.',
  links=[W('Grand Lodge of Massachusetts')],brick='?'),
N('southside-baptist-church-birmingham','Southside Baptist Church','Birmingham','al','worship','standing',33.50054,-86.79841,'site','view','drive','',
  '1911–',
  'A Baptist congregation that began in 1884 as First Baptist Church\'s Southside Mission and was organized as Southside Baptist Church in 1886, when its members finished their own building. Its minister that year, J. J. D. Renfroe, used his place to help bring Howard College to Birmingham in 1887. The first church burned, and the present Greek Revival church was built in 1911.',
  look='The church at 1016 19th Street South, at 11th Avenue South: a temple front of six columns under a pediment with the church\'s name in the frieze, up a broad flight of steps; the walls are pale and smooth in a 2012 photograph. Interior not checked.',
  accn='An active church. Look from the street; its own page gives no service times.',
  links=[['Encyclopedia of Alabama: Southside Baptist Church','https://encyclopediaofalabama.org/media/southside-baptist-church/'],['Southside Baptist Church','https://southsidebaptistchurch.cloversites.com/']],brick='no',bcol='maybe'),
N('greenwood-courthouse-bc','Greenwood Courthouse (City Hall)','Greenwood','bc','gov','standing',49.09007,-118.67573,'exact','open','drive','',
  '1902–',
  'Built in 1902 and 1903 as the provincial government building and courthouse, the first seat of the Supreme Court of British Columbia in the interior, at the corner of Government and Deadwood Streets in the copper-boom town of Greenwood. Court sat here from 1903 to 1953; the building has also served as a museum and is now the City Hall. It is a four-storey wooden building, designed by the architect George D. Curtis, and is on the Canadian Register of Historic Places.',
  look='The upstairs courtroom, 32 by 49 feet with a 24-foot ceiling of oil-finished coast cedar, stained-glass skylights for the saints of England, Scotland and Ireland, and windows with the coats of arms of the seven provinces of 1902. In the basement is the original cell, and two more added after miners escaped through its granite walls (City of Greenwood).',
  accn='City of Greenwood; the main floor holds the city offices. The city\'s page says the courthouse may be seen free on a self-guided visit of 30 to 45 minutes, and guided visits are booked through the Greenwood Museum and Visitor Centre, 214 South Copper Avenue (May to October). The courthouse\'s own opening times were not given.',
  links=[['Canadian Register of Historic Places: Greenwood Courthouse','https://historicplaces.ca/en/rep-reg/place-lieu.aspx?id=22362'],['City of Greenwood: visiting','https://www.greenwoodcity.com/tourism-visitors/visiting/'],['City of Greenwood: heritage and history','https://www.greenwoodcity.com/community-events/heritage-history/']],
  hours='?',brick='no',bcol='none',arch='George D. Curtis',archw='Canadian Register of Historic Places: "Prominent BC architect George D. Curtis was commissioned to design and oversee construction"; the City of Greenwood\'s page gives him as G.C. Curtis'),
N('davidsonville-townsite','Davidsonville townsite (Davidsonville Historic State Park)','Pocahontas','ar','town','traces',36.15835,-91.05689,'area','public','walk','',
  '1815–1830s',
  'A frontier river town on the Black River, founded in 1815, that quickly became the leading town of northeast Arkansas Territory. It had the territory\'s first post office in 1817, its first land office in 1820 and its first courthouse in 1822; from 1829 the county seat moved away, and by the 1830s the town was abandoned. The townsite became a state park by an act of 1957, and archaeologists have worked there since 1972, uncovering streets, foundations and artifacts.',
  look='Little is left above ground: the grid of streets round the courthouse square is now a grassy field with a few trees. A self-guided walking trail (the Historic Townsite Trail) crosses it, and the visitor centre shows finds from the digs and a replica 1820s flatboat. The park holds two cemeteries.',
  accn='Davidsonville Historic State Park, Arkansas State Parks, 8047 Highway 166 South. Parking by the park; the townsite trail starts there. Guided townsite tours are given at times through the year.',
  links=[W('Davidsonville Historic State Park'),['Arkansas State Parks: Davidsonville','https://www.arkansasstateparks.com/parks/davidsonville-historic-state-park'],['University of Arkansas: about the park','https://davidsonville.cast.uark.edu/about/park']],
  th=[36.15698,-91.05642],thn='Park parking lot',
  hours='Visitor centre: March to November daily 8 a.m. to 5 p.m.; December to February Mon to Fri 8 to 5, Sat and Sun 1 to 5',brick='no',bcol='none'),
N('stocker-blacksmith-shop-gettysburg','G. L. Stocker Blacksmith Shop','Gettysburg','sd','industry','standing',45.01111,-99.95694,'site','open','drive','',
  '1901–',
  'A false-front building put up in 1901 for the Gettysburg chapter of the Women\'s Relief Corps, the women\'s auxiliary of the Grand Army of the Republic, and known as Meade W.R.C. Hall. George L. Stocker bought it in 1920 and it became his blacksmith shop. It was listed on the National Register in 1996, and in 2000 the Dakota Sunset Museum acquired it, fully equipped, as one of the last complete blacksmith shops in South Dakota.',
  look='A false-front shop with a main section and a rear addition. The museum says the shop still holds its equipment and gives free tours of it.',
  accn='Owned by the Dakota Sunset Museum, 205 West Commercial Avenue, Gettysburg, (605) 765-9480, open all year; tours of the museum, country school, barn and blacksmith shop are free. Whether the shop stands on Main Street, where the Register puts it, or has been moved to the museum grounds was not confirmed: ask at the museum.',
  links=[W('G.L. Stocker Blacksmith Shop'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/96000744'],['Missouri River Tourism: Dakota Sunset Museum','https://sdmissouririver.com/directory/view/dakota-sunset-museum']],
  conf='mixed',hours='?',brick='?',arch='Arthur Hurley',archw='National Register record 96000744, architect: "Hurley, Arthur"'),
]

PIN_NOTES={
 'omni-william-penn-hotel-pittsburgh':'Address match for 530 William Penn Place; the pin marks the hotel block.',
 'masonic-temple-boston':'Address match for 186 Tremont Street, at the corner of Boylston Street.',
 'southside-baptist-church-birmingham':'Address match for 1016 19th Street South.',
 'greenwood-courthouse-bc':'Address match for 202 South Government Avenue.',
 'davidsonville-townsite':'The Wikipedia coordinate for the park. On the aerial it falls on a park building among trees by the park road; the townsite field itself could not be picked out, so the pin marks the area. Parking is the lot OpenStreetMap maps by the park road, seen on the aerial.',
 'stocker-blacksmith-shop-gettysburg':'The Wikipedia coordinate for the Register listing on Main Street. On the aerial it falls between small buildings on a residential block; the shop could not be told apart from them, and it is not confirmed that the shop is still there.',
}
