# Leads settled from the queue: six places that stood up, each read from its own sources.
from data_b import N
from data_ma import W

BATCH={'key':'leads_pwpm','label':'Leads: Iuka courthouse, Clark University, Fort Worth Hall, a Manitoba church and more','added':'2026-12-09 16:54'}

PLACES=[
N('old-tishomingo-county-courthouse-iuka','Old Tishomingo County Courthouse (Old Courthouse Museum)','Iuka','ms','civic','standing',34.80917,-88.18972,'exact','open','drive','burned','1870–1889',
  'Iuka became the seat of the newly formed Tishomingo County and built this courthouse in 1870 for about 5,000 dollars, a three-storey building with a tall tower on its west front. A fire in 1886 wrecked part of it; in 1888 the architect L. M. Weathers rebuilt what survived under the eye of the former governor John M. Stone, and it was back in use by the end of 1889 with two storeys, the third having been lost. The county moved to a new courthouse in 1971, and after standing empty for years the building opened in 2003 as the Old Courthouse Museum, run by the county historical and genealogical society.',
  'A two-storey brick courthouse with arched windows and doorways on the ground floor and square-headed windows above. The museum shows Native American finds, relics of the Civil War battle fought at Iuka in September 1862 and tools from a blacksmith\'s shop, and the exhibits change; the old courtroom is upstairs and weddings are still held in the building.',
  'A courthouse that lost its top floor to fire and came back as the county\'s museum.',
  'Run as a museum by the Tishomingo County Historical and Genealogical Society (a 501(c)(3)), at 203 East Quitman Street, on the corner of Liberty Street. Hours from the museum\'s own page; parking not checked.',
  [['Old Courthouse Museum','https://www.courthousemuseum.com/'],['Hill Country History: Old Tishomingo County Courthouse (1889)','https://hillcountryhistory.org/2018/08/12/old-tishomingo-county-courthouse-1889/'],['Clio: Old Courthouse Museum','https://theclio.com/entry/45064'],['National Register record 73001026','https://npgallery.nps.gov/AssetDetail/NRIS/73001026']],
  conf='', th=None, thn=None, brick='?', hours='Wednesday to Friday 9 a.m. to 4 p.m.; in summer also Saturday 9 a.m. to noon',
  arch='L. M. Weathers', archw='Hill Country History: rebuilt in 1888 by architect L. M. Weathers; the National Register record names Weathers, L. M. and Weaver, J. T.'),

N('clark-university-old-campus-worcester','Clark University: Jonas Clark Hall and the old campus','Worcester','worc','inst','standing',42.25080,-71.82310,'site','view','walk','','1887–1910',
  'Jonas Gilman Clark founded the university in 1887, and for its first years it took only graduate students. Its first building, the Main Building (now Jonas Clark Hall), was put up to plans by the Worcester architect Stephen Earle; the university\'s own history says construction began in 1888, the 1976 Register survey says built 1887, and both say Clark himself shaped the design, wanting a building that could be turned to factory use if the school failed. With 90 rooms it held the offices, library, gymnasium and classrooms. The old campus round the green, the buildings Clark gave and those of the presidency of G. Stanley Hall up to the First World War, was listed on the National Register in 1980.',
  'Jonas Clark Hall is a four-storey brick block with a five-storey centre and clock tower, on a ground floor of rock-faced granite, with granite belt courses, lintels and sills and an iron cresting above the cornice. The top of the tower later collapsed and was rebuilt to a slightly lower height. Beside it stand the brick Laboratory Building (1888), where Robert Goddard worked on rockets, and the old library (1901 to 1903, Collegiate Gothic in brick and limestone, built by Norcross Brothers). Seen from Main Street and the green; interior not checked.',
  'The college building made to become a factory if the college failed.',
  'A working private university campus in the Main South neighbourhood, bounded by Main, Woodland and Maywood streets. The buildings are seen from the street and the central green; nothing read says whether visitors may go inside. Parking not checked.',
  [W('Clark University'),['Clark University: The early years of Jonas Clark Hall','https://www.clarku.edu/news/?p=12853'],['National Register nomination (Massachusetts Historical Commission survey, 1976)','https://npgallery.nps.gov/GetAsset/7bd0297c-2927-4215-8807-6f5399d6aa59']],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red',
  arch='Stephen Earle', archw='Register survey: Clark Hall built 1887, Stephen Earle architect, though Earle\'s biography says he only advised Clark; Clark University news: Worcester architect Stephen Earle was contracted to design it'),

N('fort-worth-hall-swbts','Fort Worth Hall, Southwestern Baptist Theological Seminary','Fort Worth','tx','inst','standing',32.68268,-97.34866,'site','view','drive','','',
  'The seminary was chartered in 1908 on Baylor\'s campus in Waco and moved to Fort Worth in 1910, when people of the city gave it a 200-acre tract on what became Seminary Hill and the money for its first building. That building was named Fort Worth Hall for them. It still stands on the campus and has served for decades as a men\'s dormitory. A state historical marker of 1972 stands at West Seminary Drive and James Avenue.',
  'The seminary\'s first building, on the campus at 4616 Stanley Avenue (the street address OpenStreetMap gives for the campus), seen from the campus roads. When it was finished, its builder and what it is built of were not found; interior not checked.',
  'The building Fort Worth gave a seminary to lure it from Waco.',
  'On the private campus of Southwestern Baptist Theological Seminary; the building is a dormitory and is seen from outside. The state marker is on West Seminary Drive at James Avenue (1709 W Seminary Dr). Parking not checked.',
  [W('Southwestern Baptist Theological Seminary'),['Texas Historical Commission marker 4991','https://atlas.thc.texas.gov/Details/5439004991'],['HMdb: Southwestern Baptist Theological Seminary marker','https://www.hmdb.org/m.asp?m=264633'],['Baptist News Global: land deals and the seminary','https://baptistnews.com/article/land-deals-have-been-part-of-southwestern-seminarys-story-from-the-beginning/']],
  conf='', th=None, thn=None, brick='?'),

N('st-john-baptist-ukrainian-dolyny','St. John the Baptist Ukrainian Catholic Church','Dolyny','mb','worship','standing',50.60221,-100.43334,'exact','view','drive','cemeteries','1904–1907',
  'A Ukrainian Catholic church built between 1904 and 1907 on land given by Mychaelo Bachewich, to a cross-shaped plan under a dome that opens into the church, one of the first in Manitoba built that way, so that the interior is tall and full of light. The two sources differ on the design: the Province says the local farmers Ivan and Petro Koltusky, carpenters, designed it and directed the building; the Manitoba Historical Society says Rev. Philip Ruh designed it and the Koltuskys built it. The interior was renovated in 1984, and new entrance doors were put in in 1986. It is a Provincial Heritage Site (1992), owned by the parish.',
  'The domed cross-shaped church with its parish hall, also of 1907, and the parish cemetery. Inside are finely detailed stencilled walls and a hand-carved iconostasis by Zakharko Poloz with icons painted by Jacob Maydanyk; some of Maydanyk\'s work was replaced in 1984 with paintings by Phyllis Haynes. A Manitoba Heritage Council plaque of 1992 stands beside the church. Whether the church is open to visitors was not found.',
  'A prairie church whose dome opens to the sky above the nave.',
  'Owned by the Ruthenian Greek Catholic Parish of St. John the Baptist, on NW 2-19-22W in the Dolyny district, Municipality of Harrison Park. Seen from the grounds and the road; service times not checked. Parking not checked.',
  [['Manitoba Provincial Heritage Site No. 66','https://gov.mb.ca/chc/hrb/prov/p066.html'],['Manitoba Historical Society: St. John the Baptist Ukrainian Catholic Church, Parish Hall and Cemetery','https://mhs.mb.ca/docs/sites/stjohnbaptistukcatholic.shtml']],
  conf='mixed', th=None, thn=None, brick='?', hours='?',
  arch='Philip Ruh', builder='Ivan Koltusky; Petro Koltusky', archw='Manitoba Historical Society: designed by Rev. Philip Ruh, built by Ivan and Petro Koltusky; the Province says the Koltuskys designed it'),

N('cpr-engine-house-la-riviere','CPR engine house and turntable site','La Rivière','mb','rail','traces',49.24060,-98.67651,'site','view','drive','stations','1908–1960s',
  'In 1908 the Canadian Pacific Railway built a one-storey, fan-shaped, four-stall brick engine house and a turntable along Railway Avenue at La Rivière, on its La Rivière Subdivision, to service steam locomotives. It matched the one at Reston. Both the turntable and the engine house were pulled down in the 1960s.',
  'Parts of the concrete foundation of the engine house remain at the site, the Manitoba Historical Society says. Not checked on the ground.',
  '',
  'Along Railway Avenue in La Rivière, Municipality of Pembina. Who owns the ground was not found, and the Historical Society notes that some of its sites are on private property: look from the street and ask before going onto the land.',
  [['Manitoba Historical Society: CPR Turntable and Engine House (La Riviere)','https://mhs.mb.ca/docs/sites/cprenginehouselariviere.shtml']],
  conf='', th=None, thn=None, brick='?'),

N('john-johnston-house-yanceyville','John Johnston House','Yanceyville','nc','landmark','standing',36.43556,-79.28306,'area','view','drive','','c. 1825',
  'A two-storey frame house of about 1825, three bays wide and two deep, with a hall-and-parlor plan and Federal details. It was moved about 150 yards to where it stands about 1921, and a one-storey rear ell was added in 1990. Listed on the National Register in 1997.',
  'A private house, seen from the road. Interior not checked.',
  '',
  'Private house at 1325 NC 62 North, near Yanceyville. Look from the road only.',
  [W('John Johnston House (Yanceyville, North Carolina)'),['National Register record 97000238','https://npgallery.nps.gov/AssetDetail/NRIS/97000238']],
  conf='', th=None, thn=None, brick='?'),
]

PIN_NOTES={
 'old-tishomingo-county-courthouse-iuka':'National Register list coordinate for the listing; on the aerial it falls on a white-roofed building on the corner, taken to be the courthouse.',
 'clark-university-old-campus-worcester':'National Register list coordinate for the Clark University listing; on the aerial it falls on the central green beside the campus buildings. The pin marks the campus, not Jonas Clark Hall itself.',
 'fort-worth-hall-swbts':'OpenStreetMap building named Ft. Worth Hall on the seminary campus; on the aerial the pin is on a large building west of the long central lawn.',
 'st-john-baptist-ukrainian-dolyny':'Manitoba Historical Society coordinate for the church; on the aerial it falls on a small white building in a ring of trees.',
 'cpr-engine-house-la-riviere':'Manitoba Historical Society coordinate for the engine house site; the aerial shows open grass beside a track and no foundation that can be made out, so the pin marks the site only.',
 'john-johnston-house-yanceyville':'National Register list coordinate (Wikipedia); on the aerial it falls in trees west of NC 62 with a house at the edge of the ring, which was not confirmed as the Johnston house.',
}
