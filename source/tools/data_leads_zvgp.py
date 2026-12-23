# December 23, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Five places added: Emmanuel Lutheran Church of Harlemville, New York; the William Beekman house at Sharon, New York;
# St. James Church at Callicoon, New York; the old City Hall of Colorado City, Colorado Springs; the Young-Keenan House, Charleston.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]
def NP(n): return L('National Register record '+n,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def HM(n,t): return L('HMdb: '+t,'https://www.hmdb.org/m.asp?m='+n)

BATCH={'key':'leads_zvgp','label':'Leads settled: a Harlemville church, Judge Beekman\'s farmhouse, Colorado City\'s first city hall and a Charleston house of 1769','added':'2026-12-23 22:13'}

PLACES=[
N('emmanuel-lutheran-church-harlemville','Emmanuel Lutheran Church of Harlemville and Cemetery','Harlemville, Town of Hillsdale','hud','worship','standing',42.26557,-73.58369,'exact','view','drive','','1871–1873',
  "In 1870 the Lutheran congregation of St. John's in Ghent split, and the members living round Harlemville formed a society of their own, St. Immanuel's, incorporated on June 10, 1871. They built a frame church thirty by forty feet for $1,852; it was finished in 1873 and dedicated that summer, Franklin Ellis's county history says. The National Register record names Ed Coon as its architect. Church and cemetery were listed on the National Register in 2002.",
  look="A one-storey clapboarded frame church with a gable roof and a square bell tower, on a fieldstone foundation, beside a cemetery of about 200 burials that is still in use (Wikipedia). Interior not checked.",
  accn="An active church at the crossroads of County Route 21 and Pheasant Lane, Harlemville Road at Ten Broeck Road, east of the hamlet. No service times were found on a page of the church's own: look from the road and the cemetery, and treat the church as private outside services. Park on the road shoulder.",
  links=[W('Emmanuel Lutheran Church of Harlemville and Cemetery'),NP('01001505'),L('Franklin Ellis, History of Columbia County (1878): St. Immanuel\'s Church','https://www.usgennet.org/usa/ny/county/columbia/hill/germevangluth.htm')],
  brick='no',bcol='none',arch='Ed Coon',archw='National Register record 01001505 lists Coon, Ed under architects',hours='?'),

N('william-beekman-house-sharon-ny','William Beekman Mansion (Beekman 1802 Farm)','Sharon, near Sharon Springs','scho','house','standing',42.74801,-74.59786,'exact','view','drive','','1802',
  "William Beekman, first judge of the court held in Schoharie County, built this farmhouse, which he called his mansion, for his wife Joanna and their ten children in 1802, and ran a store on the farm as well. He died here on November 26, 1845, and is buried on the farm, as the state's roadside marker of 1939 says. The farm is now Beekman 1802, whose owners keep goats in a dairy barn of the early 1900s and bees on 59 acres of pasture and garden.",
  look="The house stands back from Route 10 behind a row of sugar maples that the farm thinks were planted when it was built; a long white barn and a pond lie behind it. The state marker of 1939 is at the roadside. Interior not checked.",
  accn="Private farm, the home of the Beekman 1802 business. Look from the shoulder of State Route 10 by the marker, half a mile south of Hanson Crossing Road; do not go up the drive. The farm gives tours on dates it announces to its email list; there are no set hours.",
  links=[HM('156042','William Beekman Mansion'),L('Beekman 1802: the farm','https://beekman1802.com/pages/the-farm')],
  brick='?'),

N('st-james-church-callicoon','St. James Church and Rectory','Callicoon, Town of Delaware','cat','worship','standing',41.76500,-75.05306,'site','view','walk','','1928',
  "An Episcopal church built in 1928 beside a rectory of about 1912, on Route 17B east of its meeting with Route 97 in Callicoon. Church and rectory were listed on the National Register in 1993. The congregation is very small: Wikipedia, from the church's parish reports, gives three members in 2023 and an average Sunday attendance of six in 2024.",
  look="A gabled church in the Mission style, its walls stuccoed, with a bell tower set at the peak of the front gable; beside it a plain Queen Anne rectory. Interior not checked.",
  accn="An Episcopal church on State Route 17B on the north side, just east of Route 97, a short walk up from the hamlet. No service times were found: look from the road. Street parking in the hamlet.",
  links=[W('St. James Church and Rectory (Callicoon, New York)'),NP('93001135')],
  brick='no',bcol='maybe',hours='?'),

N('city-hall-old-colorado-city','City Hall of Colorado City','Colorado Springs (Old Colorado City)','co','gov','standing',38.85114,-104.86856,'exact','view','walk','','1888',
  "Colorado City, incorporated in 1887, built its first city hall in 1888 for $5,000: the town offices, the jail and the fire department under one roof, the Register form says. Because most of the saloons and brothels were blocks away down Colorado Avenue, a jail closer to them was soon built at 26th and Cucharras. From about 1892 to 1902 the building was a school (Ward School, then Whittier School); later a hotel, then a bottling plant and garage in the 1930s and 1940s, and since then shops (Wikipedia). It was listed on the National Register in 1982.",
  look="A two-storey Richardsonian Romanesque building of rough stone and brick with a tower on the southeast corner rising a storey above the roof, its hipped roof on brackets; the tower probably held the fire bell. Two big round masonry arches over the old wagon doors on the ground floor, rock-faced sills and string courses, and stone quoins (Register form). Interior not checked; it is in commercial use.",
  accn="Privately owned commercial building at 2902 West Colorado Avenue, at the west end of Old Colorado City. Look from the sidewalk; go in only if a business there is open. Street parking on Colorado Avenue.",
  links=[W('City Hall of Old Colorado City'),NP('82002300'),L('National Register nomination form','https://npgallery.nps.gov/GetAsset/166fdf21-3317-4252-9a78-95cf849be752')],
  brick='?'),

N('young-keenan-house-charleston','Young-Keenan House (14 Water Street)','Charleston','sc','house','standing',32.77318,-79.92905,'exact','view','walk','','1769',
  "Thomas Young, who built 35 Church Street, built this Charleston single house in 1769. The date was confirmed when a small piece of mahogany inscribed \"T. Young, 1769\" was found in the framing. Young's widow sold it to Thomas Keenan in 1800, binding him not to open windows on the north side. Because the house stands on the corner of Water and Church Streets its address is on Water Street; it is also known as 45 Church Street (Historic Charleston Foundation's records, after Poston's Buildings of Charleston).",
  look="A white clapboarded single house of 1769 with two storeys of piazzas, on the corner of Church and Water Streets in the old walled city. Interior not checked.",
  accn="Private house. Look from the sidewalks of Church Street and Water Street; street parking is scarce in this part of the peninsula.",
  links=[L('Historic Charleston Foundation: 14 Water Street (Young-Keenan House)','https://hub.catalogit.app/historic-charleston-foundation/folder/entry/14-water-street-(young-keenan-house)')],
  brick='no',bcol='none'),
]

PIN_NOTES={
 'emmanuel-lutheran-church-harlemville':'On the small white building at the crossroads with the cemetery beside it, seen on the leaf-off aerial about 70 m from Wikipedia\'s coordinate.',
 'william-beekman-house-sharon-ny':'On the house seen on the aerial south of Route 10 by the state marker, with the barn and pond behind it that the farm describes.',
 'st-james-church-callicoon':'Wikipedia\'s coordinate for the listing, on the north side of Route 17B east of Route 97 as the listing says; which of the buildings there is the church was not told apart on the aerial.',
 'city-hall-old-colorado-city':'Address point for 2902 West Colorado Avenue, on the corner building seen on the aerial.',
 'young-keenan-house-charleston':'Between the address points for 14 Water Street and 45 Church Street, on the corner.',
}
