# December 23, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Two places added: the Humphreys County Courthouse at Belzoni, Mississippi (from its 2014 National Register
# form), and the round corn crib of the Fairview Farm near Mooreton, North Dakota (Dale J. Travis's round barn list).
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_fqss','label':'Leads settled: the Belzoni courthouse and a round corn crib','added':'2026-12-23 07:56'}

PLACES=[
N('humphreys-county-courthouse-belzoni','Humphreys County Courthouse','Belzoni','ms','gov','standing',33.17559,-90.48799,'exact','view','drive','','1921–1922',
  'Humphreys County was carved out of five neighbouring counties in 1918, and Belzoni became its seat. Jackson architects Kramer & Lindsley drew the courthouse and a jail together; the plans were accepted in February 1921 and brickwork on the courthouse began that June. In October 1921 the concrete floor of the courtroom balcony fell fifty feet while four workmen were on it, all of them hurt, but building went on, and the courthouse was dedicated with speeches, a barbecue and a baseball game on August 3, 1922. It has housed the county government ever since.',
  'A three-storey Beaux Arts building of reinforced concrete faced in yellow brick, with a limestone water table and cast-stone trim, on the south edge of downtown by the Yazoo River. Eight fluted Doric columns carry a porch across the north front on Castleman Street, the frieze above reads "HVMPHREYS COVNTY COVRT HOVSE", and eagles with spread wings top the brick panels either side. Inside, the two-storey courtroom has a balcony, which the form says was built for Black spectators. Interior not otherwise checked.',
  'A Delta courthouse whose courtroom balcony fell fifty feet while it was being built.',
  'Owned by Humphreys County and still its courthouse (National Register form, 2014). Look from Castleman Street; a parking lot lies on the east side, between the courthouse and the First Methodist Church. Office hours not checked.',
  [L('National Register form (2014), Humphreys County Courthouse','https://npgallery.nps.gov/GetAsset/77306c1c-b60d-405f-8672-fa89a34235a3'),
   L('National Register record 13001082','https://npgallery.nps.gov/AssetDetail/NRIS/13001082')],
  conf=None, th=None, thn=None, brick='no', bcol='buff', hours='',
  arch='Kramer & Lindsley', builder='J. V. Burkes; R. T. Burkes',
  archw='National Register form (2014): "Kramer & Lindsley, architect"; "Burkes, J.V. and R.T., contractors"',
  stone='HVMPHREYS COVNTY COVRT HOVSE',
  stonew='Quoted in the National Register form (2014) as the inscription on the frieze of the north front'),
N('fairview-farm-round-corn-crib-mooreton','Fairview Farm Round Corn Crib','Mooreton','nd','landmark','standing',46.22756,-96.81338,'exact','view','drive','','1915',
  'A true round corn crib of 1915 on the Fairview Farm in Mooreton Township, the Red River Valley bonanza farm the Adams family began in 1881. Dale J. Travis, who catalogues round barns and cribs, recorded it in June 2008 with wood-shingle walls and roof, a dormer on the west side and a small louvered cupola.',
  'A round wooden crib with a shingled conical roof and cupola, in the farmyard north of the section road. On the satellite picture its round roof shows beside a row of steel grain bins. Seen from the road only.',
  '',
  'Private farmland. From I-29 exit 23 the list gives the way as east past Mooreton, then south on 170th Avenue SE. Look from the public section road south of the farmyard, a little over 200 m away; do not go into the yard.',
  [L('Dale J. Travis, round barns of North Dakota (ND-39-01)','https://www.dalejtravis.com/rblist/rbnd.htm')],
  conf=None, th=None, thn=None, brick='no', bcol='none', hours='',
  apart='adams-fairview-bonanza-farm-wahpeton: the Register listing is the house and barns south of the section road; the crib stands in the yard north of it, about 400 m away'),
]

PIN_NOTES={
 'humphreys-county-courthouse-belzoni':'Address lookup of 102 Castleman Street (the Register record\'s address); on the satellite picture it falls on the large flat-roofed building on the north bank of the Yazoo River.',
 'fairview-farm-round-corn-crib-mooreton':'Dale J. Travis\'s position (N46 13.650 W96 48.800), moved 7 m onto the round roof the satellite picture shows in the farmyard.',
}
