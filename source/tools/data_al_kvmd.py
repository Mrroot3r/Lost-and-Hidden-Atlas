# Alabama: a first scatter of National Register places in Greene, Sumter and Montgomery counties, read from the
# National Register records and Wikipedia articles, with visitor details from search results where a page quoted them.
from data_b import N
from data_ma import W

def NR(n, label='National Register record'): return [label, 'https://npgallery.nps.gov/AssetDetail/NRIS/%s' % n]
PRIV = 'Private property; look from the public road only. Who owns it now, and any open days, not checked.'

BATCH={'key':'al_kvmd','label':'Alabama: Greene, Sumter and Montgomery counties','added':'2026-11-30 07:32'}

PLACES=[
N('st-johns-in-the-prairie-forkland','St. John\'s-in-the-Prairie','Forkland','al','worship','standing',32.6475,-87.88167,'site','view','drive','','1859–',
  'A wooden Gothic Revival church built in 1859 on a plantation south of Greensboro as a Methodist church, to a design credited to the architect Richard Upjohn. After the Civil War its Methodist planter owner became an Episcopalian and had the building moved across the Black Warrior River to its present site in 1878. The congregation had been organized in 1834. It was listed on the National Register in 1975. One source dates the building to 1860-1861.',
  'A wooden Gothic Revival country church; the 1973 National Register photographs show the front, a window detail and the roof framing over the chancel. Interior not checked.',
  '','A congregation still meets here (as of 2017, Wikipedia). Service times, and whether the church can be entered, were not found: ask the parish. The pin is the Register point on County Road 4 at Forkland. Parking not checked.',
  [W('St. John\'s-In-The-Prairie'), NR('75000313')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours='?', arch='Richard Upjohn', archw='National Register record (architect: Upjohn, Richard); Wikipedia says the design is credited to him'),

N('rosemount-forkland','Rosemount','Forkland','al','landmark','standing',32.67111,-87.90778,'exact','view','drive','','1832–1855',
  'A Greek Revival plantation house called the "Grand Mansion of Alabama", built in stages from 1832 to 1855 by Williamson Allen Glover on land his father gave him; the main block dates from 1835 and is credited to the state architect William Nichols. The Glovers enslaved over 300 people between 1830 and 1860. The house later went through periods of disrepair and restoration, and a large restoration was begun around 2005.',
  'A three-floor house with a two-storey Ionic portico, a T-shaped plan, a cornice with dentils and the largest rooftop cupola on a house in Alabama, holding a music room. The gardens, carriage house, schoolhouse, barns and slave cabins listed in the article are gone. Interior not checked.',
  '',PRIV,
  [W('Rosemount (Forkland, Alabama)'), NR('71000099')],
  conf='', th=None, thn=None, brick='?'),

N('thornhill-forkland','Thornhill','Forkland','al','landmark','standing',32.68833,-87.92917,'site','view','drive','','1833–',
  'A Greek Revival plantation house built in 1833 by James Innes Thornton, Alabama\'s secretary of state from 1824 to 1834, who then became a planter. A six-column Ionic portico was added around 1850. The house is 55 ft wide with a 14 ft by 40 ft central hall and a spiral stair; additions of about 1900 to 1949 were taken down in 1994 and rebuilt to suit the original house. The Historic American Buildings Survey recorded it in 1934; it was listed on the National Register in 1984.',
  'The house with its two-storey portico and lattice-railed balcony, an 1845 plantation schoolhouse among old post oaks, and the family cemetery a few hundred feet east of the house. The brick kitchen behind the house burned. Interior not checked.',
  '',PRIV,
  [W('Thornhill (Forkland, Alabama)'), NR('84000618')],
  conf='', th=None, thn=None, brick='?', arch='William Nichols', archw='Wikipedia says Nichols is believed to have designed the house (Wikipedia: Thornhill); the National Register record names James Jones Thornton'),

N('kirkwood-eutaw','Kirkwood','Eutaw','al','landmark','standing',32.84667,-87.89583,'exact','view','drive','','1858–',
  'A wood-framed Greek Revival house with Italianate touches, begun in 1858 for Kirksey; the Civil War stopped the work and left several features unfinished. The balcony railings, cupola and other details were completed in the 1970s when Roy and Mary Swayze restored it, work that won the family a National Trust for Historic Preservation Honor Award in 1982. It was recorded by the Historic American Buildings Survey in 1934 and listed on the National Register in 1976.',
  'Two main floors under a low hipped roof with a large cupola, bracketed eaves and a two-sided Ionic portico. Interior not checked.',
  '',PRIV,
  [W('Kirkwood (Eutaw, Alabama)'), NR('76000327')],
  conf='', th=None, thn=None, brick='no', bcol='none'),

N('boligee-hill-boligee','Boligee Hill (Myrtle Hill)','Boligee','al','landmark','standing',32.75972,-87.98889,'exact','view','drive','','1840–',
  'A plantation house on land settled in 1835 by Dr. John David Means, who held 110 enslaved people in 1850. The house went up in 1840; the Hays family bought it in 1869 and called it Myrtle Hall for the sweet myrtle round it. The Beeker family restored it in 2007 and renamed it Myrtle Hill. Listed on the National Register in 1982.',
  'A restored antebellum plantation house. What survives inside was not checked.',
  '',PRIV,
  [W('Boligee Hill'), NR('82002014')],
  conf='', th=None, thn=None, brick='?'),

N('sumter-county-courthouse-livingston','Sumter County Courthouse','Livingston','al','civic','standing',32.58278,-88.18833,'exact','open','drive','','1902–',
  'A Beaux-Arts courthouse finished in 1902, designed by Chapman and Frederick Ausfeld. It is two storeys of red brick with terra-cotta trim over a stone-clad foundation, under a dome and cupola. It stands in a town square inside an iron fence, with a brick well pavilion of 1924 and a brick probate office from the 1830s beside it. Listed on the National Register in 1972.',
  'The dome, the terra-cotta ornament and the two older brick buildings on the square. Interior not checked.',
  '','A working county courthouse on the town square in Livingston; the square can be walked at any time. Court office hours not checked. Parking on the streets round the square, not checked.',
  [W('Sumter County Courthouse (Alabama)'), NR('72000180')],
  conf='', th=None, thn=None, brick='yes', bcol='red', hours='?'),

N('coffin-shop-gainesville','The Coffin Shop','Gainesville','al','landmark','standing',32.82167,-88.15833,'area','view','drive','','1860–1870',
  'A small wood-frame building put up by Edward N. Kring between 1860 and 1870 as extra space for his carpenter shop next door. A plain gable-fronted building with a shotgun plan, known as the Coffin Shop. Listed on the National Register in 1985.',
  'A clapboard front with scalloped bargeboard trim on the gable and board-and-batten sides. Interior not checked.',
  '','Who owns it, and whether it can be entered, not checked; look from the street in Gainesville.',
  [W('Coffin Shop'), NR('85002930')],
  conf='', th=None, thn=None, brick='no', bcol='none'),

N('gainesville-historic-district-sumter','Gainesville Historic District','Gainesville','al','town','standing',32.81502,-88.15844,'area','view','drive','','1832–',
  'A river town on the Tombigbee founded in 1832, which was an important inland port before the railroads came. The district, 76 acres and 24 historic buildings when listed, takes in Federal, Greek Revival and Victorian houses; a second district, Main-Yankee Street, lies in the same town. Gainesville had 172 people in 2020.',
  'Old houses along the streets near McKee Street (Alabama Highway 39). The Sumter County Historical Society owns Aduston Hall (built 1844-1846 as a summer home for Amos Travis), which serves as the district\'s welcome centre; a search listing says it is mostly open during the spring Sumter Heritage Days. Its other hours were not found.',
  '','Walk the public streets; the houses are private. Parking not checked.',
  [W('Gainesville Historic District'), W('Gainesville, Alabama'), NR('85002925')],
  conf='', th=None, thn=None, brick='?'),

N('oakhurst-emelle','Oakhurst (Winston Place)','Emelle','al','landmark','standing',32.78,-88.26917,'exact','view','drive','','1854–',
  'A two-storey wood-frame Greek Revival house built in 1854 for Augustus Anthony Winston, a Mobile banker and cotton factor; also called Winston Place and Mitchell Place. It is five bays wide with a one-storey porch across the front and a bracketed cornice, a mix sometimes called bracketed Greek Revival. On the Alabama Register in 1980 and the National Register in 1987.',
  'The porch and bracketed cornice. Interior not checked.',
  '',PRIV,
  [W('Oakhurst (Emelle, Alabama)'), NR('86003563')],
  conf='', th=None, thn=None, brick='no', bcol='none'),

N('powder-magazine-montgomery','Powder Magazine','Montgomery','al','fort','standing',32.38139,-86.32806,'exact','view','drive','','1861–',
  'A Confederate gunpowder store built in 1861 on a bluff over the Alabama River west of the city, used for general storage after the war. A park was proposed for the site in the 1970s, but it stood empty until an artificial whitewater park opened beside it in 2023. Listed on the National Register in 1973.',
  'A one-storey brick building with a pyramidal roof, walls 24 in thick and an entry door with an iron sill and bars. The brick colour was not checked.',
  '','Beside the whitewater park; access to the building itself and the park\'s hours not checked. Parking not checked.',
  [W('Powder Magazine (Montgomery, Alabama)'), NR('73000370')],
  conf='', th=None, thn=None, brick='?'),

N('union-station-montgomery','Union Station and Trainshed','Montgomery','al','rail','standing',32.38056,-86.31417,'exact','open','drive','stations','1898–1979',
  'A brick and limestone Romanesque Revival station built by the Louisville and Nashville Railroad in 1898 on the bluff over the Alabama River, with a 600 ft shed over six tracks; its design kept passengers apart by race. Passenger trains stopped in 1979. It was listed on the National Register in 1973 and made a National Historic Landmark in 1976 for its railroad history and for the train shed, a rare surviving gable-roofed 19th-century shed.',
  'The station and the shed, now with asphalt parking where the tracks were. Part of it houses the Montgomery Area Visitor Center and other tenants. Interior not checked.',
  '','A search listing gives the visitor center at 300 Water Street, phone 334-262-0013, open Monday to Saturday 9 to 5, but called it possibly out of date and sources disagree on the address; call before going. Parking not checked.',
  [W('Montgomery Union Station'), NR('73000368')],
  conf='', th=None, thn=None, brick='?', hours='?'),

N('old-ship-ame-zion-montgomery','Old Ship African Methodist Episcopal Zion Church','Montgomery','al','worship','standing',32.37139,-86.31167,'exact','ask','drive','','1852–1918',
  'The oldest African American church congregation in Montgomery, founded in 1852. The present Classical Revival building, by Jim Alexander and finished in 1918, is the fourth the congregation has put up on the spot. Alabama Register 1976; National Register 1991.',
  'A Classical Revival church. Interior not checked.',
  '','A search listing says tours are by appointment only (483 Holcombe Street, phone 334-647-1154); ask first.',
  [W('Old Ship African Methodist Episcopal Zion Church'), NR('90002177')],
  conf='', th=None, thn=None, brick='?', arch='Jim Alexander', archw='Wikipedia: designed by Jim Alexander, completed 1918'),

N('st-johns-episcopal-montgomery','St. John\'s Episcopal Church','Montgomery','al','worship','standing',32.38028,-86.30722,'exact','open','drive','','1855–',
  'A Gothic Revival church designed by the New York firm of Frank Wills and Henry Dudley and completed in 1855 on the same block as the parish\'s 1830s brick church, which was taken down in 1869 and its bricks used for an addition. It hosted the 1861 Secession Convention of Southern Churches and was the church of Jefferson Davis while Montgomery was the Confederate capital; Union orders closed it in 1865. Enlarged in 1906. Listed on the National Register in 1975.',
  'A Gothic Revival sanctuary on Madison Street. Interior not checked.',
  '','A parish church; service times not checked (the parish\'s own page was not opened).',
  [W('St. John\'s Episcopal Church (Montgomery, Alabama)'), NR('75000326')],
  conf='', th=None, thn=None, brick='?', hours='?', arch='Frank Wills; Henry Dudley', archw='Wikipedia: designed by the New York firm of Frank Wills and Henry Dudley'),

N('grace-episcopal-mount-meigs','Grace Episcopal Church','Mount Meigs','al','worship','standing',32.355,-86.0975,'exact','view','drive','','1892–',
  'A small Carpenter Gothic Episcopal church built in 1892 at Mount Meigs. On the Alabama Register in 1980 and the National Register in 1982.',
  'A Carpenter Gothic church. Interior not checked.',
  '','Services and whether it can be entered not checked; look from the road.',
  [W('Grace Episcopal Church (Mount Meigs, Alabama)'), NR('82002067')],
  conf='', th=None, thn=None, brick='?', hours='?'),

N('edgewood-montgomery','Edgewood (Thomas House)','Montgomery','al','landmark','standing',32.34694,-86.28667,'exact','view','drive','','1821–',
  'A two-storey Federal-style frame house built in 1821 by Zachariah T. Watkins, the oldest surviving house in Montgomery. Listed on the National Register in 1973. It is also known as the Thomas House.',
  'A frame Federal house. Interior not checked.',
  '','Present use and any visiting not checked; look from the street.',
  [W('Edgewood (Montgomery, Alabama)'), NR('73000367')],
  conf='', th=None, thn=None, brick='no', bcol='none'),

N('tankersley-rosenwald-school-hope-hull','Tankersley Rosenwald School','Hope Hull','al','civic','standing',32.14222,-86.35694,'exact','view','drive','','1922–1967',
  'A two-room school built in 1922 for Black children, to a plan by Samuel L. Smith from his book Community School Plans (1924). The local Black community raised $1,500, the public gave $2,800 and the Rosenwald Fund $1,000. It taught grades 1 to 6 and held a community library, and closed in 1967 at desegregation. Alabama Register 2003; National Register 2009; an Alabama Historical Commission marker stands by it.',
  'A Bungalow/Craftsman-style school building and its marker. Interior not checked.',
  '','Present owner and any visiting not checked; look from the road.',
  [W('Tankersley Rosenwald School'), NR('08001332')],
  conf='', th=None, thn=None, brick='?', arch='Samuel L. Smith', archw='Wikipedia: designed by Samuel L. Smith from his Community School Plans (1924)'),
]

PIN_NOTES={
 'st-johns-in-the-prairie-forkland':'The National Register point on County Road 4 at Forkland; the church is hidden under trees on the aerial, so the pin marks the site.',
 'rosemount-forkland':'The coordinate in the Wikipedia article, checked on the aerial.',
 'thornhill-forkland':'The coordinate in the Wikipedia article; the aerial shows an open field with no clear house at the pin, so it marks the site only.',
 'kirkwood-eutaw':'The coordinate in the Wikipedia article, checked on the aerial.',
 'boligee-hill-boligee':'The coordinate in the Wikipedia article, checked on the aerial.',
 'sumter-county-courthouse-livingston':'The coordinate in the Wikipedia article, on the courthouse square.',
 'coffin-shop-gainesville':'The coordinate in the Wikipedia article; no building could be made out at the pin on the aerial (Wikipedia lists it as a relocated building), so it marks the area.',
 'gainesville-historic-district-sumter':'The National Register point for the district; the pin marks the area.',
 'oakhurst-emelle':'The coordinate in the Wikipedia article.',
 'powder-magazine-montgomery':'The coordinate in the Wikipedia article.',
 'union-station-montgomery':'The coordinate in the Wikipedia article.',
 'old-ship-ame-zion-montgomery':'The coordinate in the Wikipedia article.',
 'st-johns-episcopal-montgomery':'The coordinate in the Wikipedia article.',
 'grace-episcopal-mount-meigs':'The coordinate in the Wikipedia article.',
 'edgewood-montgomery':'The coordinate in the Wikipedia article.',
 'tankersley-rosenwald-school-hope-hull':'The coordinate in the Wikipedia article.',
}
