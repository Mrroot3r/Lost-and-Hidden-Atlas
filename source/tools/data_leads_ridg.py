# December 26, 2026: the leads job, six from the queue. Two places came of them (Louisville, Kentucky, and Talladega, Alabama).
# Sources read: the Wikipedia article and the 1972 National Register form for St. James-Belgravia; the Alabama Historical
# Commission's register record and application file (a scan, read as pictures) for the Bemiston district.
from data_b import N
from data_ma import W
BATCH={'key':'leads_ridg','label':'Leads: Louisville and Talladega','added':'2026-12-26 18:00'}

BEM='https://services2.arcgis.com/XBn0Kai3hQ20FeCo/arcgis/rest/services/Alabama_Register___Polygons/FeatureServer/4/109'

PLACES=[
N('st-james-belgravia-courts-louisville','St. James and Belgravia Courts','Louisville','ky','town','standing',38.22802,-85.76326,'site','view','walk','','1891–1915',
  'Two courts of grand houses in Old Louisville, laid out where the Southern Exposition of 1883 to 1887 had stood. The exposition buildings were razed, William H. Slaughter began buying the land in 1889, and most of the houses went up from the early 1890s to about 1905. The district was listed on the National Register in 1972.',
  'St. James Court has a long green down the middle with a fountain and a narrow street on each side. Belgravia Court is for walking only: two sidewalks either side of a shared lawn. The houses run from a limestone mansion with towers to brick and stucco houses with stone and terra cotta trim, rows with turrets, and early apartment buildings. The corner house called the Pink Palace was built in 1891 as a club for the residents.',
  'A whole court you can only reach on foot, on the ground where a world fair stood.',
  'The houses are private homes: look from the streets and walks. The Conrad-Caldwell House on St. James Court is a museum with its own place here. An art show fills the courts on the first weekend of October. Parking was not checked.',
  [W('St. James–Belgravia Historic District'),['National Register form, 1972','https://npgallery.nps.gov/GetAsset/0f319619-1e40-44e4-9013-7b1f2107fa96'],['National Register record 72000538','https://npgallery.nps.gov/AssetDetail/NRIS/72000538']],
  brick='?',stars=3),
N('alexander-white-house-bemiston-al','Alexander White house','Talladega','al','house','standing',33.40696,-86.12999,'exact','view','drive','','1832',
  'A two-story wooden house at Bemiston, dated 1832 in the state register file, which says Alexander White, later a congressman, built it. The same file gives his birth as 1816, so he would have been about 16: the date or the builder may be wrong. The Bemis Bros. Bag Company bought the place in 1928, used it for farm workers, then remodeled it for its plant engineer. It was sold into private hands in the 1980s.',
  'The file\'s pictures show white weatherboards, two stories of porches, a long rear wing and tall brick chimneys, and inside a plain open staircase and a wide old fireplace. A cabin for enslaved people behind the house has since been removed. How it looks today was not checked.',
  'A house from 1832 that a cotton mill company took over for its plant engineer.',
  'A private home at 201 Frank Street. Look from the road only; do not go onto the grounds. The house stands well back from the street. Parking was not checked.',
  [['Alabama Historical Commission, state register application file for the Bemiston district (scan)',BEM+'/attachments/258'],['Alabama Historical Commission, state register record','https://services2.arcgis.com/XBn0Kai3hQ20FeCo/arcgis/rest/services/Alabama_Register___Polygons/FeatureServer/4/109?f=pjson']],
  conf='mixed',brick='?',stars=2,apart='bemiston-mill-village-talladega-al: a house of 1832 a mile west of the middle of the mill village of 1927'),
]
PIN_NOTES={
 'st-james-belgravia-courts-louisville':'The fountain in St. James Court, as seen on a bare-tree aerial picture. The point Wikipedia gives for the district is in Central Park, just north of the courts.',
 'alexander-white-house-bemiston-al':'The address point for 201 Frank Street, the address in the state register file. A satellite picture shows a house with wings there.',
}
