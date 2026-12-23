# December 23, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: Peacefield (the Old House) at Quincy; the T. R. R. Cobb House at Athens, Georgia; Kaese Mill at
# Accident, Maryland; The Cedars (Montgomery House) at Starkville, Mississippi.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_pfwa','label':'Leads settled: Peacefield, the Cobb House, Kaese Mill and The Cedars','added':'2026-12-23 11:55'}
PLACES=[
N('peacefield-old-house-quincy','Peacefield (the Old House), Adams National Historical Park','Quincy','bos','mansion','standing',42.25611,-71.01083,'site','open','walk','','1731–1927',
  "The home of John and Abigail Adams, and after them of John Quincy and Louisa Adams and three more generations of the family. Its oldest part was built in 1731 as a summer house for Leonard Vassall, a Jamaica sugar planter whose will names two of the people he held enslaved there; the Adamses came back from Europe in 1788 to live in it and enlarged it in the Georgian manner with a gambrel roof. After the last Adams to live there died in 1927 it was a museum of the Adams Memorial Society, and it passed to the National Park Service in 1946.",
  "A two-and-a-half-storey frame house with a gambrel roof, an orchard of old apple varieties and formal flower gardens, kept much as they were in Charles Francis Adams's day in the 1880s. Beside it stands the Stone Library of 1870, built of Quincy granite for John Quincy Adams's books, about 14,000 volumes. The rooms are seen on the park's guided tours.",
  '',
  "Adams National Historical Park (National Park Service), 135 Adams Street. Tours of the historic homes start at the park's visitor center at 1250 Hancock Street, where guided tours are booked in person on the day of the visit; entrance to the homes is $15 a person (2026), and an America the Beautiful pass covers it. Validated parking is in the Presidents Place garage behind the visitor center, entered from Saville Avenue; Adams Street outside the house is a public street and parking there is not guaranteed. Hours from the park's own page, read December 2026.",
  [W('Peacefield'),L('National Park Service: Adams NHP operating hours and seasons','https://www.nps.gov/adam/planyourvisit/hours.htm'),
   L('National Park Service: Adams NHP fees and reservations','https://www.nps.gov/adam/planyourvisit/fees.htm'),
   L('National Park Service: Adams NHP directions','https://www.nps.gov/adam/planyourvisit/directions.htm')],
  hours='Homes by tour Wednesday to Sunday, May 1 to November 13 (2026); grounds daily, sunrise to sunset; homes shut in the off-season',brick='?',
  apart='adams-birthplaces-quincy: the two birthplace farmhouses on Franklin Street, about 1.9 km south, are another site of the same park'),

N('trr-cobb-house-athens-ga','T. R. R. Cobb House','Athens','ga','house','standing',33.96028,-83.38528,'site','open','walk','','c. 1834–1852',
  "A Plantation Plain house of about 1834 that Joseph Henry Lumpkin, first chief justice of Georgia's Supreme Court, gave in 1844 to his daughter Marion and her husband, Thomas Reade Rootes Cobb, lawyer, slaveholder and Confederate officer. Cobb added rooms until by 1852 it had its octagonal wings and two-storey portico. After his family left in 1873 it served as rented rooms, a fraternity and a boarding house, then as a parish rectory; it was moved to Stone Mountain Park in 1985, where it sat unrestored for nearly twenty years, and was brought back to Athens in 2005 by the Watson-Brown Foundation, which restored it to its look of 1850.",
  "The restored house, with its eight-sided wings and two-storey portico, at Hill and Pope Streets in the Cobbham neighbourhood, opposite Fire Station No. 2. It is a museum of the Cobb family and of the people they held enslaved; the foundation's restoration won the Georgia Trust's preservation award in 2008. Rooms inside not described in what was read.",
  '',
  "Run as a house museum by the Watson-Brown Foundation, 175 Hill Street. The museum's own page (read December 2026) says tours, guided or self-guided, are by appointment only for now, to be asked for at least an hour ahead (a day ahead is better), with no tours December 23 to 28 or December 31, 2026. A $2 donation is asked of adults; children and students free. The parking lot behind the house is entered from Pope Street.",
  [W('T. R. R. Cobb House'),L('T.R.R. Cobb House: Visit','https://www.trrcobbhouse.org/visit')],
  hours='Tuesday to Friday 10 a.m. to 4 p.m., tours by appointment only (2026); closed Saturday to Monday and holidays',brick='?'),

N('kaese-mill-accident-md','Kaese Mill','Accident','md','industry','standing',39.650556,-79.296944,'area','view','drive','','1868',
  "A water-powered grist mill on Bear Creek north of Accident, built about 1868 by Henry August Kaese, a miller from Germany who settled in Garrett County after the Civil War. Its first wooden wheel was replaced about 1900 by a sixteen-foot iron overshot wheel from the Fitz Water Wheel Company of Hanover, Pennsylvania. When it was listed on the National Register in 1984 the owner still ground buckwheat in it now and then, and it kept nearly all its machinery: millstones, steel rollers, sifters and bolting reels. Wikipedia calls it the only fully working water-powered grist mill in Maryland.",
  "A two-and-a-half-storey frame mill of unpainted weatherboards under a steep standing-seam metal roof, facing north on Fish Hatchery Road, with the iron overshot wheel uncovered on its south side and the race from Bear Creek passing under the road to it. The stone and concrete foundation replaced one damaged by a W.P.A. road crew in the 1930s. Its present state is from the 1984 Register form and the aerial picture; nothing newer was read.",
  '',
  "Private property; the Register form (1984) lists it as privately owned. It stands on the south side of Fish Hatchery Road near Collier Road north of Accident: look from the road and do not go onto the property. No visiting hours were found.",
  [W('Kaese Mill'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/84001782'),
   L('National Register nomination (Park Service)','https://npgallery.nps.gov/GetAsset/53929231-902b-4306-850f-424f6edbb5c4')],
  brick='no',arch='Henry August Kaese',archw='National Register record (Park Service), architect field: "Kaese, Henry August, Sr."; Wikipedia says he built it'),

N('the-cedars-montgomery-house-starkville','The Cedars (Montgomery House)','Starkville','ms','mansion','standing',33.475278,-88.801111,'area','view','drive','','1837–1840',
  "A Greek Revival planter's house of 1837 to 1840 on Old West Point Road, the only raised-cottage plantation house left in Oktibbeha County, with the main rooms on the upper floor as on the Gulf Coast. The Register form says David Montgomery, planter and legislator, built it and his nephew W. B. Montgomery inherited it; a 2017 article on the Preservation in Mississippi site names W. B. Montgomery as the builder. W. B. Montgomery brought commercial dairying to the county, edited the Livestock Journal and was on the first board of trustees of what is now Mississippi State University.",
  "An L-shaped house with three two-storey pedimented porticoes, at the front and at both ends, each with a balcony across it. The ground floor of the main block is brick covered in stucco scored to look like cut stone; the upper floor is frame and clapboard on a walnut frame. Inside (1985 form): carved mantels, a ballroom upstairs, original iron and brass door hardware. The brick stables, barn, kitchen and carriage house are gone. Seen only from the road.",
  '',
  "A private house (the Register form, 1985; offered for sale as a family home in 2017). Not open to visitors: look from Old West Point Road only. The pin is the National Register list's point and not checked against the house itself.",
  [L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/85003003'),
   L('National Register nomination (Park Service)','https://npgallery.nps.gov/GetAsset/c473ad1b-7888-4427-b395-7ae74b9e3230'),
   L('Preservation in Mississippi (2017): Two antebellum houses in Starkville','https://misspreservation.com/2017/08/21/historic-for-sale-gillespie-jackson-house-starkville/')],
  conf='mixed',brick='no',builder='David Montgomery',archw='National Register nomination, section 8: "Builder/Architect David Montgomery, builder"; a 2017 article says W. B. Montgomery built it'),
]
PIN_NOTES={
 'peacefield-old-house-quincy':'From the coordinates of the Wikipedia article on Peacefield.',
 'trr-cobb-house-athens-ga':'From the coordinates of the Wikipedia article, at 175 Hill Street.',
 'kaese-mill-accident-md':'From the coordinates of the Wikipedia article. The aerial picture shows woods and a clearing there and the mill could not be made out under the trees; Fish Hatchery Road passes about 40 m away (OpenStreetMap), so the pin marks the area.',
 'the-cedars-montgomery-house-starkville':'The point the Wikipedia list of Oktibbeha County Register listings gives. It falls in trees beside a road; a house stands about 50 m to the west on the aerial picture, which may be The Cedars, but nothing read confirms it, so the pin marks the area.',
}
