# December 12, 2026: places taken from the leads queue, each checked in sources opened for this batch: the Frank Phillips
# Home's own pages and Wikipedia (the Phillips house), Monmouth Historic Inn's own pages and Wikipedia (Monmouth), the
# Oil & Gas Museum's own page and the W. H. Smith Hardware Company Building's Register form (Parkersburg), and the Point
# of Rocks Historic District's Register form with two Santa Fe Trail Scenic Byway markers read on HMdb (Point of Rocks).
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_nbrp','label':'Leads: the Frank Phillips house in Bartlesville, Monmouth at Natchez, a Parkersburg hardware house that holds the Oil & Gas Museum, and the Santa Fe Trail ruts and graves at Point of Rocks','added':'2026-12-12 05:52'}

PLACES=[
N('frank-phillips-house-bartlesville','Frank and Jane Phillips House','Bartlesville','ok','landmark','standing',36.74212,-95.97553,'site','open','drive','','1908–1909',
  'The town house of the oil man Frank Phillips, founder of Phillips Petroleum, and his wife Jane: a three-storey house of 26 rooms with brick walls and a tile roof, designed by Walter Everman and finished in 1909. It was enlarged in 1917 and again in a $500,000 remodelling begun in 1930 under the architect Edward Buehler Delk. The family lived here until Jane died in 1948 and Frank in 1950; their granddaughter Elizabeth Irwin gave it to the Oklahoma Historical Society in 1973, and the Frank Phillips Foundation took it over in December 2017.',
  look='A Neo-Classical (Greek Revival, as the Register has it) house at 1107 South Cherokee Avenue, behind a low cast stone wall of 1908, with a metal water tower of 1926, a garage of 1930 that now holds the interpretive centre and gift shop, a gardener\'s cottage and a potting shed. Inside, the museum says, the furniture, decoration and many personal belongings are original: a panelled library, dining room and kitchen on the ground floor, the bedrooms of Frank and Jane on the second, and on the third the son\'s rooms and the butler\'s room. Guided tours go through all three floors.',
  hook='An oil baron\'s house left almost as the family lived in it.',
  accn='Owned and run by the Frank Phillips Foundation, which also runs Woolaroc. Guided tours of about an hour start at the interpretive centre behind the house: adults $10, seniors and veterans $8, children 4 to 12 $5 (as read December 2026). A longer Director\'s Tour, which takes in the basement, is by reservation on Wednesday to Friday mornings at 9 a.m. (telephone 918-336-2491). Parking lot on the west side, at 11th and Osage.',
  hours='March to December: Wednesday to Saturday 9:30 a.m. to 4:30 p.m.; tours Wed to Fri at 10, 11, 2, 3, 4, Sat at 10, 11, 1, 2, 3, 4. January and February by appointment only',
  links=[L('Frank Phillips Home: tour the home','https://www.frankphillipshome.org/tour-the-home'),L('Frank Phillips Home: architecture of the home','https://www.frankphillipshome.org/architecture-of-the-home'),W('Frank and Jane Phillips House')],
  brick='yes',bcol='red',arch='Walter Everman; Edward Buehler Delk',archw='Frank Phillips Home, architecture page: Walter Everman was the original architect in 1909; the 1930 renovation was overseen by Edward Beuhler Delk. Wikipedia also names Everman.',
  conf=None,th=[36.74197,-95.97615],thn='Museum parking lot, west side (11th and Osage)'),

N('monmouth-natchez','Monmouth','Natchez','ms','landmark','standing',31.55284,-91.38629,'exact','open','drive','','1818',
  'A two-storey brick house in the Federal style, built in 1818 by John Hankinson, a postmaster, lawyer and steamboat man, who named it after Monmouth County, New Jersey. John A. Quitman, later governor of Mississippi, bought it in 1826, and in the 1850s covered the brick with stucco scored to look like stone, added the front portico on four square columns, the rear gallery and a wing, and raised the detached brick kitchen a storey. It became a Mississippi Landmark in 1986 and a National Historic Landmark in 1988, and is now an inn and restaurant on 26 acres of gardens.',
  look='The stuccoed house with its square-columned portico on a hilltop five minutes east of downtown, with the restored brick kitchen and other outbuildings behind it and gardens round about. The house is shown on guided tours; the inn has 30 rooms and suites in the house and outbuildings.',
  hook='A governor\'s house of 1818 that now takes guests.',
  accn='Monmouth Historic Inn and Gardens, a private inn, at 1358 John A. Quitman Boulevard, Natchez (reservations 601-442-5852). The inn\'s page gives daily house tours beginning in the courtyard; tour price not checked. Parking on the grounds; rules not checked.',
  hours='House tours daily at 10 a.m. and 2 p.m., starting in the courtyard',
  links=[L('Monmouth Historic Inn: amenities (tours)','https://www.monmouthhistoricinn.com/amenities'),L('Monmouth Historic Inn: history','https://www.monmouthhistoricinn.com/history/'),W('Monmouth (Natchez, Mississippi)')],
  brick='?',
  conf=None,th=None,thn=None),

N('smith-hardware-oil-gas-museum-parkersburg','W. H. Smith Hardware Company Building (Oil & Gas Museum)','Parkersburg','wv','civic','standing',39.26598,-81.56366,'exact','open','walk','','1899',
  'A four-storey hardware warehouse and store on Third Street with Romanesque Revival touches. The Register form says the W. H. Smith Hardware Company\'s first building here burned in 1899 and the present one was rebuilt that year on the old stone foundation. It now holds the museum of the Oil, Gas and Industrial Historical Association, with three floors of oil and gas machinery and other industrial history of the Mid-Ohio Valley.',
  look='A front of wood, cast iron and brick: cast-iron columns with grooves and capitals on the ground floor, and brick above with vertical bands of lighter brick and a corbelled brick cornice along the top. The form records a hand-painted sign on the front between the second and third floors, "WHOLESALE SINCE 1874". In the basement, the form says, stone bearing walls and brick and stone piers with iron columns carry the floors. The museum is open to visitors.',
  hook='Three floors of oil-field history in a hardware house rebuilt after the fire of 1899.',
  accn='Run by the Oil, Gas and Industrial Historical Association, 119 Third Street, Parkersburg. Admission (as read December 2026): adults $10, children 7 to 16 $5, under 7 free, veterans $5. The museum says there is free parking on the street in front and in a lot behind.',
  hours='Wednesday to Friday 11 a.m. to 4 p.m.; Saturday and Sunday noon to 5 p.m.',
  links=[L('Oil & Gas Museum','https://www.oilandgasmuseum.org/'),L('National Register form: W. H. Smith Hardware Company Building','https://npgallery.nps.gov/GetAsset/f2490f25-c577-4d5a-b8c7-c1b9d566577d'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/03000349')],
  brick='yes',bcol='red',
  conf=None,th=None,thn=None),

N('point-of-rocks-santa-fe-trail-nm','Point of Rocks: Santa Fe Trail ruts, spring and graves','Springer','nm','landmark','traces',36.42650,-104.14900,'area','ask','drive','','1821–1880',
  'A camping place on the Cimarron Route of the Santa Fe Trail, where a spring flowed at the foot of Point of Rocks Mesa, an old volcanic plug. The trail kept south of the mesa\'s steep walls, which also gave cover for ambushes. The National Register district of 215 acres, listed in 1994, holds three trail segments, a spring site, the landmark itself and eleven graves marked with slabs of uncut sandstone; only one, believed to be Isaac Allen\'s, is named. The form says the graves were robbed before 1900.',
  look='Trail ruts that the Register form calls clearly visible, with low earth dams built across the swales against erosion, the spring site, and the graves with their rough sandstone slabs. A ring of stones nearby may be a tepee ring. There are no buildings of the trail years.',
  hook='Wagon ruts and rough-slab graves at a Santa Fe Trail spring.',
  accn='On private ranch land, with a modern ranch house beside one trail segment. Two Santa Fe Trail Scenic Byway markers say it can be visited: one, at U.S. 412 milepost 23.6, says to drive north on County Road 52 and to be courteous because it is private land; the other says it is reached by a private road off U.S. 56. Who owns the ranch now and whether visitors are still welcome was not confirmed: ask before going in, and keep to the road.',
  links=[L('National Register form: Point of Rocks Historic District','https://npgallery.nps.gov/GetAsset/bcc25847-ffec-42ef-aee8-b44ee505d41f'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/94000328'),L('HMdb: Point of Rocks marker (U.S. 412)','https://www.hmdb.org/m.asp?m=156696'),L('HMdb: Santa Fe Trail marker, Springer','https://www.hmdb.org/m.asp?m=156697')],
  brick='no',bcol='none',
  conf='mixed',th=None,thn=None),
]

PIN_NOTES={
'frank-phillips-house-bartlesville':'Address match for 1107 South Cherokee Avenue, on a large tile-roofed house facing Cherokee Avenue on the aerial; the parking point is the lot to its west that the museum names.',
'monmouth-natchez':'On the main house: the address match for 1358 John A. Quitman Boulevard fell in woods about 150 m to the west, so the pin was moved to the large house with its garden and outbuildings at the inn\'s mapped point in OpenStreetMap, seen on the aerial.',
'smith-hardware-oil-gas-museum-parkersburg':'Address match for 119 Third Street, the museum\'s address; checked on the aerial.',
'point-of-rocks-santa-fe-trail-nm':'The middle of the district, from the four UTM corner points on the Register form (NAD 27, zone 13); the ruts, spring and graves lie within about a kilometre of it.',
}
