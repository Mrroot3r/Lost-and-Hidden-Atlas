# December 9, 2026: places settled from the leads queue (a scheduled leads session). Each comes from a lead in
# LEADS.md or an earlier session's note, checked in sources opened for this batch: National Register records and
# forms read from the Park Service, Wikipedia read as raw text, HMdb marker texts, the City of Colorado Springs'
# Manitou Incline page, South Dakota Game, Fish and Parks, Maine Historic Preservation Commission and Greater
# Portland Landmarks.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_rckc','label':'From the leads list: an incline trail, a canal village, a mill town and four buildings','added':'2026-12-09 11:52'}

def NR(n,label): return L('National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n)

PLACES=[
N('manitou-incline-co','Manitou Incline','Manitou Springs','co','rail','traces',38.85684,-104.93196,'site','open','hike','inclines','1907–1990',
  "A narrow-gauge funicular railway built up the side of Mount Manitou in 1907, under the ownership of Dr. Newton N. Brumback, first to reach water tanks and pipes at the top and soon run as a tourist ride. The Pikes Peak Cog Railway ran it until a rock slide in 1990 washed out the track bed and the line was not repaired. The bed is now a steep public trail of about 2,700 steps, rising some 2,000 feet in under a mile.",
  look="The straight line of the old track bed climbing the mountain, with steps along it; grades reach 68 percent. The summit house of 1958 was taken down after the line closed. Average grade 45 percent: this is a hard climb.",
  accn="Publicly owned: the lowest part by Colorado Springs Utilities, the middle by the City of Colorado Springs and the top by the US Forest Service. A free online reservation and a signed waiver are needed for every climb, from the City of Colorado Springs' Manitou Incline page; no access outside the posted hours, and it closes now and then for events or repairs. The city points visitors to the Dillon Mobility Hub, with free shuttles up Ruxton Avenue, or to the paid Iron Springs Chateau lot at 444 Ruxton Avenue ($15 for four hours, cash, when read).",
  hours='6 a.m. to 3 p.m. November to April; 6 a.m. to 6 p.m. May to October; free reservation needed',
  links=[W('Manitou Incline'),L('City of Colorado Springs: Manitou Incline','https://coloradosprings.gov/manitouincline')],brick='?'),
N('oatman-drug-company-building-az','Oatman Drug Company Building','Oatman','az','civic','standing',35.025833,-114.381944,'site','view','walk','','1915',
  "A two-storey wooden store on Main Street (old Route 66), built in 1915 during Oatman's gold boom, with a drug and general store below and offices above. It is one of the few buildings of the boom years left, having come through the 1921 fire that burned much of the town; for a while in 1916 it also held a bank, whose concrete vault is inside. It stayed a drug store into the 1950s and was used in the filming of How the West Was Won in 1962. Listed on the National Register in 2006.",
  look="A western false front of clapboard with corbels and mouldings, board-and-batten sides, a corrugated tin roof, storefront bay windows with transoms, a wrap-around porch and a second-floor balcony. The Register form (2006) says the upper windows, wood floors, doors, stairway, balcony and porch are original. Interior not checked.",
  accn="Private. The Register form of 2006 says it was then an antiques store and a home; whether a shop is open there now was not checked. Seen from Main Street, at the east end of town.",
  links=[NR('05001064','Oatman Drug Company Building'),W('List of historic structures in Oatman, Arizona')],
  apart='durlin-hotel-oatman: the hotel is another building further west on Main Street',brick='no',bcol='none',
  builder='M. H. Force',archw='National Register record and form (2006): M. H. Force, builder'),
N('st-josephs-academy-convent-portland-me',"St. Joseph's Academy and Convent (the Motherhouse)",'Portland','mes','inst','standing',43.67910,-70.29357,'exact','view','walk','','1862; 1909; 1921',
  "Two joined brick buildings of the Sisters of Mercy at 605 Stevens Avenue: St. Joseph's Academy, a three-storey Second Empire school of 1862 with a wing of about 1886, and the much larger Motherhouse (convent), built in 1909 and enlarged in 1921 to designs of the Boston firm Chickering & O'Connell. The sisters closed the Motherhouse in 2005 and sold the property. It was listed on the National Register in 2017, and the Maine Historic Preservation Commission says it has since been turned into 88 flats, 66 of them affordable, in work certified in 2019.",
  look="The Academy: red brick with rusticated granite foundation, quoins and window trim, a mansard roof and five tall chimneys. The Motherhouse: red brick Classical Revival with pedimented entrance pavilions, Ionic columns and brick pilasters, and a central tower with a copper cupola and gilded dome topped by a Celtic cross. An early iron fence runs along Stevens Avenue. Interior not checked.",
  accn="Private housing: look from Stevens Avenue only. Baxter Woods, a public park, adjoins to the south; Evergreen Cemetery is across the street.",
  links=[NR('100000806',"Saint Joseph's Academy and Convent"),L('Maine Historic Preservation Commission: Sisters of Mercy Motherhouse','https://www.maine.gov/mhpc/announcements-and-opportunities/news/tue-02082022-1200-sisters-mercy-motherhouse-605-stevens-avenue'),L("Greater Portland Landmarks: St. Joseph's Convent",'https://www.portlandlandmarks.org/st-josephs-convent')],
  brick='yes',bcol='red',arch="Chickering & O'Connell",archw="National Register form (2017): the Motherhouse designed by the Boston firm Chickering & O'Connell"),
N('palisades-village-mill-site-sd',"Village of Palisades and Patten's mill site",'Garretson','sd','town','ruins',43.68798,-96.52208,'area','public','walk','','1870s–1889',
  "A pioneer village on Split Rock Creek. Settlers homesteaded here from 1865; C. W. Patten built a feed and flour mill on the high ground in the early 1870s (the bridge marker says 1870), driven by a wooden dam across the creek, and a village of three stores, a livery barn, a blacksmith, a drug store, a hotel and a school grew round it. When Garretson was founded in 1889 at a railway junction, Palisades' buildings were moved there.",
  look="The park's marker says the mill foundation, the mill race and the tie bolts of the dam are left to mark the site, east of the marker along the creek. Where they lie exactly was not checked; the pin is the marker.",
  accn="Inside Palisades State Park, South Dakota Game, Fish and Parks; a park entrance licence is needed for every vehicle. Park hours not checked.",
  links=[L('HMdb: Village of Palisades marker','https://www.hmdb.org/m.asp?m=208239'),L('HMdb: 1908 Palisades Bridge marker','https://www.hmdb.org/m.asp?m=184708'),L('South Dakota Game, Fish and Parks: Palisades State Park','https://gfp.sd.gov/parks/detail/Palisades-State-Park')],
  apart='palisades-bridge-sd: the 1908 truss bridge is a separate structure about 300 m east',
  th=[43.68844,-96.52063],thn='King & Queen Trail parking',brick='?'),
N('waterloo-village-nj','Waterloo Village (Morris Canal Plane 4 West)','Byram Township','njn','canal','standing',40.91447,-74.75449,'site','public','walk','canal','1831–1924',
  "A canal village on the Morris Canal, which opened in 1831 and carried mostly Pennsylvania coal across New Jersey. Waterloo had an inclined plane (Plane 4 West, lifting boats 80 feet), a combined guard lock and aqueduct over the mill outflow, two mule bridges, a dam, a blacksmith shop, the canal store, workers' houses, an inn, a church and a watermill. It became an open-air museum and is now part of Allamuchy Mountain State Park.",
  look="The canal markers say most of the canal features survive, the canal store whole and the inclined plane in part: look for the plane's slope, the lock and the canal bed beside the village buildings. Interior not checked.",
  accn="Allamuchy Mountain State Park, New Jersey Division of Parks and Forestry; Wikipedia says the village grounds are open sunrise to sunset as part of the park. The state's own Waterloo Village page could not be opened when this was written, so hours were not checked there; group tours are by arrangement. Parking off Waterloo Valley Road.",
  links=[W('Waterloo Village, New Jersey'),L('HMdb: Canal Features at Waterloo','https://www.hmdb.org/m.asp?m=231652'),L('HMdb: The Morris Canal Inclined Planes','https://www.hmdb.org/m.asp?m=99054'),L('NJ Division of Parks and Forestry: Waterloo Village','https://nj.gov/dep/parksandforests/historic/waterloovillage.html')],
  th=[40.91458,-74.75765],thn='Waterloo Valley Road parking',brick='?'),
N('sts-peter-paul-church-strasburg-nd','Saints Peter and Paul Catholic Church','Strasburg','nd','worship','standing',46.13623,-100.16184,'exact','view','drive','','1909–1910',
  "A large brick Catholic church on First Avenue, built in 1909 and 1910 for $45,000 to seat about 900, for a parish of Germans from Russia; it replaced a wooden church of 1893. The Register form calls it among the most elaborate churches in rural North Dakota. The rectory beside it, in a white neoclassical style, is listed with it (1986).",
  look="Brick on a stone foundation, crossing gable roofs and an 85-foot steeple, brick corbelling and arched stained glass windows. Inside, the Register form (1986) lists domed ceilings, three carved altars, stained glass, 21 statues, a stencilled band round the walls, a carved pulpit and confessionals, and four ceiling paintings added in 1953. Interior not checked now.",
  accn="Active Catholic parish church two blocks from Main Street; seen from the street. Service times not checked from the parish's own page.",
  links=[NR('86002786','Saints Peter and Paul Catholic Church Complex'),W('Saints Peter and Paul Catholic Church Complex (Strasburg, North Dakota)')],
  brick='?',hours='?'),
N('stone-jail-row-house-tonopah-nv','Stone Jail Building and Row House','Tonopah','nv','civic','standing',38.071531,-117.230419,'area','view','walk','','1903; 1908',
  "Two small stone buildings off Water Street, once Tonopah's red-light district. The jail of 1903 replaced a timber one and was the town's first building made for a jail; after a jail was added to the new courthouse in 1907 it became a house and then, like the three-room row house of 1908 next to it, a brothel. The 1980 survey that led to their listing (1982) called the row house one of the best preserved brothels in Tonopah.",
  look="The jail: 20 by 25 feet, of uncut random stone with mortar, a corrugated metal roof and its north door opening widened for use as a garage. The row house: cut white granite. In 1980 the jail was vacant and run down; a photograph on Wikimedia Commons from 2024 shows the stone walls still standing.",
  accn="Private: look from the street only.",
  links=[NR('82003248','Stone Jail Building and Row House'),W('Stone Jail Building and Row House')],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'manitou-incline-co':"Wikipedia's coordinate for the Incline, at its foot beside the parking lots off Ruxton Avenue; the aerial shows the lots, and the track bed climbs the slope to the west.",
 'oatman-drug-company-building-az':'Register list coordinate; checked on the aerial.',
 'st-josephs-academy-convent-portland-me':'Register list coordinate (four decimals) fell on the lawn west of the buildings; moved onto the Academy building, seen on the Maine aerial.',
 'palisades-village-mill-site-sd':'Position of the Village of Palisades marker as HMdb gives it; the mill ruins are along the creek east of it and were not pinned.',
 'waterloo-village-nj':'At the HMdb canal markers at Waterloo, by the dam and lock on the aerial; the village buildings are just north and west.',
 'sts-peter-paul-church-strasburg-nd':'Register list coordinate, moved about 18 m onto the large church building seen on the aerial.',
 'stone-jail-row-house-tonopah-nv':'Register list coordinate; the aerial shows a built-up block where the two small stone buildings could not be picked out, so the pin marks the area only.',
}
