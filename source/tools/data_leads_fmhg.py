# December 9, 2026: places from the leads queue (tools/leadq.py), each researched from sources read on the day:
# the Park Service's National Register records and forms, Wikipedia, the Canadian Register of Historic Places,
# the Historic Preservation Trust of Lancaster County, Lancaster County Magazine, Southern Market's own page,
# the New Georgia Encyclopedia, Rough Draft Atlanta, the Philadelphia Inquirer, WHYY and a Waymarking post.
from data_b import N
from data_ma import W
def NR(n): return ['National Register record '+n,'https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
BATCH={'key':'leads_fmhg','label':'Leads: Lancaster, Lookout Mountain, Atlanta, Atlantic City and St. Stephen','added':'2026-12-09 20:58'}
PLACES=[
N('southern-market-lancaster-pa','Southern Market (Farmer\'s Southern Market), Lancaster','Lancaster','pae','civic','standing',40.03583,-76.30583,'site','open','walk','','1888–',
  'A market house built in 1888 for the Southern Market Company, a private firm that had planned it since 1883, and the first large commission of the Lancaster architect C. Emlen Urban: a three-story Queen Anne head house on South Queen Street with a two-story market shed behind it along West Vine Street. The Historic Preservation Trust says the old buildings on the lot began coming down on April 1, 1888 and the market house was ready five months later. The city bought it in 1951; the market closed on April 26, 1986 after 98 years, and the building then held city offices and the visitors bureau. Sold by the city to the nonprofit Lancaster Equity, it was restored from 2020 and reopened as a food hall on January 27, 2022.',
  'The symmetrical front has two towers and seven bays divided by brick pilasters, heavy brick corbelling at the cornice, terra cotta ornament and a terra cotta "1888" in the centre pediment. Inside, the first floor is a food hall with a central bar; how much of the old market interior survives was not checked.',
  '','Owned and run as a food hall (Willow Valley Communities with Lancaster Equity). The market\'s own page says it is open five days a week, Wednesday to Sunday, and gives no times. Street parking and city garages downtown; a particular lot was not checked.',
  [NR('86003090'),W("Farmer's Southern Market"),['Historic Preservation Trust of Lancaster County: C. Emlen Urban, Southern Market','https://hptrust.org/c-emlen-urban-southern-market-center-on-south-queen-street/'],['Lancaster County Magazine: Southern Market comes full circle','https://www.lancastercountymag.com/southern-market-comes-full-circle/'],['Southern Market: about','https://soybean-oleander-5a4l.squarespace.com/about']],
  conf=None,brick='?',hours='Wednesday to Sunday; times not given on the market\'s own page',
  arch='C. Emlen Urban; J. Adam Burger',archw='National Register record lists Burger, J. Adam and Urban, C. Emlen; Wikipedia and the Historic Preservation Trust of Lancaster County name Urban as its designer',
  stone='1888',stonew='Historic Preservation Trust of Lancaster County: a terra cotta "1888" in the pediment of the centre bay'),
N('lookout-mountain-hotel-ga','Lookout Mountain Hotel (Carter Hall, Covenant College)','Lookout Mountain','ga','hotel','standing',34.965536,-85.374909,'site','view','drive','','1927–',
  'A resort hotel on the brow of Lookout Mountain, nicknamed "the Castle in the Clouds", designed by the Chattanooga architect R. H. Hunt in the Tudor Revival style. The Register form gives the groundbreaking as June 14, 1927 and the official opening as June 28, 1928; Wikipedia, citing the Chattanoogan, gives the opening as June 23, 1928. It was one of the attractions of the late 1920s on the mountain, with Fairyland Inn, Rock City and Ruby Falls, and closed several times in lean years. Covenant College moved into it in 1964 with 148 students, and it is now the college\'s Carter Hall. It was restored over about a decade to 2017 and listed on the National Register in 2019.',
  'A five-story concrete-framed building clad in rough stucco on a stone foundation, with a ten-story crenellated tower where its two wings meet; the copper lantern on the tower is a replacement, and parts of the tower were re-created from the original plans. The open porches enclosed in the 1960s were reopened in 2016. Interior not checked for visitors.',
  '','The building belongs to Covenant College, a private college, and is in use as its Carter Hall. Seen from the college grounds off Scenic Highway; whether visitors may walk the campus, and where to park, was not checked.',
  [NR('100003423'),W('Lookout Mountain Hotel'),['National Register form: Lookout Mountain Hotel','https://npgallery.nps.gov/GetAsset/5d31ab4d-c73d-453b-a335-154af09c49dc']],
  conf='mixed',brick='no',
  arch='R. H. Hunt',archw='National Register record: architect Hunt, Reuben Harrison (R. H.); Wikipedia the same'),
N('cyclorama-building-atlanta','Cyclorama building (Savanna Hall), Grant Park','Atlanta','ga','civic','standing',33.73416,-84.37106,'site','view','walk','','1921–',
  'The building put up in Grant Park in 1921, to designs by the Atlanta architect John Francis Downing, to house the Atlanta Cyclorama, the great round painting of the Battle of Atlanta, which the city had been given in 1898; six years later it also took in the locomotive Texas of the 1862 Andrews Raid. The Cyclorama shut here on June 30, 2015 and the painting went to the Atlanta History Center. The building was given to Zoo Atlanta, rebuilt inside from two floors to four, and reopened in 2020 as Savanna Hall, the zoo\'s event hall and offices, with a ballroom looking out over its African savanna.',
  'The old Cyclorama building, now the zoo\'s Savanna Hall, faces Grant Park; its front terrace looks into the park. The painting and the locomotive are no longer here. The inside is an event venue and offices; interior not checked for visitors.',
  '','Owned by Zoo Atlanta, used for its events and offices. Seen from Grant Park, a public city park; parking for the park and zoo not checked.',
  [W('Atlanta Cyclorama & Civil War Museum'),['New Georgia Encyclopedia: Cyclorama','https://www.georgiaencyclopedia.org/articles/history-archaeology/cyclorama/'],['Rough Draft Atlanta: former Cyclorama building reopens as Savanna Hall (2020)','https://roughdraftatlanta.com/2020/02/05/former-cyclorama-building-reopens-as-savanna-hall-event-space-at-zoo-atlanta/']],
  conf=None,brick='?',
  arch='John Francis Downing',archw='New Georgia Encyclopedia, Cyclorama: "In 1921 a new building, designed by Atlanta architect John Francis Downing, took in the painting"',
  apart='cyclorama-building-boston: a different cyclorama building, in Boston'),
N('st-michaels-church-atlantic-city','St. Michael\'s Church, Ducktown','Atlantic City','njs','worship','standing',39.35809,-74.44043,'exact','view','walk','','1912–',
  'The church of Atlantic City\'s Italian parish in the Ducktown neighbourhood, on North Mississippi Avenue. A Waymarking post on its cornerstone says the parish began with a first Mass in 1904 in an empty storefront at Mississippi and Atlantic Avenues and that the church was consecrated in 1912, its building also serving as the parish school until the school next door was finished in 1926. WHYY calls it the historically Italian church that brought the Wedding of the Sea to Atlantic City. When the city\'s Catholic parishes were merged into the Parish of St. Monica in 2015 the diocese said St. Michael would close; the same Waymarking post says it stayed open for Masses (weekly in summer, the first Sunday of the month otherwise), and parishioners were still petitioning against its closing in 2019 and 2020. Whether it is in use now was not confirmed.',
  'A pale classical front with three tall stained-glass windows over three arched doors, and the cornerstone, from the street; Dante Hall stands beside it. Interior not checked.',
  '','A Catholic church of the Diocese of Camden at 10 North Mississippi Avenue, now part of the Parish of St. Monica, if it is still in use. Look from the street; when it opens was not found.',
  [['Waymarking: 1912, St. Michael\'s Roman Catholic Church','https://www.waymarking.com/waymarks/wmYT9N_1912_St_Michaels_Roman_Catholic_Church_Atlantic_City_NJ'],['Philadelphia Inquirer: Atlantic City parishes merging; two churches closing (2015)','https://www.inquirer.com/philly/news/new_jersey/20150606_Atlantic_City_parishes_merging__two_churches_closing.html'],['WHYY: parishioners protest church closures','https://whyy.org/articles/atlantic-city-celebrates-wedding-of-the-sea-as-parishioners-protest-church-closures-photos']],
  conf='mixed',brick='no',bcol='maybe',hours='?'),
N('todd-mansion-st-stephen','Todd Mansion, St. Stephen','St. Stephen','nb','landmark','standing',45.19489,-67.28116,'exact','view','walk','','1890–1895',
  'A two-and-a-half-storey Second Empire house on Union Street built in 1890 to 1895 for the family of William F. Todd, who was in the lumber trade, manufacturing and shipping. The town has designated it a Local Historic Place for its architecture and for the Todd family.',
  'The Register points to its full-height bays and mansard roof, and to the iron cresting along the roof line and the window trim, which have been kept. A private house; interior not checked.',
  '','45 Union Street. A private house: look from the street.',
  [['Canadian Register of Historic Places: Todd Mansion','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=8357']],
  conf=None,brick='?'),
]
PIN_NOTES={
 'southern-market-lancaster-pa':'The coordinate from Wikipedia\'s article, checked on the aerial.',
 'lookout-mountain-hotel-ga':'The coordinate from Wikipedia\'s article (from the Register\'s list), checked on the aerial.',
 'cyclorama-building-atlanta':'The coordinate from Wikipedia\'s article, checked on the aerial.',
 'st-michaels-church-atlantic-city':'The ArcGIS address point for 10 North Mississippi Avenue, checked on the aerial.',
 'todd-mansion-st-stephen':'The ArcGIS address point for 45 Union Street, checked on the aerial.',
}
