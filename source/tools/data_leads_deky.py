# December 12, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Eight places added: Baldwin's Mill (Chatham County, North Carolina); St. George's Church, Mohegan Lake, New York;
# the Milwaukee Auditorium (Miller High Life Theatre); the Estes ("Flat Iron") building, Fall River; the Mohawk Hotel,
# Brooklyn; the Electric Building, Portland, Oregon; Washington School, Tacoma; the Masonic Temple (City Center), Jackson, Michigan.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_deky','label':'Leads settled: a Chatham County mill, a LaFarge chapel and six city buildings','added':'2026-12-12 21:55'}

PLACES=[
N('baldwins-mill-pittsboro-nc',"Baldwin's Mill",'Pittsboro','nc','industry','standing',35.82639,-79.23444,'site','view','drive','','by 1807; restored 1941',
  "A water-powered grist mill on Terrells Creek in northern Chatham County, working by 1807 and named for Samuel Baldwin, farmer, miller and Baptist preacher, who bought it in 1854; his family ran it until the late 1920s and held it until 1941, the National Register form says. By then the roof and siding were largely gone, and the new owner had it put back in repair that summer with its old appearance kept, an early private act of preservation in the state. It was listed on the National Register in 1986 as a district: the mill, its stone dam, races and an old stretch of road.",
  look="A heavy timber-framed mill about 30 by 40 feet, one and a half storeys to the road and two and a half behind, on a dry fieldstone foundation, with a tin roof and weatherboarding of 1941. The form of 1985 describes a steel overshot wheel 18 feet across at the north end, a stone dam and pond across the road, a stone-lined tail race, the burr millstones still inside and a corn bin covered with graffiti from the 1860s. How it looks today was not checked beyond the aerial.",
  hook='A Chatham County mill rescued in 1941, when saving old buildings was rare.',
  accn="Private property: the mill tract also holds the owners' houses, and the form says nothing of visitors. The state road (SR 1520, an unpaved road in 1985) runs between the mill pond and the mill, so look from the road only. No parking was found; do not block the road or the driveways.",
  links=[L("National Register nomination: Baldwin's Mill (North Carolina State Historic Preservation Office)",'https://files.nc.gov/ncdcr/nr/CH0535.pdf'),W("Baldwin's Mill"),L('National Register record 86000007','https://npgallery.nps.gov/AssetDetail/NRIS/86000007')],
  brick='no'),

N('st-georges-church-mohegan-lake',"St. George's Church (former), Mohegan Lake",'Mohegan Lake','midh','worship','standing',41.32482,-73.85045,'site','view','drive','','1911–1912',
  "A small stone chapel in the Norman manner, built in 1911 and 1912 across the road from the LaFarge family's house: Aimee LaFarge Heins had it designed by the New York firm of Hewitt and Bottomley in memory of her husband, the architect George Lewis Heins, who died in 1907. Her father, the painter and glass designer John LaFarge, designed three of its windows, since replaced. It was a mission chapel without its own priest; it was last used for services in 1983, sold by its parish, and stood empty until a developer renovated it in the early 2000s, Hudson Valley Ruins reported in 2012, when it opened as a winery. It was listed on the National Register in 2012.",
  look="A small stone chapel on East Main Street (US 6). What it is used for now was not confirmed: the winery's web address no longer belongs to it. Interior not checked.",
  hook="John LaFarge's family chapel, from empty to a winery.",
  accn="Privately owned. Look from East Main Street; whether anything in it is open to the public now was not checked.",
  links=[L('Hudson Valley Ruins: St. George\'s Church, Mohegan Lake (2012)','https://www.hudsonvalleyruins.org/rob/?p=909'),L('National Register record 12000262','https://npgallery.nps.gov/AssetDetail/NRIS/12000262')],
  brick='no',arch='Hewitt and Bottomley',archw="Hudson Valley Ruins (2012) and the National Register record (which spells it Hewett & Bottomley)"),

N('milwaukee-auditorium-miller-high-life-theatre','Milwaukee Auditorium (Miller High Life Theatre)','Milwaukee','wi','civic','standing',43.04189,-87.91776,'site','open','walk','','1908–1909',
  "Built on the site of the Milwaukee Industrial Exposition Building, which burned in 1905: the cornerstone was laid on August 1, 1908 and the auditorium was dedicated on September 21, 1909, Wikipedia says. It held 13,520 people and had its own orchestra; Theodore Roosevelt gave his speech here on October 14, 1912, just after he was shot across the street. It was renovated in 1978, taken over by the Wisconsin Center District in 1995, rebuilt inside as a theatre from 2001 to 2003 and renamed the Milwaukee Theatre, and is now the Miller High Life Theatre.",
  look="The 1909 building fills the block at 500 West Kilbourn Avenue; the inside was rebuilt as a theatre in 2001 to 2003. Interior not checked beyond that.",
  hook='Where Roosevelt spoke with a bullet in his chest.',
  accn="A working concert theatre run by the Wisconsin Center District; anyone with a ticket goes in for a show. The theatre's own box office page gives its address, 500 West Kilbourn Avenue; show times are on its calendar. Downtown parking garages and street parking.",
  links=[W('Miller High Life Theatre'),L('Miller High Life Theatre: box office','https://www.millerhighlifetheatre.com/box-office')],
  brick='?',hours='?',arch='Alfred Clas',archw="Wikipedia's article on the theatre names Alfred Clas as architect"),

N('estes-flat-iron-building-fall-river','Estes Building ("Flat Iron" building)','Fall River','south','civic','standing',41.69059,-71.15908,'site','view','walk','','about 1908',
  "A wedge-shaped commercial block at the meeting of Second Street and Plymouth Avenue, put up about 1908 by J. Edmund Estes, treasurer of the Estes Mills, and known in Fall River as the Flat Iron building, the Fall River Historical Society says. It had shops on the ground floor and flats on the two floors above.",
  look="A three-storey brick block on the point between Second Street and Plymouth Avenue, with a cornice and shopfronts on the ground floor, as a 2017 photograph on Wikimedia Commons shows. Interior not checked.",
  hook="Fall River's own little flatiron.",
  accn="Private; look from the street. Street parking nearby.",
  links=[L('Fall River Historical Society: Stuck in the Middle (2022)','https://fallriverhistorical.org/TimeTravel/?p=126')],
  brick='?'),

N('mohawk-hotel-brooklyn','Mohawk Hotel (The Mohawk apartments), Clinton Hill','Brooklyn (Clinton Hill)','nyc','hotel','standing',40.68723,-73.96543,'site','view','walk','','1904',
  "A Beaux-Arts residential hotel of 1904 by Neville and Bagge, architects of grand apartment houses on Manhattan's Upper West Side, on Washington Avenue between Greene and Lafayette Avenues: the finest hotel in Clinton Hill, with a dining room, maid and porter service and room service, Brownstoner wrote in 2010. It stood sealed up in the late 1970s and was made into apartments in the 1980s. It is in the Clinton Hill Historic District.",
  look="A large building with two wings flanking a central entrance. Interior not checked.",
  hook="Clinton Hill's grand hotel, sealed up and brought back.",
  accn="Private apartments, 379 Washington Avenue. Look from the street. Street parking; the Clinton–Washington Avenues station of the G train is close by.",
  links=[L('Brownstoner: Building of the Day, 379 Washington Avenue (2010)','https://www.brownstoner.com/architecture/building-of-the-29')],
  brick='?',arch='Neville and Bagge',archw='Brownstoner, Building of the Day (2010)'),

N('electric-building-portland-or','Electric Building, Portland, Oregon','Portland','or','civic','standing',45.52013,-122.67884,'site','view','walk','','1910',
  "A nine-storey office block built in 1910 for the Portland Railway, Light and Power Company, as its headquarters and its main generating station, which made direct current for nearby buildings and for the streetcars, the National Register form says. Passers-by could see and hear the generators through two-storey arched windows on the street. The architect was Carl L. Linde and the builder the Hurley Mason Company. In 1941 the generator floors were turned into offices and shops to designs by A. E. Doyle and Associates. It was listed on the National Register in 1989.",
  look="Two lower storeys of buff rusticated terra cotta with arched openings, and orange-brown brick above, between sheet-metal belt courses, with terra cotta cartouches topping the piers and a wide sheet-metal cornice. The form of 1988 says the sockets of about 1,100 light bulbs that once outlined the building at night are still to be seen in the brick piers. Interior not checked.",
  hook='A power station you could hear from the sidewalk.',
  accn="Privately owned office building, 621 SW Alder Street at SW Broadway. Look from the street. Downtown paid parking; MAX light rail and streetcar stops close by.",
  links=[W('Electric Building (Portland, Oregon)'),L('National Register record 89000059','https://npgallery.nps.gov/AssetDetail/NRIS/89000059'),L('National Register form: Electric Building','https://npgallery.nps.gov/GetAsset/183f27e5-9b4d-4e86-ae92-d2d4108970d6')],
  brick='?',arch='Carl L. Linde; A. E. Doyle and Associates',builder='Hurley Mason Company',archw="National Register form (1988): designed by Carl L. Linde, built by the Hurley Mason Company; the 1941 alteration of the ground floors designed by A. E. Doyle & Associate"),

N('washington-school-tacoma','Washington School (Washington-Hoyt Elementary)','Tacoma','wa','civic','standing',47.27154,-122.48646,'site','view','walk','','1906, 1910, 1949',
  "A Colonial Revival school of 1906 by Frederick H. Heath, with a four-classroom addition of 1910 and a further wing and lunchroom of 1949 by Mock and Morrison built to match, in the Proctor district of north Tacoma, the National Register form says; it was listed in 2006, when it was also called Washington-Hoyt Elementary. In 2013 the district gutted and rebuilt the inside, keeping and restoring the outside as the Register listing required, KING 5 reported.",
  look="Red brick and sandstone with a wooden cornice, on three levels; the 1906 and 1910 parts have load-bearing masonry walls. The inside was rebuilt in 2013.",
  hook='A 1906 Tacoma school kept to its façade.',
  accn="A Tacoma public school, 3701 North 26th Street. Look from the street; school grounds are not open to visitors during the school day. Street parking.",
  links=[L('National Register record 06000729','https://npgallery.nps.gov/AssetDetail/NRIS/06000729'),L('National Register form: Washington School','https://npgallery.nps.gov/GetAsset/9b98f15a-9c35-4c7c-8ad0-d1f6535847a6'),L('KING 5 (NBC News): Historic Tacoma school getting a makeover (2013)','https://www.nbcnews.com/news/amp/wbna53408832')],
  brick='yes',bcol='red',arch='Frederick H. Heath; Mock and Morrison',archw="National Register form (2006): the 1906 and 1910 parts by Frederick Heath, the 1949 additions by Mock & Morrison"),

N('masonic-temple-jackson-mi','Masonic Temple (City Center), Jackson','Jackson','mi','civic','standing',42.24626,-84.40786,'site','view','walk','','1908',
  "A four-storey Masonic Temple built in 1908, home of Jackson Masonic Lodge No. 17 until the lodge moved to Michigan Center in 1988, JTV reported; in the 1990s Vermeulen Furniture took it over for showrooms, until the firm moved in 2014. The city bought it in 2017 (WKAR), and in March 2024 began converting its lower floors into a training kitchen and event space, to be called the City Center, the city's own news page says.",
  look="A four-storey downtown building at 145 West Cortland Street. Interior not checked; it was being renovated in 2024 and 2025.",
  hook="A Masonic Temple that became a furniture showroom and now the city's kitchen.",
  accn="Owned by the City of Jackson. Whether any of it is open yet was not checked: look from the street. Downtown street parking and city lots.",
  links=[L('JTV: Historic Masonic Temple to be new home for Jackson School of the Arts','https://jtv.tv/historic-masonic-temple-new-home-jackson-school-arts'),L('WKAR: Jackson earmarks money for restaurant incubator at Masonic Temple (2022)','https://www.wkar.org/wkar-news/2022-03-23/jackson-city-council-earmarks-money-for-restaurant-incubator-at-masonic-temple-downtown'),L('City of Jackson: improvements underway at City Center','https://www.cityofjackson.org/CivicAlerts.aspx?AID=1242')],
  brick='?'),
]

PIN_NOTES={
 'baldwins-mill-pittsboro-nc':"The National Register list point. On the aerial it falls in trees beside the dirt road, about 60 m from a red-roofed building on the north side of the road across from the mill pond, which may be the mill; the mill was not picked out for certain among the buildings on the tract, so the pin marks the site.",
 'st-georges-church-mohegan-lake':'Address point for 1715 East Main Street.',
 'milwaukee-auditorium-miller-high-life-theatre':'Address point for 500 West Kilbourn Avenue.',
 'estes-flat-iron-building-fall-river':'Moved from the street junction of Second Street and Plymouth Avenue onto the narrow wedge-shaped building in the point between the two streets just north of it, seen on the 2023 aerial. A 2017 photograph on Wikimedia Commons, taken 18 m away and titled Flat Iron Building (1908), shows the building there.',
 'mohawk-hotel-brooklyn':'Address point for 379 Washington Avenue.',
 'electric-building-portland-or':'Address point for 621 SW Alder Street.',
 'washington-school-tacoma':'Address point for 3701 North 26th Street.',
 'masonic-temple-jackson-mi':'Address point for 145 West Cortland Street (the lookup gave Cortland Avenue).',
}
