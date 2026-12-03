# December 3, 2026: Duval County, Florida (Jacksonville, Mayport, Mandarin, Fort George Island): nine places, a first
# scatter for the county, taken from the National Register listings the Atlas lacked.
# Sources opened in this session: the National Park Service records and forms (npgallery.nps.gov) for each listing;
# Wikipedia's articles; the National Park Service's Timucuan preserve hours page; the Mandarin Museum's page; Norman Studios
# tour times as a web search result quotes them; St. George church's history page.
from data_b import N
from data_ma import W
BATCH={'key':'fl_dvjx','label':'Duval County, Florida','added':'2026-12-03 00:32'}
def NR(n,t): return [t,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
PLACES=[
N('jacksonville-terminal-complex-fl','Jacksonville Terminal (Union Station), now the Prime Osborn Convention Center','Jacksonville','fl','rail','standing',30.32788,-81.67130,'exact','view','walk','','1919–',
  "The second Union Station opened in 1919 on the site of the first, and was then the largest railroad station in the South. At its peak it handled as many as 142 trains and 20,000 passengers a day. The last train used it on January 3, 1974, when Amtrak moved to a smaller station on the Northside. The old terminal was built into the Prime F. Osborn III Convention Center, which opened on October 17, 1986. The Park Service lists it as the Jacksonville Terminal Complex, architects W. B. W. Howe and Kenneth M. Murchison, with significant years 1898 and 1919.",
  'The old station building, now part of a convention centre. The Register form describes the Italian Villa-style complex; what survives inside was not checked.',
  '','1000 West Bay Street. A city convention venue: you can see the outside from the street; the public can go in when an event is on. Nothing was read about tours. Parking not checked.',
  [NR('76000590','National Register record: Jacksonville Terminal Complex'),W('Prime F. Osborn III Convention Center')],brick='?',arch='W. B. W. Howe; Kenneth M. Murchison',archw='National Park Service record',conf='mixed'),
N('red-bank-plantation-house-jacksonville','Red Bank Plantation House','Jacksonville','fl','landmark','standing',30.28389,-81.65250,'exact','view','drive','','1854–1857',
  "The Red Bank name was in use by 1793, under Spanish rule. Albert Gallatin Philips ran a 450-acre slave plantation here. His first house, of wood, burned, so he built this two-storey house of red clay bricks made on the property between 1854 and 1857; Wikipedia says it was then the only brick building between Jacksonville and Palatka. After the Civil War the family sold off the land for streets, and in the 1920s the house's front door, now facing the wrong way, was moved to the other side. It served as a restaurant until 1937 and is a private home again, said to be the second oldest still used as a home in Jacksonville.",
  'The red brick house on Greenridge Road in the Colonial Manor streets of San Marco. Interior not checked.',
  '','Private home at 1230 Greenridge Road: look from the street only and do not go onto the property.',
  [NR('72000311','National Register record: Red Bank Plantation'),W('Red Bank Plantation House')],brick='yes',bcol='red',conf='mixed'),
N('epping-forest-duval-fl','Epping Forest (du Pont estate, now Epping Forest Yacht Club)','Jacksonville','fl','inst','standing',30.24833,-81.64056,'site','ask','drive','','1926–',
  "Alfred I. du Pont and his wife Jessie Ball du Pont moved to Jacksonville in 1925 and had this 25-room, 15,000-square-foot mansion built on the St. Johns River at Christopher Point. Local architects Marsh and Saxelbye designed it in Mediterranean Revival style with Gothic, Spanish Renaissance and Baroque touches; Alfred designed the formal English gardens and a lion's-head fountain. It was named for Mary Ball Washington's Virginia plantation. After Jessie died in 1970 it passed to the Charter Company's chief, Raymond K. Mason, and in 1984 Gate Petroleum bought the 58 acres: about 11 acres with the mansion, gardens and boathouse became the Epping Forest Yacht and Country Club, the rest a gated housing development. Listed on the National Register in 1973.",
  'The mansion, gardens and riverfront boathouse, kept as a club. Interior not checked.',
  '','A members\' yacht club on a private estate and a gated community: it is not open to the public. Ask the club about any event or visit.',
  [NR('73000576','National Register record: Epping Forest'),W('Epping Forest (Jacksonville)')],brick='?',arch='Marsh and Saxelbye',archw='Wikipedia, citing the Epping Forest Yacht Club history',conf='mixed'),
N('klutho-house-jacksonville','Henry John Klutho House','Jacksonville','fl','landmark','standing',30.34667,-81.65500,'exact','view','walk','','1908–',
  "The house was designed and lived in by the New York architect Henry John Klutho, who helped rebuild Jacksonville after the Great Fire of 1901. It stands at 28-30 West 9th Street and went on the National Register on December 19, 1978. Wikipedia files it as Prairie School architecture; the Park Service record gives significant years of 1908 and 1925.",
  'A Prairie School house by the architect who shaped post-fire downtown. Its materials were not checked.',
  '','28-30 West 9th Street, Springfield. Use of the building and any visiting hours were not checked: look from the street.',
  [NR('78000939','National Register record: Henry John Klutho House'),W('Henry John Klutho House')],brick='?',arch='Henry John Klutho',archw='Wikipedia and the National Park Service record',conf='mixed'),
N('st-johns-river-light-mayport','St. Johns River Light (Old Mayport lighthouse)','Mayport, Jacksonville','fl','light','standing',30.39355,-81.42597,'exact','view','drive','','1858–1929',
  "The third lighthouse at the mouth of the St. Johns River, lit in 1859 and the oldest building left in Mayport. The first (1830) was too near the water; the second (1835) was blocked by dunes and undermined by erosion. Confederate authorities put the light out in 1861; it was relit on July 4, 1867. It was decommissioned in 1929 and replaced by a lightship. In the 1940s the Navy took the land for Naval Station Mayport, tore down an attached building and raised the ground about seven feet, so the original door is buried and the tower can be entered only through a window eight feet up. It is 85 feet tall: a red brick tower, slate stairs and balcony, and a white watch room under a copper cupola. Restored in 1980.",
  'The red brick tower and its copper-roofed lantern, seen across the base fence.',
  '','On Naval Station Mayport. Sources disagree on access: one says the tower is not open to the public, one says visitors with a pass once could enter, another that the base has been closed to the public since 9/11. A search result says it can be seen from outside the fence, from the road east of the Mayport ferry and from Lighthouse Park by the ferry. Check with the Mayport Lighthouse Association or base security; do not enter the base without permission.',
  [NR('76002237','National Register record: St. John\'s Lighthouse'),W('St. Johns River Light')],brick='yes',bcol='red',conf='mixed'),
N('norman-studios-jacksonville','Norman Studios (Norman Film Manufacturing Company)','Jacksonville','fl','civic','standing',30.33379,-81.59365,'exact','open','walk','','1916–',
  "Built in 1916 as Eagle Film Studios, when Jacksonville called itself the Winter Film Capital of the World, it was bought in 1920 by Richard E. Norman. His studio made silent films with all-Black casts and heroes from 1919 to 1928: eight features and many shorts, of which only The Flying Ace survives, restored by the Library of Congress. It is the only studio left from Jacksonville's early film years, and became a National Historic Landmark on October 31, 2016. Five buildings make up the site; it is now the Norman Studios Silent Film Museum.",
  'The restored studio buildings and museum. Interior not checked beyond the museum use.',
  '','6337 Arlington Road. Hours come from a web search result quoting a 2025 News4Jax article and the museum\'s blog; one directory said tours are by appointment only, so check the museum\'s own page. Parking not checked.',
  [NR('14001084','National Register record: Norman Film Studios'),W('Norman Studios')],hours='First and third Saturdays, 11 a.m. to 3 p.m., free drop-in tours (check normanstudios.org)',brick='?',conf='mixed'),
N('mandarin-store-post-office-jacksonville','Mandarin Store and Post Office (Walter Jones store)','Mandarin, Jacksonville','fl','civic','standing',30.16083,-81.65972,'exact','open','drive','','1911–1964',
  "A general store and post office that ran from 1911 to 1964. It is now a museum of the Mandarin Museum and Historical Society with some of the store's original furnishings and period goods. It was listed on the National Register on October 1, 2001.",
  'Original store furnishings and period memorabilia inside.',
  '','12471 Mandarin Road, run by the Mandarin Museum and Historical Society. Open the first Saturday of each month, free, per the museum\'s page. The society\'s main museum is a few blocks away at 11964 Mandarin Road. Parking not checked.',
  [NR('01001056','National Register record: Mandarin Store and Post Office'),W('Mandarin Store and Post Office'),['Mandarin Museum & Historical Society','https://www.mandarinmuseum.org/']],hours='First Saturday of each month, 10 a.m. to 2 p.m.; free',brick='?',conf='mixed'),
N('st-george-episcopal-church-fort-george-island','St. George Episcopal Church, Fort George Island','Fort George Island, Jacksonville','fl','worship','standing',30.41333,-81.43000,'exact','open','drive','','1882–',
  "A Carpenter Gothic board-and-batten church with a steep gable roof, lancet windows and a bell tower, designed by Robert S. Schuyler of Fernandina. Bishop John Freeman Young started the mission in 1877; the church's own history says it was finished and consecrated in 1884, while the historical marker says it was built in 1882 (Wikipedia gives 1882-1883): the dates differ. The 1883 stained glass survives, including the St. George and the dragon window over the altar. The building is said to be essentially unchanged; it was restored in 1987 and listed on the National Register in 2002.",
  'Original 1883 stained glass and the unaltered board-and-batten body. The church is on Fort George Island among the state park\'s old plantation sites.',
  '','10560 Fort George Road. Service time: the Diocese of Florida lists Sundays at 9:30 a.m.; the church\'s own history page gave no time, so check by phone, (904) 251-9272.',
  [NR('02000839','National Register record: St. George Episcopal Church'),W('St. George Episcopal Church (Jacksonville)'),['Historic St. George (the church\'s own page)','https://saintgeorgejax.org/historic-st-george']],hours='Sundays 9:30 a.m. (Diocese of Florida listing; confirm by phone)',brick='no',bcol='none',arch='Robert S. Schuyler',archw='Wikipedia and the church\'s history page',conf='mixed'),
N('fort-caroline-national-memorial-fl','Fort Caroline National Memorial','Jacksonville','fl','fort','traces',30.38490,-81.49689,'area','public','drive','','1564–1565',
  "French Protestant settlers led by René de Laudonnière founded Fort Caroline on June 22, 1564. Spanish troops under Pedro Menéndez de Avilés took it on September 20, 1565, after Menéndez had founded St. Augustine, and the Spanish held the site as San Mateo until 1569. The fort's exact site is unknown. The Park Service made the memorial in 1953 near the point where Laudonnière landed, which scholars accept as near the real fort. A near full-scale interpretive model of the fort stood there; Wikipedia reports a 2025 announcement that it would be pulled down because of flooding and rebuilt on higher ground.",
  'A memorial on the river bluff with trails; the model fort may be gone or moved, which was not checked.',
  '','Run by the National Park Service as part of the Timucuan preserve. Grounds open Wednesday to Sunday 9 a.m. to 5 p.m., closed Thanksgiving, December 25 and January 1 (the NPS hours page, updated January 2024). Fees and parking not checked.',
  [W('Fort Caroline'),['National Park Service: hours at Timucuan preserve','https://www.nps.gov/timu/planyourvisit/hours.htm']],hours='Wednesday to Sunday 9 a.m. to 5 p.m.; closed Thanksgiving, December 25, January 1',brick='?',conf='mixed'),
]
PIN_NOTES={
'jacksonville-terminal-complex-fl':'Wikipedia coordinate for the convention centre, which holds the old terminal.',
'red-bank-plantation-house-jacksonville':'Wikipedia coordinate for 1230 Greenridge Road.',
'epping-forest-duval-fl':'Wikipedia coordinate for the club on the river.',
'klutho-house-jacksonville':'Wikipedia coordinate for 28-30 West 9th Street.',
'st-johns-river-light-mayport':'Wikipedia coordinate for the tower on the naval station.',
'norman-studios-jacksonville':'Wikipedia coordinate for the studio buildings on Arlington Road.',
'mandarin-store-post-office-jacksonville':'Wikipedia coordinate for 12471 Mandarin Road.',
'st-george-episcopal-church-fort-george-island':'Wikipedia coordinate for the church on Fort George Road.',
'fort-caroline-national-memorial-fl':'Register coordinate for the memorial; the true fort site is unknown, so the pin marks the area.',
}
