# December 10, 2026: a leads session (PROMPTS.md job 3), sixteen leads from tools/leadq.py. Six stood up as places:
# the Austin Dam ruins in Potter County, Pennsylvania; the Lewis Mill near Jefferson, Maryland; the Dallas Power
# and Light Building; the old Salt Sulphur Springs resort near Union, West Virginia; the Mackay Estate gate lodge
# at East Hills, New York; and the 1932 Wichita Veterans Administration Hospital.
from data_b import N
from data_ma import W

BATCH={'key':'leads_wrya','label':'Leads: Austin Dam, Lewis Mill, Dallas Power and Light, Salt Sulphur Springs, Mackay gate lodge, Wichita VA','added':'2026-12-10 20:53'}

ASDSO_AD=['Association of State Dam Safety Officials: Austin (Bayless) Dam case study','http://damfailures.org/case-study/austin-bayless-dam-pennsylvania-1911/']
PAW_AD=['Pennsylvania Wilds: Austin Dam','https://pawilds.com/asset/austin-dam']
VPT_AD=['Visit Potter-Tioga: Austin Dam Memorial Park','https://www.visitpottertioga.com/member/austin-dam-memorial-park']
MHT_LM=['Maryland Historical Trust: Lewis Mill Complex','https://apps.mht.maryland.gov/nr/NRDetail.aspx?NRID=681']
DAL_DPL=['City of Dallas Historic Preservation: Dallas Power and Light Building','https://dallas.gov/departments/sustainabledevelopment/historicpreservation/Pages/Dallas-Power-and-Light-Building.aspx']
NR_DAL=['National Register form: Dallas Downtown Historic District','https://npgallery.nps.gov/GetAsset/1d96136c-3f14-4ea3-984e-3cf240f0fe58']
WVE_SS=['e-WV, the West Virginia Encyclopedia: Salt Sulphur Springs','https://www.wvencyclopedia.org/entries/151']
WVL_SS=['WV Living: Old Salt','https://wvliving.com/old-salt/']
HMDB_SS=['HMdb: Salt Sulphur Springs marker','https://www.hmdb.org/m.asp?m=59259']
RLS_GL=['Roslyn Landmark Society: Mackay Estate Gate Lodge','https://www.roslynlandmarks.org/profiles/harbor-hill-gate-house']
NR_VA=['National Register nomination: Wichita Veterans Administration Hospital (Kansas Historical Society)','https://www.kansashistory.gov/resource/national_register/nominationsNRDB/sedgwick_wichitaveteransadministrationhospitalNR.pdf']
NPS_VA=['National Register record: Wichita Veterans Administration Hospital','https://npgallery.nps.gov/AssetDetail/NRIS/12000303']

