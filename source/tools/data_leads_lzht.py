# Leads settled from the queue (tools/leadq.py), December 27, 2026: the places that stood up.
# Sources read: the National Register record and form, Historical Marker Database pages, The Victoria Advocate,
# Texas Time Travel, Wikipedia, Southern Spirit Guide, the Alabama Historic Cemetery Register file.
from data_b import N
from data_ma import W

BATCH={'key':'leads_lzht','label':'Leads: a bayfront hotel in Palacios, a depot hotel in Oneonta and a night rider\'s grave','added':'2026-12-27 18:11'}

PLACES=[
N('luther-hotel-palacios-tx','Luther Hotel','Palacios','tx','hotel','standing',28.69960,-96.21597,'exact','view','drive','','1903, moved 1904 or 1905',
  'A wooden resort hotel that was cut in three and hauled half a mile by mules. The Palacios town company had Jules C. Leffland design it in 1903, as the Bay View Hotel, on the East Bay, and D. D. Rittenhouse built it. '
  'Two years later, by the National Register form (Wikipedia says 1904), it was moved to face the South Bay and given long wings and a porch said to be the longest in Texas. Charles and Elsie Luther bought it in 1936, took down the long porch, '
  'put up the two-story columned porch and added a motor court in 1941. A fire in 1944 gutted the attic over the middle and east wings, and it reopened. In 2022 it was under contract to a buyer who wanted it torn down; townspeople fought that, and a new owner bought it in August 2024 and pledged to restore it.',
  'A long frame hotel facing the bay: a middle block with four giant columns and a balcony, two long wings with rows of dormers, all on brick piers. On the west side of the lot is the 1941 motor court, an Art Moderne row of eleven units with a small garage by each door, vacant when the form was written in 2010. The interior is not open.',
  'A 1903 seaside hotel that mules pulled across town in three pieces.',
  '408 South Bay Boulevard, Palacios, between Fourth and Fifth Streets. Privately owned. The Texas Time Travel heritage site lists it as closed, and no page read says it has reopened. Look from the boulevard.',
  [['National Register record: Luther Hotel','https://npgallery.nps.gov/AssetDetail/NRIS/10000251'],
   ['National Register form (Texas Historical Commission copy)','https://atlas.thc.texas.gov/NR/pdfs/10000251/10000251.pdf'],
   W('Luther Hotel'),
   ['Historical Marker Database: the Luthers','https://www.hmdb.org/m.asp?m=293843'],
   ['The Victoria Advocate: the hotel is sold for restoration (2024)','https://victoriaadvocate.com/2024/08/21/the-luther-hotel-is-sold-to-new-owner-for-restoration-and-preservation/'],
   ['Texas Time Travel: Luther Hotel','https://texastimetravel.com/directory/luther-hotel/']],
  conf='mixed', th=None, thn=None, brick='no', arch='Jules C. Leffland; O. J. Howard', builder='D. D. Rittenhouse',
  archw='The National Register form names Leffland as architect of 1903, Rittenhouse as builder and Howard as architect of the 1941 work.', stars=3),

N('garner-hotel-oneonta-al','Garner Hotel Building','Oneonta','al','hotel','standing',33.94456,-86.47628,'exact','view','walk','','1915',
  'A three-story hotel put up in 1915 for people arriving by train. The John Garner Hotel stood by the Louisville and Nashville depot, which a state historical marker places behind it. The depot was moved away in 1975 and is on this map as the Oneonta Depot. The hotel block is still here, with businesses on its first floor when the account read was written.',
  'A three-story block on First Avenue East. A town welcome marker names the Garner Hotel Building among the historic sites of Oneonta. Interior not checked.',
  'The railroad hotel that outlasted the railroad station beside it.',
  '111 First Avenue East, downtown Oneonta. The building is private: look from the sidewalk.',
  [['Southern Spirit Guide: Old Garner Hotel','http://www.southernspiritguide.org/category/libraries/page/2/'],
   ['Historical Marker Database: the depot behind the Garner Hotel','https://www.hmdb.org/m.asp?m=38894'],
   ['Historical Marker Database: Welcome to Oneonta','https://www.hmdb.org/m.asp?m=156406']],
  conf='', th=None, thn=None, brick='?', stars=2),

N('hokes-bluff-cemetery-al','Hokes Bluff Cemetery and John Wisdom\'s grave','Hokes Bluff','al','burial','standing',33.99395,-85.87655,'site','public','drive','cemeteries','1850 and later',
  'The old burying ground of Hokes Bluff, with about 1,100 marked graves and a hundred or so unmarked, the earliest from 1850. John H. Wisdom lies here. On May 2, 1863 he rode about 67 miles from Gadsden to Rome, Georgia, to warn the town that Union raiders were coming. A Cherokee County marker says he got there a few minutes before midnight. He has been called the Paul Revere of the Confederacy. He died in 1909.',
  'Rows of old headstones and obelisks on open ground under large trees, one of them a white oak thought to be about 150 years old. A green sign reading JOHN WISDOM GRAVE stood by his stone in the pictures filed with the state in 2025. A state marker about his ride stands by Hokes Bluff City Hall, at Alford Bend Road and Gilliland Street.',
  'The grave of a man who rode all evening to beat a column of soldiers to town.',
  '5052 Main Street, Hokes Bluff. The state cemetery register gives public access. Still in use for burials: stay on open ground and leave the stones as they are. Parking was not checked.',
  [['Alabama Historic Cemetery Register (map and file)','https://services2.arcgis.com/XBn0Kai3hQ20FeCo/arcgis/rest/services/Alabama_Cemetery_Register_Map_view/FeatureServer/1/query?objectIds=1190&outFields=Cemetery_N,LOCATION,CITY,Accss,Yr_Old_Brl,Listed_Dat&f=html'],
   ['Historical Marker Database: John Henry Wisdom','https://www.hmdb.org/m.asp?m=41001'],
   ['Historical Marker Database: the Cherokee County marker on the ride','https://www.hmdb.org/m.asp?m=133475'],
   ['ALGenWeb: John Wisdom\'s ride','https://algenweb.org/cherokee/wisdom.htm']],
  conf='', th=None, thn=None, brick='?', stars=2),
]

PIN_NOTES={
 'luther-hotel-palacios-tx':'On the hotel\'s roof.',
 'garner-hotel-oneonta-al':'On the roof at 111 First Avenue East, the tall block in the row.',
 'hokes-bluff-cemetery-al':'In the cemetery, among the graves; which stone is Wisdom\'s was not settled from the air.',
}
