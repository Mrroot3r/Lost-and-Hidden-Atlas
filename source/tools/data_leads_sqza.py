# Leads settled from the queue (tools/leadq.py), December 23, 2026: the places that stood up.
# Sources read: Wikipedia (wiki_raw.py), National Park Service pages, National Register records and forms (form.py),
# the North Carolina state copy of a Register form, Maryland's archaeological site summary, Baltimore Heritage,
# Great American Stations and the owners' own pages.
from data_b import N
from data_ma import W

BATCH={'key':'leads_sqza','label':'Leads: Fort Donelson\'s water batteries, Belton depot, Wabasha and a Fells Point coffee house','added':'2026-12-23 16:22'}

def NR(n,label):
    return ['National Register record: '+label,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]

PLACES=[
N('fort-donelson-water-batteries','Fort Donelson water batteries and earthen fort','Dover','tn','fort','traces',36.49481,-87.85625,'site','public','walk','forts','1861–1862',
  'In 1861 Confederate soldiers and enslaved labourers built Fort Donelson above the Cumberland River at Dover: a 15-acre earthen fort with walls of logs and earth ten feet high, raised over seven months with axes and shovels to guard the river batteries below it from a land attack. On February 14, 1862 the gunners in those batteries traded fire with the Union ironclad gunboats on the river and drove them off, but the army in the fort surrendered to Ulysses S. Grant two days later, the first major Union victory of the war. The War Department kept the ground as a national military park, and the National Park Service has had it since 1933.',
  'Tour stop 4 of the park road is the water batteries: an upper battery with two 32-pounder carronades and a rifled Columbiad, and a lower battery with several 32-pounders and a smoothbore Columbiad, set in their emplacements above the river. In front of the lower battery are signs about the ironclads and an old War Department plaque. Tour stop 2 is the entrance to the fort itself, whose eroded earthen walls are kept in the park. The park road of 11 stops and about six miles also passes the outer earthworks, the Dover Hotel where the surrender was signed, and the national cemetery.',
  'Where Confederate guns beat back Grant\'s ironclads two days before the surrender.',
  'Fort Donelson National Battlefield (National Park Service). The park lists car and bus parking and wheelchair-accessible paths at the water batteries; the tour road is open for walking, running and cycling from daylight until dusk. The temporary visitor centre is at 120 Fort Donelson Park Road, Dover. Hours from the park\'s hours page, read December 23, 2026.',
  [['NPS: Water Batteries','https://www.nps.gov/places/water-batteries.htm'],
   ['NPS: Tour stop 2, the fort','https://www.nps.gov/fodo/learn/photosmultimedia/tour-stop-2.htm'],
   ['NPS: Fort Donelson auto tour route','https://www.nps.gov/thingstodo/fort-donelson-nb-autotour-route.htm'],
   ['NPS: Fort Donelson hours','https://www.nps.gov/fodo/planyourvisit/hours.htm'],
   W('Fort Donelson National Battlefield'),W('Battle of Fort Donelson')],
  conf='', th=[36.49467,-87.85578], thn='Water batteries parking (tour stop 4)', brick='no', bcol='none',
  hours='Visitor centre daily 8:30 a.m. to 4 p.m.; tour road daylight to dusk; closed Thanksgiving, Dec 25 and Jan 1 (visitor centre)'),

N('old-mandan-high-school','Old Mandan High School','Mandan','nd','school','standing',46.83019,-100.89623,'site','view','drive','','1917–1924',
  'Mandan\'s high school was built in 1917 to designs by Gilbert R. Horton beside the town\'s Central School of 1900, and a second building, designed by Eugene H. McFarland, went up to the south in 1924; the 1917 building then became the junior high school. Both are Tudor and Collegiate Gothic. A wing of 1954 by Foss and Company joined them, and later additions followed in 1966 and 1977. The school moved to a new campus in 2009 and the building closed; it was listed on the National Register in 2017, when plans were to make it into 35 apartments. The Central School of 1900 was demolished in 1966.',
  'Red brick facades with Collegiate Gothic ornament on the 1917 and 1924 buildings at 406 4th Street, joined by the plainer brick wing of 1954. The gymnasium of the 1977 addition was taken down for the conversion to housing. Whether the apartments are finished and lived in was not checked. Interior not checked.',
  '',
  'Private property, now or soon apartments: look from 4th Street. Street parking.',
  [W('Old Mandan High School'),NR('100001364','Mandan High School')],
  conf='mixed', th=None, thn=None, brick='yes', bcol='red', hours='',
  arch='Gilbert R. Horton; Eugene H. McFarland', archw='Wikipedia: the 1917 building designed by Gilbert R. Horton, the 1924 building by Eugene H. McFarland; the National Register record lists Horton, McFarland and Foss and Company'),

N('belton-depot-west-glacier','Belton depot (West Glacier station)','West Glacier','mt','rail','standing',48.4961,-113.9794,'site','open','drive','stations','1906–1910',
  'The Great Northern reached this side of the Rockies in 1891, and the settlement here, called Belton after a settler named Bell, first had two box cars for a depot. The railway built the present wood-frame depot sometime between 1906 and 1910 (accounts differ; Wikipedia gives 1910), with rough-hewn siding in the rustic manner of the park\'s early buildings, to serve visitors to the new Glacier National Park. It was enlarged in 1935, the older part becoming the baggage and express room. Burlington Northern gave it in 1991 to the forerunner of the Glacier National Park Conservancy, which keeps its offices and a shop there.',
  'A rustic wood-frame depot that still carries the name Belton, beside the BNSF main line. Amtrak\'s Empire Builder still stops at the platform, but there is no ticket office or waiting room for passengers. The Belton Chalet, the railway\'s hotel that opened in June 1910, stands south of the depot, to which a trellised path once joined it. Interior not checked.',
  'The little rustic station that brought the first tourists to Glacier.',
  'The depot belongs to the Glacier National Park Conservancy, whose shop is inside; the platform and track are BNSF\'s. Hours not checked: the conservancy\'s pages could not be opened when this was written.',
  [W('West Glacier station'),['Great American Stations: West Glacier','https://www.greatamericanstations.com/stations/WGL'],
   ['NPS: Glacier park stores','https://www.nps.gov/glac/learn/bookstore.htm']],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours='?'),

N('london-coffee-house-fells-point','London Coffee House (854 South Bond Street)','Baltimore','md','hotel','standing',39.28095,-76.59526,'site','view','walk','','by 1774',
  'A brick house at the corner of South Bond and Thames Streets in Fells Point, near the old wharves. The mariner John Cattell bought the lease of the lot in 1771, and when he sold this part of it to John Stevenson in July 1774 the deed spoke of a house lately built there that had been run as the London Coffee House under a lease to Thomas Elliot. Coffee houses of the colonies were often taverns in all but name, with meals, drink and lodging near the harbour. In 1779 the shipwright Captain George Wells bought it, and his son lived in it; deeds went on calling it a coffee house long after it had stopped being one.',
  'The 18th-century brick building at 854 South Bond Street, with its later neighbour at 1532-1534 Thames Street, which also dates from the late 1700s and is sometimes wrongly called the George Wells House. Archaeologists dug the back yard in 1984 and found the cellar, hearth and brick oven of a lost rear wing. What the building is used for today was not checked. Interior not checked.',
  'One of the oldest buildings in Fells Point, a harbour coffee house of the 1770s.',
  'Private building: look from South Bond Street or Thames Street. Fells Point is a public neighbourhood of streets; parking is on the street or in paid lots.',
  [['Maryland Unearthed: Bond Street Site (18BC57)','https://apps.jefpat.maryland.gov/mdunearth/SiteSummaries/Site18BC57.aspx'],
   ['Wikipedia: List of the oldest buildings in Maryland','https://en.wikipedia.org/wiki/List_of_the_oldest_buildings_in_Maryland']],
  conf='', th=None, thn=None, brick='?', hours=''),

N('trinity-episcopal-church-seneca-falls','Trinity Episcopal Church','Seneca Falls','cny','worship','standing',42.91022,-76.79444,'exact','view','walk','','1885–1886',
  'The parish began in a small wooden church of 1834, where Amelia Bloomer was baptized in 1843. Outgrowing it, the congregation built the present church across the canal on Fall Street: the cornerstone was laid on June 2, 1885 and the church was finished the next year, of blue limestone from a nearby quarry, to designs by Brown and Dawson. It stands on the shore of Van Cleef Lake and is said locally to be the most photographed church in New York State. It is part of the Fall Street–Trinity Lane Historic District, with its parish house of 1916.',
  'A grey limestone Gothic church on the water. Inside are twenty stained-glass windows by Tiffany Studios, Henry Keck, Gibbs of Elmira and Haskins; one, "The Savior Knocking at the Door", is credited to Louis Comfort Tiffany. The altar, font, bell and choir window came from the first church. A visitor who wrote it up found it locked and was let in by a volunteer: go at service time or arrange a visit. Service times were not found.',
  'The lakeside stone church with a Tiffany window, said to be the most photographed in New York.',
  'An active Episcopal parish on Fall Street at Trinity Lane. Look from Fall Street and the lake shore; inside only at services or by arrangement with the parish. Street parking on Fall Street.',
  [['Exploring Upstate: Trinity Episcopal Church','https://exploringupstate.com/trinity-episcopal-church-seneca-falls-ny/'],
   W('Fall Street–Trinity Lane Historic District')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours='?',
  arch='Brown and Dawson', archw='Exploring Upstate: designed by Brown and Dawson; Wikipedia names Brown & Dawson as the district\'s architect'),

N('old-jones-county-jail-trenton-nc','Old Jones County Jail','Trenton','nc','gov','standing',35.06316,-77.3530,'site','view','walk','','',
  'A small one-storey brick jail on the south side of Jones Street near Market Street in Trenton, the county seat, beside the courthouse. The National Register nomination of the Trenton Historic District calls it possibly the earliest standing brick building in the town, but gives no year for it.',
  'Brick laid in common bond, with a frieze and corbelled cornice that runs all round and makes a pedimented gable at each end. The big segmental-arched windows still have their bars, under heavy stone arches with stone sills, and the iron door of four flat panels has a barred transom over it. What it is used for now was not checked. Interior not checked.',
  'A tiny barred brick jail, perhaps the oldest brick building in town.',
  'County property beside the Jones County Courthouse: look from Jones Street. Street parking in the town centre.',
  [['Trenton Historic District nomination (North Carolina copy)','https://files.nc.gov/ncdcr/nr/JN0005.pdf'],
   ['Courthouses.co: Jones County, North Carolina','https://courthouses.co/?p=6381'],
   W('Trenton Historic District (Trenton, North Carolina)')],
  conf='', th=None, thn=None, brick='?', hours=''),

N('wabasha-commercial-historic-district','Wabasha Commercial Historic District','Wabasha','mn','town','standing',44.38389,-92.03278,'area','view','walk','','1856–1928',
  'Wabasha calls itself the oldest town on the upper Mississippi, occupied since 1826, and grew quickly as a river and railway town in the later 1800s. Its downtown runs three and a half blocks along Main Street on a terrace above the river, with a short arm down Pembroke Avenue: 52 contributing buildings from 1856 to 1928, nearly all two-storey brick commercial blocks in a plain Italianate manner, with simple brick cornices and stone sills and keystones. All but 15 of the 59 buildings counted in 1982 date from the second half of the 19th century, and the street has been the town\'s business district without a break since then. It was listed on the National Register in 1982.',
  'Walk Main Street for the run of brick fronts. Look for the Anderson House, opened as the Hurd House hotel in 1856 and enlarged in 1887, long called Minnesota\'s oldest continuously operating bed and breakfast inn west of the Mississippi, which closed in 2009, and reopened after 2011 with a museum in place of its restaurant; the H. H. Jewell Building of 1880; and the former City Hall of 1894. The old Wabasha County Courthouse stands a few blocks west. The chamber of commerce has a walking tour of the district.',
  'A river town\'s whole brick main street, with a hotel open since 1856.',
  'Public streets; the shops, restaurants and the Anderson House keep their own hours. Street parking on Main Street.',
  [W('Wabasha Commercial Historic District'),W('Historic Anderson House Hotel'),NR('82003063','Wabasha Commercial Historic District'),
   ['Wabasha-Kellogg Chamber: about Wabasha','https://www.wabashamn.org/?p=721']],
  conf='', th=None, thn=None, brick='yes', bcol='red', hours='',
  apart='wabasha-county-courthouse-wabasha: the courthouse is one building a few blocks from the commercial district this entry covers'),

N('rotunda-baltimore','The Rotunda (Maryland Casualty Company building)','Baltimore','md','civic','standing',39.3362,-76.6305,'site','open','drive','','1921',
  'The Maryland Casualty Company outgrew its Tower Building downtown and in 1921 moved to the Hampden neighbourhood, to a new administration building in a residential setting: an H-shaped, four-storey neo-Georgian block with a bell tower and clock, designed by Otto G. Simonson (Baltimore Heritage gives the firm Simonson and Pietsch). The company outgrew it in turn, and in 1969 it thought of tearing it down for a larger office building; the developer Bernard Manekin persuaded it to make the building into shops and offices instead, and it opened as The Rotunda in 1971. A redevelopment of 2013 to 2016 added apartments, new shops and parking garages round it.',
  'The 1921 building with its bell tower, which still chimes the Westminster Quarters, now offices with shops on the ground floor; the Space Telescope Science Institute is among the tenants. The newer apartment block and garage stand beside it. Interior not checked.',
  'An insurance company\'s 1921 headquarters, saved from demolition by turning it into a mall.',
  'Privately owned shops, offices and apartments in Hampden; the shops are open to the public and keep their own hours. Parking garage on the site.',
  [W('The Rotunda (Baltimore)'),['Explore Baltimore Heritage: The Rotunda','https://explore.baltimoreheritage.org/items/show/319'],
   ['The Rotunda: history','https://rotundabaltimore.com/history/']],
  conf='mixed', th=None, thn=None, brick='?', hours='?',
  arch='Otto G. Simonson', archw='Wikipedia: designed by Otto Simonson; Baltimore Heritage: designed by architects Simonson & Pietsch, and a 1939 view caption names Otto G. Simonson'),
]

PIN_NOTES={
 'fort-donelson-water-batteries':'The OpenStreetMap viewpoint "Fort Donelson Cumberland Battery", which links the park\'s tour stop 4 page; parking is the mapped lot beside it.',
 'old-mandan-high-school':'The position in the Wikipedia article, at 406 4th Street.',
 'belton-depot-west-glacier':'The position in the Wikipedia article on West Glacier station.',
 'london-coffee-house-fells-point':'The address point for 854 South Bond Street from the ArcGIS geocoder; on the aerial it falls on the corner buildings at Bond and Thames Streets.',
 'trinity-episcopal-church-seneca-falls':'The church as mapped in OpenStreetMap at 27 Fall Street.',
 'old-jones-county-jail-trenton-nc':'Beside the Jones County Courthouse, on its east side as Courthouses.co describes it; the aerial does not single the jail out among the small buildings there, so the pin marks the spot only roughly.',
 'wabasha-commercial-historic-district':'The position in the Wikipedia article, on Main Street in the middle of the district.',
 'rotunda-baltimore':'The position in the Wikipedia article.',
}