PLACES=[
N('austin-dam-ruins-pa','Austin Dam ruins (Bayless Dam)','Austin','paw','water','ruins',41.65306,-78.08556,'site','public','walk','','1909–1911',
  'A concrete gravity dam about 50 feet high and 540 feet long, built across the Freeman Run valley in 1909 to hold water for the Bayless Pulp and Paper Mill. The dam safety officials\' case study says it went up between May and November 1909, partly in freezing weather, and that the owner pressed for savings: it was built 20 feet thick where 30 had been planned, and a cut-off wall under it was left out. On September 30, 1911 it broke and the flood wrecked the town of Austin below, claiming more than 78 lives (Pennsylvania Wilds). A later dam on the site failed in 1942 and was not replaced. The ruins were listed on the National Register in 1987.',
  look='Broken sections of the concrete dam across the valley: Wikipedia, from the Register form, counts five upright sections and two large and several smaller toppled ones. The park round them has memorials to the flood\'s victims. Not checked on the ground.',
  hook='The dam the town called the one that could not break, still lying in pieces across the valley.',
  accn='Austin Dam Memorial Park, 5384 State Route 872 North, Austin, PA 16720, about 1.5 miles north of town. The park of 76 acres round the ruins is kept by the Austin Dam Memorial Association, a nonprofit formed in 1994, and is open to the public year-round (Visit Potter-Tioga). The association holds events there, among them a show in August with lights projected on the ruins. The association\'s own page with its rules was not read; parking was not checked.',
  links=[W('Austin Dam failure (Pennsylvania)'),ASDSO_AD,PAW_AD,VPT_AD],conf='',brick='no',bcol='none',hours='',
  arch='T. Chalkley Hatton',archw='Association of State Dam Safety Officials case study: the design engineer of the dam was T. Chalkley Hatton'),

N('lewis-mill-jefferson-md','Lewis Mill','Jefferson','md','industry','standing',39.37279,-77.55920,'site','view','drive','','early 19th century',
  'A three-storey brick grist mill of the early 1800s, built into a bank beside the creek, that served the German farmers of the Middletown Valley from about 1810 into the 1920s. The Maryland Historical Trust describes a complex of seven buildings round it, among them a stuccoed log house and log springhouse, a wagon shed and corn crib, a barn, a cattle shelter and a garage, with a house foundation and the remains of an earlier mill race. The mill was rehabilitated in 1979 and 1980 as a pottery shop, and the complex was listed on the National Register in 1982.',
  look='The mill\'s walls are common-bond brick with flat arches over the openings; some of the mill machinery is still inside (Maryland Historical Trust). Wikipedia notes a solar wall put on the south side in 1980 and solar panels on the outbuildings in 2011. Interior not checked.',
  hook='An 1810s brick grist mill that has been a potter\'s shop since 1980.',
  accn='A private property at 3205 Poffenberger Road, Jefferson. Whether the pottery shop still trades and takes visitors was not confirmed, so look from Poffenberger Road and do not go onto the property uninvited. How much of the mill shows from the road was not checked.',
  links=[W('Lewis Mill Complex'),MHT_LM],conf='',brick='?',hours=''),

N('dallas-power-and-light-building','Dallas Power and Light Building','Dallas, Texas','tx','civic','standing',32.77969,-96.79809,'exact','view','walk','','1930–1931',
  'The headquarters the Dallas Power and Light Company built for itself at 1506 Commerce Street, in the zigzag moderne style its architects, Lang and Witchell, called the most modern and distinctly American skyscraper style. The Register form says work began in 1930, the contractors were Gardner and Howe, engineers, and the C. L. Shaw Company, and the company moved in in November 1931. It is a tower of about twenty storeys on Jackson Street with a three-storey wing to Commerce Street that held the public lobby and showrooms for electric appliances. It is a Dallas Landmark (2003) and part of the Dallas Downtown Historic District on the National Register.',
  look='Over the Commerce Street doors, a stained glass panel known as the God of Electricity, a figure in clouds sending beams of energy over the Dallas skyline, by Georgia Jenson and Roger McIntosh of the Pittsburgh Plate Glass Company. Polished black granite runs round the base; the Jackson Street and Browder Street doors have etched granite friezes of men and machines making power; busts of Edison and another inventor sit high on the corner. The tower is faced in buff brick with terra cotta trim and steps back as it rises. Interior not checked.',
  hook='A 1931 power company tower with a stained glass God of Electricity over the door.',
  accn='Downtown Dallas, at 1506 Commerce Street, with doors also on Jackson and Browder streets: look from the public sidewalks. What the building is used for now, and whether the lobby may be entered, was not checked.',
  links=[DAL_DPL,NR_DAL],conf='',brick='no',bcol='buff',hours='',
  arch='Lang and Witchell',builder='Gardner and Howe; C. L. Shaw Company',archw='National Register form, Dallas Downtown Historic District: the company hired Lang and Witchell Architects to design the building, and Gardner and Howe Engineers and the C. L. Shaw Company were the contractors'),

N('salt-sulphur-springs-union-wv','Salt Sulphur Springs (the old resort, "Old Salt")','Union','wv','hotel','standing',37.571,-80.571,'area','view','drive','','c. 1820–1913',
  'A mineral springs resort two miles south of Union that opened about 1820, with a stone hotel built for $30,000, a stone bathhouse, a spring house and a store. In the late 1830s its proprietors, Erskine and Caruthers, added a three-storey building of 72 rooms and a chapel. The resort closed after the Civil War, when both armies used it, reopened under J. W. M. Appleton and closed for good at his death in 1913. The hotel has been a private house for half a century; the Erskine and Caruthers buildings have been pulled down and only two brick cottages are left. The district was listed on the National Register in 1985 as one of the largest groups of pre-Civil War native stone buildings in West Virginia.',
  look='The old stone hotel stands at a curve of U.S. 219; nearby are the stone store of 1820, the stone chapel, and the 1820s spring house and bathhouse at the foot of the drive near the road. The chapel now belongs to a local group and sometimes holds weddings. Interiors not checked.',
  hook='A spa of 1820 in native limestone, closed since 1913, its hotel now a family home.',
  accn='The hotel and most of the grounds are a private home (WV Living); the store and chapel were sold separately. Look from U.S. 219 (Koontz Road) near its junction with County Route 10/5, where the Salt Sulphur Springs marker stands. Do not go up the drive. The pin marks the district as a whole.',
  links=[W('Salt Sulphur Springs Historic District'),WVE_SS,WVL_SS,HMDB_SS],conf='',brick='?',hours=''),

N('mackay-estate-gate-lodge-east-hills','Mackay Estate Gate Lodge (Harbor Hill)','East Hills','nyc','landmark','standing',40.79328,-73.64225,'site','view','walk','','1900–1902',
  'The gatehouse of Clarence Mackay\'s Harbor Hill estate, designed by Stanford White of McKim, Mead and White in 1899 and built from 1900 to 1902 as a small copy of the French Baroque main house, so that the estate\'s grandeur showed from the public road. It is a stone building with a central carriage entrance closed by a wrought iron gate between two small square lodges, under a steep slate mansard and pyramid roof. The great house is long gone; the lodge, the dairyman\'s cottage and the water tower were listed on the National Register in 1991. The Town of North Hempstead gave the lodge to the Village of East Hills in 2017, and the village and the Roslyn Landmark Society began restoring it in January 2022.',
  look='The stone gate lodge, the wrought iron carriage gate and the steep slate roofs. Whether the 2022 restoration is finished was not checked. Interior not checked.',
  hook='Stanford White\'s gatehouse, a miniature of a mansion that no longer exists.',
  accn='Owned by the Village of East Hills, on Harbor Hill Road. Look from the road; no visiting hours were found. The estate\'s dairyman\'s cottage (by Warren and Wetmore, about 1902) is a private house and is not included here.',
  links=[W('Mackay Estate Gate Lodge'),RLS_GL],conf='',brick='no',bcol='none',hours='',
  arch='McKim, Mead and White',archw='Wikipedia and the Roslyn Landmark Society: designed by Stanford White of McKim, Mead and White'),

N('wichita-va-hospital-1932','Wichita Veterans Administration Hospital (Robert J. Dole VA Medical Center)','Wichita, Kansas','ks','inst','standing',37.6812,-97.2740,'area','view','drive','','1932–',
  'One of the Veterans Administration\'s second-generation veterans hospitals, on what was first about 48 acres on the east side of Wichita. Its first buildings, the main hospital, the dining hall, the administration building and the recreation building, date from 1932, and it began taking patients in 1933. It is still a working VA medical center, now named for Robert J. Dole. The campus was listed on the National Register in 2012 with seventeen contributing buildings and structures from 1932 to 1950.',
  look='The main building faces a broad lawn toward Kellogg: brick, with a four-storey central pavilion, four fluted engaged columns with Tuscan capitals, a terra cotta pediment with a wreath and swags, terra cotta quoins and cornice, and an octagonal lantern on the roof. The recreation building to the east has porticos too. A modern emergency entrance has been added to the front. Interior not checked.',
  hook='A 1932 Colonial and Classical Revival veterans hospital still in use.',
  accn='An active federal medical center at 5500 East Kellogg Drive. It is open to patients and their visitors, not for sightseeing: look from the public streets and the front lawn side. The pin marks the campus as a whole.',
  links=[NPS_VA,NR_VA],conf='',brick='yes',bcol='red',hours='',
  arch='Veterans Administration Construction Service',archw='National Register record 12000303: architect, Construction Service-VA'),
]

PIN_NOTES={
 'austin-dam-ruins-pa':'Wikipedia\'s coordinate for the dam. The leaf-off aerial shows the broken concrete sections lying across the valley right at the pin; OpenStreetMap maps an Austin Dam Overlook about 90 m east.',
 'lewis-mill-jefferson-md':'Address lookup of 3205 Poffenberger Road, about 60 m from Wikipedia\'s coordinate; the aerial shows the group of buildings by the creek at the pin.',
 'dallas-power-and-light-building':'Address lookup of 1506 Commerce Street.',
 'salt-sulphur-springs-union-wv':'The position HMdb gives for the Salt Sulphur Springs marker, beside a group of buildings on a curve of U.S. 219 seen on the aerial. Wikipedia\'s coordinate for the district, about 200 m east, fell in woods. Which building is the hotel was not settled from the aerial, so the pin marks the area.',
 'mackay-estate-gate-lodge-east-hills':'Wikipedia\'s coordinate for the gate lodge; the aerial shows a building at a road junction at the pin.',
 'wichita-va-hospital-1932':'The coordinate given with the lead, on the campus; the pin marks the campus as a whole.',
}
