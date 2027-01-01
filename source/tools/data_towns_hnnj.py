# January 1, 2027: four old town centres of New York, from the National Register's historic districts the Atlas lacked
# (tools/gaps.py ny --districts). Every fact comes from a source opened for this batch, mostly each district's nomination.
# Pins are on the main street or main crossing, looked at with the pin check. No pictures added here.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'towns_hnnj','label':'New York: four old town centres','added':'2027-01-01 13:52'}
PLACES=[
N('hartwick-hamlet','Hartwick hamlet (Hartwick Historic District)','Hartwick','scho',
  'town','standing',42.65975,-75.05000,'area',
  'public','walk','','c. 1800–1963',
  'A hamlet at a crossing of the East Branch of Otego Creek that grew around grist and saw mills from the early 1800s. From 1901 an electric trolley line from Oneonta made it a midpoint on the way to Herkimer, with offices, a powerhouse and a car barn here. The car barn burned in 1925 with eight cars, passenger service ended in the early 1930s, and the line was given up about 1940.',
  'County Road 11, still called Main Street, is the walk. Look for the small hotel of about 1810 to 1820 with its two-story porch (3095, the post office when the district was nominated in 2013); the stone house built about 1833 for Freeborn Thrall, set back behind Ionic porch columns (3109); the Methodist church of 1839, its tower added in 1878 (3080); the Christian church of 1853, given its eight-sided tower and spire in 1879 (3083); the First Baptist church (3110; the nomination says 1856, a state marker 1854); the little brick bank of about 1920 with grooved blocks over its columns (3092); and the coal and feed store of about 1901 beside the old trolley line (3152).',
  'Three old churches, a stone house and a feed store that stood beside a vanished trolley line.',
  'The road and sidewalks are public; the buildings are homes, churches and businesses, so look from the street. No public parking lot is mapped: park legally along a side street.',
  [W('Hartwick Historic District'),L('National Register: Hartwick Historic District, record and nomination','https://npgallery.nps.gov/AssetDetail/NRIS/13000610'),L('Historical marker: Baptist Church','https://www.hmdb.org/m.asp?m=148812')],
  stars=2,
  brick='?',
  trig='yes',legow='The district\'s National Register nomination describes triglyphs and metopes on the frieze of the brick bank, 3092 County Road 11'),
N('irvington-village-center','Irvington\'s Main Street (Irvington Historic District)','Irvington','hud',
  'town','standing',41.03932,-73.86800,'area',
  'public','walk','','1838–1939',
  'A Hudson River village laid out as building lots and auctioned in 1850, just after the railroad came through. Main Street climbs from the river and station to the old Albany Post Road (Broadway), and the village lived on the waterfront\'s coal, lumber and greenhouse works and on the great estates around it.',
  'Start at the 1889 railroad station at the foot of the hill and walk up Main Street. Look for the Pateman Building of about 1852 by the river (4 West Main); the brick Village Hall of 1901 with its clock tower and cupola (85 Main); the McVickar House of 1853, now the Irvington Historical Society (131 Main); the Church of St. Barnabas, begun as a chapel school in 1853 and enlarged into a church ten years later, and the granite Presbyterian church of 1869 (both on North Broadway); and the Cosmopolitan Building of 1895, designed by Stanford White, its walls coated to look like cut stone, with two small domes (50 South Buckhout). The Lord & Burnham Building, now the public library, has its own entry here.',
  'A steep river village with buildings by Stanford White and James Renwick.',
  'The streets are public; most buildings are homes, shops, churches or offices. The historical society\'s page gives the McVickar House hours as Thursdays and Saturdays, 1 to 4 pm. Village parking rules were not checked.',
  [L('National Register: Irvington Historic District, record and nomination','https://npgallery.nps.gov/AssetDetail/NRIS/13001095'),L('Irvington Historical Society: about the village and the McVickar House','https://irvingtonhistoricalsociety.org/about/')],
  stars=2,
  brick='some'),
N('jamestown-downtown','Downtown Jamestown (Jamestown Downtown Historic District)','Jamestown','wny',
  'town','standing',42.09636,-79.24131,'area',
  'public','walk','','1873–1956',
  'James Prendergast settled a lumber and mill site here on the outlet of Chautauqua Lake, and the place became a village in 1827. After the railroad came in 1860 it grew into a furniture and worsted-cloth city, and downtown filled with banks, stores, hotels and theatres; building moved to the edges of the city after 1956.',
  'Mostly three and four story blocks around Third and Main, with a few much taller. Look for the six-story Fenton Building of 1900 with its cut-off corner (2 East Second); the four-story Arcade Building of 1898 beside the railroad, built around a tall inner court (an atrium) and empty in 2026, when money to stabilise it was being sought (North Main Street, by the tracks); the ten-story Hotel Jamestown of 1924, put up for buyers at the city\'s furniture shows (110 West Third); and the limestone Bank of Jamestown, begun in 1918 and added to in 1924 (202 North Main). The Wellman Building and the Palace Theater, now the Reg Lenna Center for the Arts, have their own entries here.',
  'A small city whose downtown of the furniture years is still largely standing.',
  'The streets are public; go inside only where a business is open. A parking lot is mapped on West Second Street; its rules and prices were not checked.',
  [L('National Register: Jamestown Downtown Historic District, record and nomination','https://npgallery.nps.gov/AssetDetail/NRIS/14000935'),L('City of Jamestown: 2026 downtown revitalisation application','https://www.ny.gov/sites/default/files/2026-06/Jamestown_DRI9_Application.pdf')],
  stars=3,
  brick='some',
  th=[42.09506,-79.24130],thn='A parking lot on West Second Street'),
N('lancaster-central-avenue','Central Avenue, Lancaster (Central Avenue Historic District)','Lancaster','wny',
  'town','standing',42.90125,-78.67050,'area',
  'public','walk','','c. 1860–1940',
  'The old business block of a village east of Buffalo that grew with railroads, industry and, from 1894, an electric trolley. Fires in 1894 and 1896 burned out the wooden commercial centre, and it was rebuilt in brick over the next few decades. Urban renewal in the 1960s and 70s took many of the neighbouring buildings on West Main Street and left this group standing.',
  'A short walk along Central Avenue and the start of West Main. Look for the Town Hall and Opera House of about 1894, by architect George J. Metzger, with its off-center clock tower (21 Central); the Raynor Exchange of 1894, its name and year on a carved stone (16 Central); the Cushing Block of about 1896, with diamond patterns in the brickwork and an old painted sign on its south side (33 Central); the older mansard-roofed building with a turret at 1 West Main; and the Potter-Eaton House of about 1895, moved behind the Opera House in 1940 to save it (40 Clark Street). Building details are from the district\'s 2014 nomination.',
  'A village hall with an opera house inside and a clock tower on top.',
  'The streets and sidewalks are public. The Lancaster Historical Society\'s museum on Clark Street gives its hours as the 2nd and 4th Sundays of the month, 2 to 4 pm; the other buildings are businesses, offices and homes. Street parking lines Central Avenue and West Main.',
  [L('National Register: Central Avenue Historic District, record and nomination','https://npgallery.nps.gov/AssetDetail/NRIS/14000911'),L('Lancaster Historical Society: museum hours','https://lancasternyhistoricalsociety.org/')],
  stars=3,
  brick='yes'),
]
PIN_NOTES={
'lancaster-central-avenue':'On Central Avenue beside the Town Hall and Opera House, from its address point and the aerial.',
'hartwick-hamlet':'On Main Street (County Road 11) between the churches and the crossing with Route 205, placed from address points and the aerial of March 2022.',
'irvington-village-center':'Main Street in front of the Village Hall, from its address point; the aerial of March 2025 shows the hall standing.',
'jamestown-downtown':'The crossing of Third and Main Streets, from an address lookup; the aerial of April 2024.',
}
