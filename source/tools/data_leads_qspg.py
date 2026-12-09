# December 9, 2026: leads from the queue (PROMPTS.md job 3), settled one at a time. Each place here began as a lead (a name
# from a video tour or a row in an earlier session's note); the lead was a tip only and every fact below comes from the
# sources linked on the place.
from data_b import N
from data_ma import W
BATCH={'key':'leads_qspg','label':'Leads settled: Cheyenne, Philadelphia, Newark, Kansas City and Springfield','added':'2026-12-09 07:52'}

PLACES=[
N('nagle-warren-mansion-cheyenne','Nagle-Warren Mansion','Cheyenne','wy','landmark','standing',41.13507,-104.81297,'exact','open','walk','','1886–1888',
  'A Romanesque Revival stone mansion on East 17th Street, built from 1886 to 1888 for Erasmus Nagle, a Cheyenne merchant and politician, at a cost the Register papers put at $50,000. Nagle died in 1890; his family lived on there until 1907, and in 1910 Francis E. Warren, United States senator and former governor of Wyoming, bought it, and entertained Presidents Theodore Roosevelt and William Howard Taft there. After Warren died in 1929 his widow gave the house to the YWCA. In 1960 the soft stone of the walls began to crumble and the outside was covered in stucco. Since 1997 it has been a bed and breakfast.',
  'The main house, the stone carriage house (once a stable for four horses, now joined to the house) and the original stone smokehouse stand together. The inn\'s own pages show carved cherry woodwork on the stair by Anton Schaeffer, stained glass, a ceiling of carved leather by the saddle maker Frank Meanea, and iron, brass and copper fireplaces in the parlours. The outer walls are under stucco.',
  'A senator\'s mansion where two presidents dined, now an inn.',
  'A bed and breakfast at 222 East 17th Street, on the edge of downtown. Its own tour page says the mansion opens for public tours at different times of the year and gives private tours by arrangement; no set days were given. Street parking.',
  [W('Nagle–Warren Mansion'),['National Register record 76001955','https://npgallery.nps.gov/AssetDetail/NRIS/76001955'],['Nagle Warren Mansion: the tour','https://www.naglewarrenmansion.com/tour'],['Cowboy State Daily: Even after 137 years, still a showstopper (2023)','https://cowboystatedaily.com/2023/12/10/even-after-137-years-cheyennes-nagle-warren-mansion-still-a-showstopper']],
  brick='?',hours='?'),
N('benjamin-franklin-hotel-philadelphia','Benjamin Franklin Hotel (The Franklin Residences)','Philadelphia','pae','hotel','standing',39.94938,-75.15516,'exact','view','walk','hotels','1923–1925',
  'A big hotel that filled most of a block of Chestnut Street, opened on January 14, 1925, on the site of the Continental Hotel of 1857 to 1860, from whose balcony President-elect Abraham Lincoln spoke on February 21, 1861. The Continental was pulled down in 1924. The new hotel was designed by Horace Trumbauer with John N. Gill. It closed in 1980, was listed on the National Register in 1982, and was turned into apartments and offices; the ballroom, first made into offices, was put back in 1988 so the work would qualify for federal tax credits.',
  'The lamp from the Continental\'s balcony was kept and hangs on the "Lincoln Balcony" at the same spot (Wikipedia). Inside, Trumbauer\'s lobby runs across most of the block, with a crimson and gold plaster ceiling of rosettes, sunbursts and nymphs on horseback after Wedgwood\'s pottery and a checkerboard marble floor; it was painted over in the 1990 conversion and restored by Stanev Potts Architects, and is now divided between the apartments, offices and shops (Philadelphia Inquirer, 2017). The ballroom is let for weddings and banquets. Whether the lobby can be seen by passers-by was not checked.',
  'Lincoln\'s balcony lamp, on the hotel that replaced his.',
  'An apartment and office building at 834 Chestnut Street; see it from Chestnut Street between 8th and 9th. Paid parking and transit in Center City.',
  [W('The Franklin Residences'),['National Register record 82003808','https://npgallery.nps.gov/AssetDetail/NRIS/82003808'],['Philadelphia Inquirer: The grandest lobby in Philadelphia is grand again (2017)','https://www.inquirer.com/philly/columnists/inga_saffron/20170108_Good_Eye__The_grandest_lobby_in_Philadelphia_is_grand_again.html']],
  brick='?',arch='Horace Trumbauer; John N. Gill',archw='National Register record 82003808: architects Trumbauer, Horace and Gill, John N.; Wikipedia and the Philadelphia Inquirer name Trumbauer'),
N('medical-tower-newark-nj','Medical Tower (Medical Arts Building)','Newark','njn','civic','standing',40.72713,-74.17870,'exact','view','walk','','1927',
  'A seven-storey office block for doctors at 31-33 Lincoln Park, built in 1927 to designs by the Newark architect William E. Lehmann. The Newark Academy of Medicine had moved to the park in 1919 and doctors followed it, and the Medical Tower made the old park of mansions into a centre for doctors\' offices through the 1940s and 1950s. The doctors left for the suburbs and the big hospitals in the 1950s, and in 1980 the building was made into housing for older people (Register form for the Lincoln Park Historic District).',
  'Patterned brickwork on the second to sixth floors, with limestone facing across the first and seventh (Register form). NJIT\'s Newark architecture list calls it Romanesque Revival. A residence: interior not checked.',
  'Where Newark\'s doctors moved in, 1927.',
  'A residential building on the south side of Lincoln Park, in the Lincoln Park Historic District; see it from the park or the street. Street parking.',
  [['National Register form: Lincoln Park Historic District (PDF)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/84002646_text'],['NJIT, Newark architecture: Medical Arts Building','https://dana.njit.edu/items/show/45']],
  brick='?',arch='William E. Lehmann',archw='Register form for the Lincoln Park Historic District (84002646): "Designed by Newark architect William E. Lehmann" (also spelled Lehman on the same form and by NJIT)'),
N('strawberry-hill-museum-kck','St. John\'s Orphanage (Strawberry Hill Museum)','Kansas City, Kansas','ks','inst','standing',39.11332,-94.61903,'exact','open','walk','','1887',
  'A Queen Anne house finished in 1887 for the family of Margaret Cruise Scroggs, the first house the young architect John G. Braecklein was asked to design. In 1919 St. John the Baptist Catholic Church bought it for an orphanage run by the Sisters of St. Francis of Christ the King, and four additions of grey stone went up from 1922 to 1930. The orphanage cared for more than 3,000 children before it closed in 1988; the Strawberry Hill Ethnic Cultural Society then bought it and restored the house as a museum of the neighbourhood\'s Croatian and other Eastern European settlers. It is on the Kansas State Register as St. John\'s Orphanage.',
  'The house is brick with stone and wood trim, with the grey stone orphanage wings behind (Clio). Inside, seen by guided tour only.',
  'A Victorian mansion that sheltered 3,000 orphans.',
  'Run by the Strawberry Hill Ethnic Cultural Society at 720 North 4th Street. Its page gives guided tours only, at 11:30, 1:00 and 2:30, tickets bought ahead (adults $15, children 6 to 12 $5, under 6 free); closed June to August; a Christmas season runs from November into January. Street parking.',
  [['Clio: Strawberry Hill Museum and Cultural Center','https://theclio.com/tour/991/1'],['Strawberry Hill Museum: plan a visit','https://strawberryhillmuseum.org/plan-a-visit/'],['Kansas Historical Society: register listings, Wyandotte County','https://www.kansashistory.gov/natreg/natreg_listings/search/page:4/county:WY/records:all']],
  brick='?',hours='Saturdays and Sundays, guided tours at 11:30, 1:00 and 2:30, March to May, September and November to January; closed June to August',
  arch='John G. Braecklein',archw='Clio, citing the Kansas State Register listing form for St. John\'s Orphanage (1994): "the first home commissioned to the young architect John G. Braecklein"'),
N('springfield-high-school-dome-oh','Springfield High School (The Dome)','Springfield','oh','civic','standing',39.91632,-83.80851,'exact','view','walk','','1911',
  'Springfield\'s high school of 1911 at 700 South Limestone Street, designed by Albert Pretzinger of Dayton and modelled on the Library of Congress, with a big white dome. When the school was split in 1960 it became South High School; it closed in 2008 when the two were merged again in a new building on the North High site. With a state grant of $11.3 million it reopened in 2015 as the Springfield Center of Innovation, called The Dome.',
  'The dome can be seen from inside the building (Springfield News-Sun, 2015). The school district runs a career centre and the John Legend Theater there, and leases space to the Global Impact STEM Academy and Clark State Community College (Wikipedia). Interior not otherwise checked.',
  'A high school built to look like the Library of Congress.',
  'School and college buildings of the Springfield City School District; see the dome from South Limestone Street. Street parking.',
  [W('South High School (Springfield, Ohio)'),W('Springfield High School (Springfield, Ohio)'),['Springfield News-Sun: South High reopens as The Dome (2015)','https://www.springfieldnewssun.com/news/local/south-high-reopens-the-dome-thursday/r8D8SnSwiFXa0BIJPil0CM']],
  brick='?',arch='Albert Pretzinger',archw='Wikipedia, South High School (Springfield, Ohio): "designed by Albert Pretzinger of Dayton and modeled after the Library of Congress"'),
]

PIN_NOTES={
 'nagle-warren-mansion-cheyenne':'Address point for 222 East 17th Street, on the house with trees round it on the aerial.',
 'benjamin-franklin-hotel-philadelphia':'Address point for 834 Chestnut Street, on the large block on the aerial.',
 'medical-tower-newark-nj':'Address point for 31 Lincoln Park, on the taller block facing the park on the aerial.',
 'strawberry-hill-museum-kck':'Address point for 720 North 4th Street, on the house at the corner on the aerial.',
 'springfield-high-school-dome-oh':'Moved from the address point for 700 South Limestone Street onto the dome, seen on the aerial.',
}
