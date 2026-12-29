# Three places from the leads queue, December 2026: an old school in Vaiden, Mississippi, a 1935 fire lookout now at
# Hemet, California, and a Register house in Texarkana, Arkansas. Facts come from the National Register nomination and
# record, a history blog, the National Historic Lookout Register, a historical marker page, a county page that copies the
# Register's data, and the Arkansas preservation program's survey points. Pins were looked at on dated aerial pictures.
# Not checked: anything on the ground, interiors, hours, present owners.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_ytge','label':'Three from the leads list: Vaiden, Hemet and Texarkana','added':'2026-12-29 02:00'}
PLACES=[
N('old-vaiden-school-vaiden',
  'Old Vaiden School','Vaiden','ms',
  'school','standing',
  33.33123,-89.74603,'site',
  'view','drive',
  '','1941–43',
  'Work began in 1941, after lightning damaged the old school for white children. The money ran short in the war and the Works Progress Administration finished the job in 1943, with concrete mixed on the spot and carried by wheelbarrow. E. L. Malvaney was the architect. It has not been a school since 1999, when the high school was merged away.',
  'A smooth poured-concrete school in the Art Moderne style: an auditorium with a deep porch on four square columns, round openings beside it, and a two-story classroom wing on each side. The nomination (2009) found the auditorium restored. Interior not checked.',
  'A wartime school poured in place, wheelbarrow by wheelbarrow.',
  'At 504 Mulberry Street. It was publicly owned and vacant when listed in 2009; the present owner was not checked. Look from the street.',
  [L('National Register nomination: Vaiden High School','https://npgallery.nps.gov/GetAsset/c9d97418-2e2f-4ff7-ac5d-02e17e3a3d9c'),
   L('Preservation in Mississippi: Vaiden High School','https://misspreservation.com/2015/10/13/new-deal-in-mississippi-edgar-lucian-malvaneys-vaiden-high-school/'),
   W('Vaiden High School')],
  stars=2,brick='no',
  arch='E. L. Malvaney',builder='Works Progress Administration',archw='the National Register nomination'),
N('estelle-mountain-lookout-hemet',
  'Estelle Mountain Lookout','Hemet','ca',
  'tower','standing',
  33.73030,-117.02193,'site',
  'view','drive',
  '','1935',
  'The state forestry division and the Civilian Conservation Corps put this lookout up on Estelle Mountain in 1935. About 1958 it was moved to the air tanker base at Hemet-Ryan Airport, where it stands now.',
  'A square cab 14 feet across, with a catwalk round it, on a 30-foot steel tower beside the airfield. Interior not checked.',
  'A mountain lookout that came down to the airfield.',
  'At the Ryan Air Attack Base, 4710 West Stetson Avenue, a working firefighting base. Look from the public side and stay off the flight line; ask at the base before going closer. Hours not checked.',
  [L('National Historic Lookout Register: Estelle Mountain Lookout','http://nhlr.org/lookouts/us/ca/estelle-mountain-lookout/'),
   L('Historical Marker Database: the air tanker memorial at the base','https://www.hmdb.org/m.asp?m=257953')],
  stars=2,brick='no',
  builder='California Division of Forestry; Civilian Conservation Corps',archw='the National Historic Lookout Register'),
N('dr-lightfoot-house-texarkana',
  'Dr. J. A. Lightfoot House','Texarkana','ar',
  'house','standing',
  33.42789,-94.03556,'site',
  'view','drive',
  '','',
  'A Queen Anne house on the National Register for its architecture. No source read gives the year it was built: the Register\'s data puts its important years between 1850 and 1899, and names no architect.',
  'A house with a many-gabled roof among big trees. Which house is number 422 was worked out from the neighbouring house numbers and has not been checked on the ground. Interior not checked.',
  '',
  'At 422 Pecan Street. A private home; view from the street.',
  [L('Miller County history pages: the Register\'s data on county listings','https://www.argenweb.net/miller/community/historic.htm'),
   W('National Register of Historic Places listings in Miller County, Arkansas')],
  stars=2,brick='?',
  conf='mixed'),
]
PIN_NOTES={
'old-vaiden-school-vaiden':'The state inventory point, which falls on the U-shaped school on the aerial picture of July 2025.',
'estelle-mountain-lookout-hemet':'The position given by the National Historic Lookout Register, beside the tower seen on the aerial picture.',
'dr-lightfoot-house-texarkana':'The mapped house at this end of Pecan Street, facing number 421; the state survey point falls about 30 m north, on an empty lot. The house number on the building was not checked.',
}
