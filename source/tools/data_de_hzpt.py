# November 29, 2026: Delaware, fifth pass, spread over Kent and Sussex counties. Ground taken with
# tools/choose.py --thinnest. Facts come only from the linked sources read in this session: the Park Service's
# Register records and nomination forms and Wikipedia articles read as raw text. Hours and owners were mostly not
# found on the pages of whoever runs these places, and each entry says so.
from data_b import N
from data_ma import W

NPS='https://npgallery.nps.gov/AssetDetail/NRIS/'

BATCH={'key':'de_hzpt','label':'Delaware: houses, churches, a depot and a broiler house, Kent and Sussex','added':'2026-11-29 04:31'}

PLACES=[
N('first-broiler-house-georgetown','First Broiler House','Georgetown','de','curio','standing',38.63583,-75.45444,'area','ask','drive','','1923',
  'A 16-foot-square wood-frame chicken house kept at the University of Delaware\'s agricultural experiment station near Georgetown as an example of the colony brooder houses Delaware farmers built in the 1920s. It housed 500 chicks and was heated by a coal stove. By the Register form it stands for the start of the commercial broiler industry: in 1923 Mrs. Wilmer Steele of Ocean View raised 500 chicks for meat and sold the 387 that survived, and her flock grew to about 10,000 within three years. Wikipedia names her Cecile Steele and says she had meant to order 50 chicks and was shipped 500; the Register form does not tell that. The house was moved from the Steele farm and restored.',
  'The little barn-red house with its two windows and door; the form says much of the original oak framing and the original windows and door remain, with a new wood-shingle roof. Interior not checked.',
  'The henhouse that started Delaware\'s broiler business.',
  'It stands on the grounds of the University of Delaware\'s Carvel Research and Education Center, 16483 County Seat Highway, Georgetown. No page read says the house is open to visitors; the centre holds occasional field tours. Ask the centre (302-856-7303) before going. Parking not checked.',
  [['National Register record: First Broiler House',NPS+'74000607'],W('First Broiler House')],
  brick='no'),

N('milford-railroad-station','Milford Railroad Station','Milford','de','rail','standing',38.91065,-75.43204,'area','view','drive','stations','early 1860s',
  'A one-storey, five-bay brick station with a hipped roof and wide overhangs, built in the early 1860s soon after the railroad reached Milford. The Register form says atlases show an engine house, turntable and then the station on the site, and that the long platform roofs on both sides have since been removed. Brick pilasters stand between the openings; the windows are six-over-six with fanlights under relieving arches. A marble plaque on the west end marks the opening of the railroad. The railroad let farmers ship peaches and other crops cheaply. Wikipedia says the track behind it still carries a freight line and that a business has used the building.',
  'The brick pilasters and arched, fanlit windows, the baggage door on the track side and the marble plaque at the west end. Interior not checked.',
  'A brick depot of the early 1860s that carried Milford\'s peaches.',
  'The form (1983) lists Conrail as owner; present owner not checked. It stands beside an active freight line, so look from the street and do not walk on the tracks. Hours and parking not checked.',
  [['National Register record: Milford Railroad Station',NPS+'83001356'],W('Milford station (Delaware)')],
  brick='yes',bcol='red'),

N('old-fire-house-milford','Old Fire House (Carlisle Fire Company), Milford','Milford','de','civic','standing',38.91458,-75.43027,'site','view','drive','','1925',
  'Built in 1925 as the Carlisle Fire Company\'s house and as the town\'s community centre and library, at a cost of $87,000 raised by the company in drives. The Register form describes a two-storey square brick building with a projecting two-storey entrance wing and stair tower, Flemish-bond brick, a corbelled brick cornice and pre-cast concrete door surrounds, keystones and signboards. It held the 400-seat Charles E. Varney Auditorium. The three vehicle doors on the north side were kept. In 1979 it was converted to commercial use, with new single-light windows and two west doors filled in.',
  'The three tall engine doors, the corbelled cornice and the concrete trim, on a triangular lot beside the Mispillion River. Interior not checked.',
  'A 1925 firehouse that was also a community hall.',
  'A commercial property in 1981 (shopping-centre owner named on the form); present use and ownership not checked. Look from Church Avenue. Parking not checked.',
  [['National Register record: Old Fire House',NPS+'83001381']],
  brick='?'),

N('brecknock-camden','Brecknock (Howell\'s Mill Seat)','Camden','de','landmark','standing',39.12389,-75.53611,'area','view','drive','','before 1700 to 1880s',
  'A house in four sections. The first, one brick room, possibly dates before 1700; a brick section was added in the 1740s, a 2 1/2-storey frame main house in the mid-1700s, and a four-room frame apartment built for the wagon driver in the 1880s. It stood at Howell\'s mill seat. Wikipedia says it was recorded by the Historic American Buildings Survey.',
  'The mix of old brick and frame sections, each added at a different time. Interior not checked.',
  'A house that grew in four pieces over two centuries.',
  'The pin falls inside Brecknock Park on the map; whether the house is part of the park, its owner and any opening were not found. Parking and a public viewpoint were not checked. Look only from public roads.',
  [['National Register record: Brecknock',NPS+'74000596'],W('Brecknock (Camden, Delaware)')],
  brick='?'),

N('eden-hill-dover','Eden Hill','Dover','de','landmark','standing',39.15139,-75.53694,'site','view','drive','','1749',
  'Built in 1749 by Nicholas Ridgely, a Colonial Supreme Court justice of Delaware, whose family bought the land in 1748. It is a stuccoed house in two sections with gable roofs: a double-pile, side-hall, three-bay block to the south and a lower two-bay part of two rooms to the north. Wikipedia says the state transportation department later acquired it and that it was renovated for use by the state\'s supreme court.',
  'The stuccoed 1749 walls and the two gabled blocks of different heights. Interior not checked.',
  'The Ridgely family house of 1749 beside the capital.',
  'Government-owned according to Wikipedia; whether it can be visited was not found. Look from the public road. Parking not checked.',
  [['National Register record: Eden Hill',NPS+'73000487'],W('Eden Hill (Dover, Delaware)')],
  brick='no'),

N('tyn-head-court-dover','Tyn Head Court (Wethered Court)','Dover','de','landmark','standing',39.15417,-75.47667,'site','view','drive','','c. 1740',
  'The land was a 650-acre tract called Tyn Head Court, taken up before 1680 and patented to Griffith Jones and John Glover in 1681 under William Penn\'s government. The surviving house, about 1740, is a two-storey, three-bay, stuccoed brick dwelling with a gambrel roof, on the part of the tract that went to the Sykes family; James Sykes was a Delaware delegate to the Continental Congress in 1777 and 1778. It is east of Dover.',
  'The gambrel roof over a stuccoed brick house, one of few such in the area. Interior not checked.',
  'A gambrel-roofed brick house on a tract granted in 1681.',
  'Treat as private; owner and any visiting were not found. Look from the public road. Parking not checked.',
  [['National Register record: Tyn Head Court',NPS+'73000490'],W('Tyn Head Court')],
  brick='no'),

N('mordington-frederica','Mordington (Douglass House)','Frederica','de','landmark','standing',38.96861,-75.49417,'area','view','drive','','c. 1785',
  'A 2 1/2-storey, three-bay, double-pile Georgian brick house of about 1785 near Frederica, with a lower frame and brick wing to the east that was replaced in the late 1960s. Its two original main doorways and most of the original interior woodwork were removed to the Winterthur Museum, so what remains outside is the Georgian shell. Wikipedia lists the house as recorded by the Historic American Buildings Survey.',
  'The brick Georgian front; the missing doorways are a Winterthur story rather than something to see here. Interior not checked.',
  'A Georgian brick house whose doorways are in a museum.',
  'Treat as private; owner and any visiting were not found. Look from the public road. Parking not checked.',
  [['National Register record: Mordington',NPS+'73000494'],W('Mordington (Frederica, Delaware)')],
  brick='?'),

N('star-hill-ame-church-camden','Star Hill AME Church (Star Hill Museum)','Camden','de','worship','standing',39.10167,-75.53611,'site','view','drive','cemeteries','c. 1866',
  'A one-storey, three-bay, gable-roofed frame church of about 1866 in a vernacular Gothic Revival style, with a small bell tower on the roof ridge, and an adjoining cemetery. Burials are believed to begin with the founding in the 1860s, though the earliest marked grave is from the early 1890s. It is a daughter church of Zion AME Church nearby and the focus of Star Hill, an early African American settlement in Kent County. Wikipedia says the church now houses the Star Hill Museum, with exhibits on Black history in Kent County, slavery and the Underground Railroad.',
  'The plain Gothic Revival frame church with its ridge-top bell and the graves beside it. Museum interior not checked.',
  'A small 1860s Black church that is now a local museum.',
  'No page of the museum or church was found, so hours are not known; a directory lists it but is not a source. Look from the road and the cemetery edge, and go in only if it is open. Parking not checked.',
  [['National Register record: Star Hill AME Church',NPS+'94001389'],W('Star Hill AME Church')],
  brick='no'),

N('woodside-methodist-church','Woodside Methodist Episcopal Church','Woodside','de','worship','standing',39.07194,-75.5675,'site','view','drive','','1889',
  'A rectangular frame church of 1889 in the Late Gothic Revival style, 50 feet 4 inches by 30 feet 6 inches, with a steeply pitched gable roof and a bell tower capped by a steepled square belfry. It is now Woodside United Methodist Church on Main Street.',
  'The steep gable and steepled belfry on Main Street. Interior not checked.',
  'A steepled Methodist church of 1889 on a village main street.',
  'The congregation\'s own page was not found, so service times are not known; look from the street. Parking not checked.',
  [['National Register record: Woodside Methodist Episcopal Church',NPS+'96000107'],W('Woodside Methodist Episcopal Church')],
  brick='no'),

N('fishers-paradise-lewes','Fisher\'s Paradise (Paradise Point)','Lewes','de','landmark','standing',38.78361,-75.15722,'site','view','drive','','c. 1780 (kitchen wing 1740s)',
  'A 2 1/2-storey, three-bay frame house of about 1780 sheathed in cedar shingles, with a gable roof and dormers, on Pilottown Road near Lewes. Its kitchen wing is the only part of the original 1740s house left, and the 1972 Register photographs show the exposed nogging (brick filling between the timbers) in that wing.',
  'The shingled house and its restored porch from the road. Interior not checked.',
  'A shingled house around a 1740s kitchen wing.',
  'Treat as private; owner and any visiting were not found. Look from Pilottown Road only. Parking not checked.',
  [['National Register record: Fisher\'s Paradise',NPS+'72000298'],W('Fisher\'s Paradise')],
  brick='no'),

N('spring-banke-clarksville','Spring Banke','Clarksville','de','landmark','standing',38.5525,-75.14,'area','view','drive','','1700s',
  'A small house in two sections, both built of oak and gum framing. The earlier is 1 1/2 storeys with one room on each floor; the later is two storeys with cypress siding. Wikipedia, drawing on the Register listing, calls it a rare example of the small 18th-century houses lived in by tenants, small farmers and other colonists of limited means. The 1976 Register photographs show the pit-saw marks on the rafters of the older part.',
  'The two sections side by side, the older low and one-roomed. Interior not checked.',
  'A tenant farmer\'s house of the 1700s, rare for being so ordinary.',
  'Treat as private; owner and any visiting were not found. Look only from public roads. Parking not checked.',
  [['National Register record: Spring Banke',NPS+'76000584'],W('Spring Banke')],
  brick='no'),

N('trinity-methodist-church-bridgeville','Trinity Methodist Episcopal Church','Bridgeville','de','worship','standing',38.75361,-75.67806,'area','view','drive','','1885',
  'A two-storey frame Gothic Revival church built in 1885 near Bridgeville, with a gable roof and corner pilasters with lancet insets. A Sunday-school annex is attached. Wikipedia files it among the Carpenter Gothic churches of Delaware.',
  'The lancet insets on the corner pilasters. Interior not checked.',
  'A carpenter-Gothic church of 1885 in farm country.',
  'The congregation\'s page was not found, so service times are not known; look from the road. Parking not checked.',
  [['National Register record: Trinity Methodist Episcopal Church',NPS+'78000916'],W('Trinity Methodist Episcopal Church (Bridgeville, Delaware)')],
  brick='no'),

N('wctu-fountain-rehoboth-beach','Woman\'s Christian Temperance Union Fountain','Rehoboth Beach','de','curio','standing',38.71667,-75.07611,'area','view','drive','','1929',
  'A granite drinking fountain, six feet tall and three feet wide, put up in 1929 by the Woman\'s Christian Temperance Union to mark the fiftieth anniversary of its Delaware branch, at Rehoboth Beach. The Register listing, from 1977, is for the fountain alone.',
  'The small granite fountain itself, standing on public ground in Rehoboth Beach. The pin comes from the Register record; confirm the spot on arrival.',
  'A granite water fountain from the Prohibition years.',
  'Stands by the Rehoboth Beach boardwalk street, which looks like city ground; the owner and whether it still gives water were not checked. The pin is approximate. Parking not checked.',
  [['National Register record: Woman\'s Christian Temperance Union Fountain',NPS+'09000052'],W('Woman\'s Christian Temperance Union Fountain')],
  brick='no'),
]

PIN_NOTES={
 'first-broiler-house-georgetown':'From the Register record and Wikipedia; checked on the aerial.',
 'milford-railroad-station':'From the Register record and Wikipedia; checked on the aerial.',
 'old-fire-house-milford':'From the Register record and Wikipedia; checked on the aerial.',
 'brecknock-camden':'From the Register record and Wikipedia; checked on the aerial.',
 'eden-hill-dover':'From the Register record and Wikipedia; checked on the aerial.',
 'tyn-head-court-dover':'From the Register record and Wikipedia; checked on the aerial.',
 'mordington-frederica':'From the Register record and Wikipedia; checked on the aerial.',
 'star-hill-ame-church-camden':'From the Register record and Wikipedia; checked on the aerial.',
 'woodside-methodist-church':'From the Register record and Wikipedia; checked on the aerial.',
 'fishers-paradise-lewes':'From the Register record and Wikipedia; checked on the aerial.',
 'spring-banke-clarksville':'From the Register record and Wikipedia; checked on the aerial.',
 'trinity-methodist-church-bridgeville':'From the Register record and Wikipedia; checked on the aerial.',
 'wctu-fountain-rehoboth-beach':'From the Register record and Wikipedia; checked on the aerial.',
}
