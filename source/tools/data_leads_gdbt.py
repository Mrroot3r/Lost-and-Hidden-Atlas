# December 23, 2026: leads from the queue (tools/leadq.py), settled by a scheduled leads session.
# Sources opened: the National Register record and form for the East Navidad River Bridge (14000497, the Park Service's copy);
# Wikipedia's article on Powell Library and UCLA Library's own page for the building.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_gdbt','label':'Leads settled: East Navidad River Bridge (Schulenburg), Powell Library (UCLA)','added':'2026-12-23 03:54'}

PLACES=[
N('east-navidad-river-bridge-schulenburg','East Navidad River Bridge','Schulenburg','tx','bridge','standing',29.68295,-96.84625,'exact','view','drive','','1922',
  "A concrete cantilever road bridge over the East Navidad River, about 3.4 miles east of Schulenburg, finished in late November 1922 for what was then the Old Spanish Trail, State Highway 3 and later U.S. 90. Texas Highway Department engineer A. T. Granger designed it: two curved cantilever arms on skewed piers hold a 70-foot centre span, so the girders read as an arch, and the whole bridge is 199 feet long. Lake Robertson of La Grange built it under a contract let on January 31, 1922. It was the first of a small number of concrete cantilever bridges the department built between 1922 and 1932, and when U.S. 90 was moved in the mid-1930s it was left on a quiet road, which is why it survives.",
  look="Open concrete railings of posts and two beams, broken by sloping pedestals, with incised panels and chamfered edges; bronze nameplates on the inside of the end posts. The Register form (2014) notes spalling concrete and the cantilever ends sagging an inch or so onto the approach spans.",
  hook="A 1922 highway bridge built to look like an arch, left behind when the highway moved.",
  accn="A state road bridge still in use: it carries FM 1579, a narrow rural road with no shoulders, so there is nowhere marked to stop on or beside it. Look from the road and do not stop on the bridge; no public parking or river access was found in the sources.",
  links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/14000497'),L('National Register nomination form','https://npgallery.nps.gov/GetAsset/97be14c5-15dc-4435-80dd-947fa69eadc4')],
  brick='no', bcol='none', arch='A. T. Granger', builder='Lake Robertson', archw="National Register form (14000497): designed by Texas Highway Department engineer A. T. Granger; contractor Lake Robertson of La Grange"),
N('powell-library-ucla','Powell Library, UCLA','Los Angeles','ca','library','standing',34.0717,-118.44218,'exact','view','walk','','1926–1929',
  "Built from 1926 to 1929 as the College Library, one of the first four buildings of the UCLA campus in Westwood, and now named for Lawrence Clark Powell, the university's librarian from 1944 to 1961. George W. Kelham designed it in the Romanesque Revival manner: like Royce Hall facing it across the quad, its front is modelled on the basilica of Sant'Ambrogio in Milan, with two wings either side of a taller central tower topped by an octagonal dome and a copper cupola. It is still the main undergraduate library.",
  look="Mosaics at the entrance, one of two men holding a book with a line from Cicero; the octagonal dome with its arched balconies and copper cupola. Inside, the Main Reading Room on the second floor has Renaissance printers' marks painted on its ceiling. The building stands on the southwest side of Dickson Plaza; whether visitors who are not students may go in, and when, was not checked.",
  hook="UCLA's 1929 library, copied from a basilica in Milan.",
  accn="Owned by the University of California, on the UCLA campus. The plaza in front is campus ground; the library is run for the university, and visitor access and hours were not checked. Mapped campus parking lots lie off Charles E. Young Drive; fees not checked.",
  links=[W('Powell Library'),L('UCLA Library: Powell Library','https://www.library.ucla.edu/visit/locations/powell-library/')],
  th=[34.06859,-118.43981], thn='Parking 2, Charles E. Young Drive East',
  brick='yes', bcol='red', arch='George W. Kelham', archw="Wikipedia, Powell Library (infobox): architect George W. Kelham"),
]

PIN_NOTES={
  'east-navidad-river-bridge-schulenburg':'On the bridge where OpenStreetMap maps FM 1579 crossing the river, about 3.4 miles east of Schulenburg as the Register form says. The form itself gives a point 1.6 km further west on the same road, where no bridge is mapped.',
  'powell-library-ucla':'The coordinates in the Wikipedia article, checked on the aerial picture.',
}
