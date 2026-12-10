# December 10, 2026: places taken from the leads queue, each checked in sources opened for this batch: the Forest
# Service's page (Weed Lookout), Wikipedia (Weed Lookout, the Standard House, Yale's Old Campus), Lost New England and
# Buildings of New England (Farnam Hall, the Hildreth Building), the C&O Canal Trust, the Park Service and HMdb
# (Lock 28 and Lockhouse 28), the Downtown Chattanooga Historic District form of 2020 and Chattanoogan.com (the Elks
# Lodge), the City of Lowell and the Merrimack-Middle Streets district form (the Hildreth Building). Names heard in
# videos were only tips: nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_cvaa','label':'Leads: a 1926 fire lookout, a Peekskill hotel, Yale\'s oldest dormitory, a canal lockhouse at Point of Rocks, a Chattanooga Elks lodge and Lowell\'s Hildreth Building','added':'2026-12-10 11:51'}

PLACES=[
N('weed-lookout-tower','Weed Lookout Tower','Weed','nm','landmark','standing',32.80639,-105.55917,'area','public','drive','','1926',
  'The oldest fire lookout still standing in the Lincoln National Forest: an early Aermotor LX-24, put up in 1926, with a cab seven feet square on a steel tower 48 feet high. Its wooden steps were replaced with metal ones in 1966, and the wood-framed cabin that stood beside it was taken away in 1978. It was listed on the National Register in 1988.',
  look='A small steel lookout tower with its cab on top, on the Sacramento Ranger District. The tower itself is not open to the public: look from its foot.',
  hook='The Lincoln National Forest\'s oldest lookout, a 1926 steel tower.',
  accn='Lincoln National Forest (Forest Service), Sacramento Ranger District. The Forest Service says the site can be reached by vehicle when the gate is unlocked, and that the tower itself is not open to the public. No water; restrooms not stated. Check the forest\'s alerts and closure orders before going.',
  links=[L('Lincoln National Forest: Weed Lookout','https://www.fs.usda.gov/r03/lincoln/recreation/weed-lookout'),W('Weed Lookout Tower')],
  brick='no',bcol='none',hours='',
  conf=None,th=None,thn=None),

N('standard-house-peekskill','Standard House','Peekskill','midh','hotel','standing',41.28606,-73.93002,'exact','view','walk','','c. 1855',
  'A three-storey Italianate brick boarding house and tavern of about 1855 by the railroad and the Hudson River, one of the two hotel buildings left from the years when Peekskill was a stove-making town. The name "Standard House" first shows in a photograph taken in the Blizzard of 1888. It was a hotel and cafe, then Carbone\'s restaurant from Prohibition, later the Central Grill; after a bad fire it stood boarded up until Kathy and Rick Cerreta bought it in 1998 and restored it. It was listed on the National Register in 2000 and reopened in 2001.',
  look='A painted brick block four bays by three at 50 Hudson Avenue, with a low pyramid roof, a central cupola, a bracketed cornice and the name painted between the second and third storeys. Old fire damage still shows at the southwest corner. A shop is on the ground floor and offices are above; interior not checked. North of it lies a short closed-off piece of West Street, said to be the last of Peekskill\'s yellow-brick paving.',
  hook='A stove-town hotel saved from ruin, its name painted on since 1888.',
  accn='A working building, privately owned and leased to businesses: look from Hudson Avenue and South Water Street. The fenced railroad tracks behind it are an active line. Street parking nearby, rules not checked.',
  links=[W('Standard House'),['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/00001158']],
  brick='no',bcol='painted',hours='',
  conf=None,th=None,thn=None),

N('farnam-hall-yale','Farnam Hall, Yale','New Haven','ctsw','inst','standing',41.30908,-72.92767,'exact','view','walk','','1870–1871',
  'The first of the buildings that turned Yale\'s Old Brick Row into the closed quadrangle now called the Old Campus: a Ruskinian High Victorian Gothic dormitory by the New York architect Russell Sturgis, named for the railroad man Henry Farnam. Building it meant taking down the Second President\'s House and part of the Yale Fence. Lost New England gives it as finished in 1870, Buildings of New England as completed in 1871. Renovated in 1977, it is the oldest Yale dormitory still in use and houses first-year students of Jonathan Edwards College.',
  look='A four-storey red-brick Gothic block at the northeast corner of the Old Campus on College Street, between Battell Chapel and Lawrance Hall, with stone worked into its window arches and hand-carved detail. A student residence; interior not checked.',
  hook='Yale\'s oldest working dormitory, the building that began the quad.',
  accn='Owned by Yale University and lived in by students. Seen from College Street and the New Haven Green; whether and when the public may walk into the Old Campus was not checked. Street parking and city garages nearby, rules not checked.',
  links=[L('Lost New England: Farnam Hall','https://lostnewengland.com/2019/09/farnam-hall-new-haven-connecticut/'),
         L('Buildings of New England: Farnam Hall','https://buildingsofnewengland.com/2024/01/04/farnam-hall-1870/'),W('Old Campus')],
  brick='yes',bcol='red',hours='',arch='Russell Sturgis',archw='Lost New England and Buildings of New England: designed by Russell Sturgis',
  conf='mixed',th=None,thn=None),

N('lockhouse-28-point-of-rocks','Lock 28 and Lockhouse 28','Point of Rocks','md','canal','standing',39.2817,-77.5479,'exact','public','walk','canal','1837',
  'A lock of the Chesapeake and Ohio Canal and its lock keeper\'s house, finished in 1837, west of Point of Rocks. Here the canal and the Baltimore and Ohio Railroad fought in court over the narrow strip of land between the mountain and the Potomac; the canal company won, and the two agreed to share it, the canal along the river and the railroad cut into the hill above. Seventy-four lift locks like this one carried boats up and down the 605 feet between Georgetown and Cumberland.',
  look='The lock and the restored lockhouse beside the towpath, with a Park Service marker and a picnic table; the active railroad runs just above. The house is let for overnight stays through the C&O Canal Trust\'s Canal Quarters, furnished as in the 1830s, so it is not open to walk into.',
  hook='Where the canal and the B&O fought for one strip of land.',
  accn='Chesapeake and Ohio Canal National Historical Park (National Park Service), reached on foot along the towpath. The C&O Canal Trust says the lockhouse is about half a mile from the nearest parking; the parking point given here is the Park Service lot at Point of Rocks, about a kilometre down the towpath to the east. Overnight stays are booked through the Trust. Park hours not checked. Keep off the railroad tracks above the canal: they are an active line.',
  links=[L('C&O Canal Trust: Lockhouse 28','https://canaltrust.org/lockhouse-28'),
         L('National Park Service: C&O Canal Lock 28','https://www.nps.gov/places/000/c-o-canal-lock-28.htm'),
         L('HMdb: Lockhouse 28','https://www.hmdb.org/m.asp?m=100779')],
  brick='?',hours='',
  conf=None,th=[39.27328,-77.54073],thn='Point of Rocks canal parking'),

N('elks-lodge-chattanooga','Elks Lodge (1907), Chattanooga','Chattanooga','tn','civic','standing',35.0486,-85.30761,'exact','view','walk','','1906–1907',
  'The home of Chattanooga\'s Elks, Lodge No. 91, at Seventh and Walnut Streets. The lodge bought the land in 1905 and broke ground in 1906, and the Chattanooga Star described the new building in May 1907: a lobby of oak and leaded glass, a pool, billiards and bowling on the ground floor, meeting rooms, apartments and a lodge room on the fourth floor, about $60,000 with its furnishings. The Elks moved out in 1973 and it then held county government offices; in 2015 Lamp Post Properties announced it would make it into shops and offices.',
  look='A four-storey Neoclassical Revival building by Charles Bearden: a rusticated stone ground floor with squat stone columns at the entry, three brick storeys above with bay windows and pilasters, a frieze inscribed "BPOE 91" and a pressed-metal cornice. A two-storey Romanesque Revival brick annex of about 1886 joins it at the back. Present use and interior not checked.',
  hook='An Elks palace of 1907 with a pool and bowling alley.',
  accn='Privately owned; look from East 7th and Walnut Streets. A contributing building in the Downtown Chattanooga Historic District. Street parking and city garages nearby, rules not checked.',
  links=[L('Downtown Chattanooga Historic District, National Register form (2020)','https://www.tn.gov/content/dam/tn/historicalcommission/archive/national-register/2020-nr-listings/thc_nr_downtown-chattanooga-district_nomination.pdf'),
         L('Chattanoogan.com: Lamp Post Properties to redevelop old Elks building','https://www.chattanoogan.com/2015/12/9/314058/Lamp-Post-Properties-To-Redevelop-Old.aspx')],
  brick='?',hours='',arch='Charles Bearden',archw='Downtown Chattanooga Historic District form (2020): designed by architect Charles Bearden',
  stone='BPOE 91',stonew='Downtown Chattanooga Historic District form (2020): a frieze with the inscription "BPOE 91"',
  conf=None,th=None,thn=None),

N('hildreth-building-lowell','Hildreth Building','Lowell','nshore','civic','standing',42.64587,-71.30825,'exact','view','walk','','1882–1884',
  'A five-storey business block on Merrimack Street, built in stages from 1882 and completed in 1884 to designs by the Boston firm Van Brunt and Howe, who published it in the American Architect and Building News in 1883. The City of Lowell calls it the city\'s most outstanding Queen Anne commercial building; the Register form for the Merrimack-Middle Streets district calls it the anchor of its row, mixing Queen Anne, Romanesque Revival and Colonial Revival details. The city gives its address as 45 Merrimack Street, the form as 35.',
  look='A big double block with a pair of two-storey oriel windows over its entrances and a triple metal-framed window at the second storey at its east end; its west end closes the view up Central Street. Shops below; interior not checked.',
  hook='Lowell\'s showpiece Queen Anne block of 1884.',
  accn='Privately owned; look from Merrimack and Central Streets in downtown Lowell, in the Merrimack-Middle Streets Historic District. Street parking and city garages nearby, rules not checked.',
  links=[L('City of Lowell: Henry Van Brunt','https://lowellma.gov/1535/Henry-Van-Brunt'),
         L('Merrimack-Middle Streets Historic District, National Register form','https://npgallery.nps.gov/GetAsset/72af68ad-ffa5-4a36-a953-dbd305738f34/'),
         L('Lost New England: Merrimack Street, Lowell','https://lostnewengland.com/?p=2952')],
  brick='?',hours='',arch='Van Brunt and Howe',archw='City of Lowell and the Merrimack-Middle Streets district form: designed by the Boston firm Van Brunt and Howe',
  conf=None,th=None,thn=None),
]

PIN_NOTES={
 'weed-lookout-tower':'Wikipedia\'s coordinate for the tower. On the aerial it falls among trees beside a spiral road; the tower itself could not be picked out, and the road\'s end about 130 m west may be the summit, so the pin marks the area only.',
 'standard-house-peekskill':'Address lookup for 50 Hudson Avenue, Peekskill.',
 'farnam-hall-yale':'OpenStreetMap building "Farnam Hall", 380 College Street.',
 'lockhouse-28-point-of-rocks':'Started from the position HMdb gives for the Park Service\'s Lockhouse 28 marker (39 16.901 N, 77 32.861 W) and moved 19 m west onto the house, which shows on the aerial between the river and the railroad. Parking is the canal lot at Point of Rocks mapped by OpenStreetMap, on Park Service land.',
 'elks-lodge-chattanooga':'Address lookup for 123 East 7th Street, at the northwest corner of 7th and Walnut.',
 'hildreth-building-lowell':'Address lookup for 45 Merrimack Street, the city\'s address for the building.',
}
