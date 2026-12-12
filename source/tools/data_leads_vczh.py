# December 12, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: the Johnson Stage Station, Gunnison County, Colorado; the Benedictine College North Campus
# Historic Complex, Atchison, Kansas; Arlington Heights High School, Fort Worth, Texas; the Lawyers Title
# Insurance Company building, 188 Montague Street, Brooklyn.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_vczh','label':'Leads settled: a Colorado stage station, an Atchison abbey campus, a Fort Worth school and a Brooklyn title building','added':'2026-12-12 09:05'}

PLACES=[
N('johnson-stage-station-gunnison-co','Johnson Stage Station (Carr Ranch)','Powderhorn vicinity, Gunnison County','co','hotel','ruins',38.320493,-107.223173,'area','public','drive','','1878 or 1884–1997',
  "A stage stop at the mouth of Johnson Gulch on the Lake Fork of the Gunnison, where the wagon roads to Lake City, Sapinero and Gunnison met. Charley Johnson ran his freight business from it and put up travellers and other haulers overnight. Wikipedia gives 1878 for the station; the National Register nomination dates its first three log cabins to about 1884 and says the earlier stop of 1878 was Barnum, two miles south. Nathan C. Carr and his sons bought it in 1890 and made it the headquarters of a ranch and sawmill; the land passed to the Bureau of Land Management in 1997 and the site was listed on the National Register in 2017.",
  look="Four hewn-log cabins of the 1880s and 1890s (the Johnson cabin, a saloon, a guest cabin and an east cabin), their earth or sheet-iron roofs fallen in, with a workshop, a garage, privies, two root cellars, old barbed-wire and split-rail fences, flowers and vines planted in the early 1900s, and the Carr family cemetery, overgrown, on a knob, all on about two acres. The nomination calls the ruins easily read. The cabins are fragile: look from outside.",
  hook='A freight stop of the San Juan wagon roads, left to the sagebrush.',
  accn="On Bureau of Land Management land (Gunnison Field Office), open public land on the federal map. The nomination places it 2.2 miles south on Gunnison County Road 64 from Colorado Highway 149, on the east side of the road; the pin is the Register's point and marks the area only. The nearest mapped parking is an area by Blue Mesa Road about 400 m north-west. Roofs have collapsed into the cabins: do not go inside.",
  links=[W('Johnson Stage Station'),L('History Colorado: National Register nomination, Johnson Stage Station (5GN.6070)','https://www.historycolorado.org/sites/default/files/media/documents/2018/5gn6070.pdf'),L('Bureau of Land Management, Colorado cultural heritage highlights 2015','https://www.blm.gov/sites/blm.gov/files/uploads/Programs_Cultural_HeritageandPaleontology_Archaeology_WhatWeManage_Colorado_2015COHighlights.pdf')],
  conf='mixed',th=[38.32354,-107.22602],thn='Mapped parking by Blue Mesa Road',brick='no',bcol='none'),

N('benedictine-college-north-campus-atchison-ks',"Benedictine College North Campus Historic Complex (St. Benedict's Church)",'Atchison, Kansas','ks','inst','standing',39.5725,-95.1144,'site','view','walk','','1859–1906',
  "The oldest corner of St. Benedict's College, which Benedictine monks opened in Atchison in 1858; the Register listing of 1982 takes in four buildings. The cornerstone of the brick college and priory, now the Old Priory and Lemke Hall, was laid on May 29, 1859, and the monks moved in that September. The cornerstone of St. Benedict's Church was laid on August 26, 1866; Francis Himpler drew a Romanesque church after the churches of the Rhine, it was under roof by the fall of 1868, its facade was finished by 1872, the east tower and bells came in 1891, and it was consecrated on Thanksgiving Day, 1906. The monastery north of the church, now Freshman Hall, was designed by Alfred Meier and finished in August 1893, then the largest building in Atchison; Bishop Fink Hall stands beside Lemke Hall.",
  look="A brick basilica on a stone foundation, 162 feet long, with twin helm-roofed towers about 150 feet tall, stained glass including a large rose window over the doors, and inside groined vaults on ten cast-iron columns, stencilled and painted with murals (some added in 1906 and 1922, some replaced by symbols in the 1950s), as the nomination describes them in 1982. Beside it the three-and-a-half-storey brick monastery of 1893 with its tall corner tower, and the brick college of 1859 and Bishop Fink Hall. The newer abbey church on the campus is not part of the listing.",
  hook='A Rhineland church raised on a frontier river town\'s wagon money.',
  accn="On the Benedictine College campus at Second and Division Streets; St. Benedict's Parish uses the church, and the college's ministry page says the parish keeps perpetual adoration in its nave. Mass times and visiting hours were not read from the parish's own page. The college halls are in use: see them from the campus walks and streets. Street parking.",
  links=[L('Kansas Historical Society: National Register nomination (scan)','https://www.kansashistory.gov/resource/national_register/nominationsNRDB/Atchison_BenedictineCollegeNorthCampusHistoricComplexNR.pdf'),L('National Register record 82002651','https://npgallery.nps.gov/AssetDetail/NRIS/82002651'),L('Benedictine College: Mass times and sacramental life','https://www.benedictine.edu/faith-life/sacramental'),W('Benedictine College')],
  brick='yes',bcol='red',hours='?',arch='Francis Himpler; Alfred Meier',
  archw="The National Register nomination (1982): Francis Himpler drew St. Benedict's Church; Alfred Meier was the architect of the 1893 monastery. The church was got under roof by the Brown-Bier Construction Company in 1868."),

N('arlington-heights-high-school-fort-worth','Arlington Heights High School','Fort Worth','tx','civic','standing',32.73194,-97.38583,'site','view','drive','','1937',
  "Arlington Heights High School was founded in 1922; its present building opened for the fall term of 1937. It was paid for by the W.P.A. at a cost of $333,000, designed by the Fort Worth architect Preston M. Geren and built by Butcher and Sweeney, Historic Fort Worth says. Wings were added to the east and west in 1949 and 1958. Students call it \"The Hill\": it looks south over the Trinity River valley and can be seen from Interstate 30.",
  look="A symmetrical red-brick Georgian Revival school: a three-storey gabled centre block with two-storey wings, and a projecting gabled portico with cast-stone classical details under a wooden lantern. Historic Fort Worth says it is little altered except that the wooden sash windows were replaced. Interior not checked.",
  hook='A W.P.A. school on the hill above the Trinity.',
  accn="An active Fort Worth Independent School District high school: see it from the street and the public sidewalks; the building is not open to visitors. Street parking nearby outside school hours.",
  links=[L('Historic Fort Worth: Arlington Heights Senior High School','https://historicfortworth.org/property/arlington-heights-senior-high-school-rosedale'),W('Arlington Heights High School')],
  brick='yes',bcol='red',arch='Preston M. Geren',builder='Butcher and Sweeney',
  archw='Historic Fort Worth: "designed by the local architect Preston M. Geren; contracting work was completed by Butcher and Sweeney"; Wikipedia: "based on a design by Preston Geren Sr."'),

N('lawyers-title-insurance-building-188-montague-brooklyn','Lawyers Title Insurance Company Building, 188 Montague Street','Brooklyn (Brooklyn Heights)','nyc','civic','standing',40.69389,-73.99146,'exact','view','walk','','1904–1906',
  "A ten-storey Beaux-Arts office building put up in 1904 to 1906 for the Lawyers Title Insurance Company, designed by Helmle, Huberty & Hudswell. It stands partly on the site of the first Brooklyn Academy of Music, which burned in 1903, when the blocks round Borough Hall had become Brooklyn's own financial district of banks, trust and title companies. A Landmarks Preservation Commission report names it among the bank and title buildings of this block of Montague Street, once called Bank Row.",
  look="A tall, narrow office front whose richest classical ornament is high up, just under the roof; Brownstoner advises looking up, since the ground floors along the street have been remodelled. Interior not checked.",
  hook='Title money built Bank Row where the Academy of Music burned.',
  accn="Private office building on Montague Street between Court and Clinton Streets: see it from the sidewalk. Borough Hall subway station is close by.",
  links=[L('Brownstoner: Building of the Day, 188 Montague Street','https://www.brownstoner.com/architecture/building-of-the-day-188-montague-street'),L('Landmarks Preservation Commission: designation report (Brooklyn Trust Company Building)','https://s-media.nyc.gov/agencies/lpc/lp/1905.pdf')],
  brick='?',arch='Helmle, Huberty & Hudswell',
  archw='Brownstoner, Building of the Day: "Architect: Helmle, Huberty & Hudswell"; a Landmarks Preservation Commission designation report names the same firm for the ten-storey Lawyers Title Insurance Company building, 188-190 Montague.'),
]

PIN_NOTES={
 'johnson-stage-station-gunnison-co':'The National Register list point for the listing. On the satellite picture the point is open sagebrush at the mouth of a side gulch east of the Lake Fork valley road; the cabins could not be made out, so the pin marks the area only.',
 'benedictine-college-north-campus-atchison-ks':'The National Register list point for the listing, at Second and Division Streets.',
 'arlington-heights-high-school-fort-worth':'The coordinate in the Wikipedia article on the school.',
 'lawyers-title-insurance-building-188-montague-brooklyn':'ArcGIS address point for 188 Montague Street.',
}
