# Historic mansions, Illinois: the rows of Wikipedia's list of historic mansions in the United States that the Atlas lacked and
# that still stand. Four in Chicago (Kimball, Marshall Field Jr., Nickerson, McGill) and the Hegeler Carus Mansion in La Salle.
# Read from Wikipedia, the National Register records, SAH Archipedia, the City of Chicago's landmark report, the Glessner House
# walking brochure, the Historical Marker Database, Chicago Magazine, YoChicago, Preservation Chicago, and the pages of the
# Driehaus Museum and the Hegeler Carus Foundation.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpman_illi','label':'Historic mansions, Illinois','added':'2026-12-22 16:52'}

PLACES=[
N('hegeler-carus-mansion-la-salle','Hegeler Carus Mansion','La Salle','il','mansion','standing',41.33592,-89.08716,'exact','open','drive','','1874–1876',
  'W. W. Boyington, architect of the Chicago Water Tower, designed this 57-room house for the zinc maker Edward C. Hegeler. In 1887 Hegeler started the Open Court Publishing Company on its ground level, and his son-in-law Paul Carus edited philosophy and religion there; the Zen scholar D. T. Suzuki spent eleven years in La Salle working with him. The family stayed until Alwin Carus, its last resident, died in 2004. A foundation runs it, and it is a National Historic Landmark.',
  look='A tall Second Empire house on seven levels: brick coated with cement, on a limestone foundation. Because one family kept it so long, much of the first decoration and furniture is still in place, with August Fiedler\'s patterned wood floors and hand-painted ceilings, different in each public room. The basement gymnasium, with its apparatus, is a rare survivor of its kind. The Julius W. Hegeler house across the street belongs to the foundation too and is being restored.',
  hook='A zinc baron\'s house with its 1870s gym still in the basement.',
  accn='Hegeler Carus Foundation, 1307 Seventh Street; telephone 815-712-4180. Visits are by guided tour booked ahead on its site, $18 for adults when read, ten people at most, no strollers. Days and hours from the foundation\'s front page; its calendar gives the actual tour dates, so check before you drive. Street parking.',
  links=[W('Hegeler Carus Mansion'),NR('95000989','Hegeler-Carus Mansion'),['Hegeler Carus Mansion','https://hegelercarus.org/'],['Hegeler Carus Mansion: general tour','https://hegelercarus.org/events/general-tour'],['SAH Archipedia: Hegeler Carus Mansion','https://sah-archipedia.org/node/12914']],
  conf=None, brick='no', hours='Thursday to Saturday 10 a.m. to 3 p.m., by booked guided tour',
  arch='William W. Boyington; August Fiedler', archw='SAH Archipedia: William W. Boyington designed the house and August Fiedler the interiors; the National Register record names both'),

N('william-w-kimball-house-chicago','William W. Kimball House','Chicago','il','mansion','standing',41.85777,-87.62046,'exact','view','walk','','1890–1892',
  'The piano and organ maker William Wallace Kimball reportedly spent $1 million on this house by Solon S. Beman, the architect of Pullman. It is one of the last of the great houses of Prairie Avenue, once Chicago\'s richest street, and stands across from the Glessner House. It was offices for more than 75 years, those of the United States Soccer Federation from 1991, and was sold in August 2023 with the house next door to owners who said they would make both private homes again.',
  look='A French château in Bedford limestone under a steep slate roof, bristling with turrets of different shapes, with a bow window topped by an ornamented gable facing Prairie Avenue. Next door at 1811 is the brown sandstone Coleman house of 1886. Inside, as described at the sale, are carved wood, onyx walls and leaded glass; not open to see.',
  hook='A piano maker\'s château on what was Chicago\'s richest street.',
  accn='A private house, not open; 1801 South Prairie Avenue at 18th Street. Look from the sidewalk. The Glessner House across the street gives tours. Work may be going on: the owners planned a restoration.',
  links=[W('William W. Kimball House'),NR('71000291','Kimball, William W., House'),['Preservation Chicago: Prairie Avenue mansions to return to private homes','https://www.preservationchicago.org/win-after-75-years-prairie-avenue-mansions-to-return-to-private-homes/'],['Historical Marker Database: A Heritage Preserved','https://www.hmdb.org/m.asp?m=308723']],
  conf=None, brick='no', bcol='none', arch='Solon Spencer Beman', archw='Wikipedia and the National Register record: designed by Solon S. Beman'),

N('marshall-field-jr-house-chicago','Marshall Field Jr. House','Chicago','il','mansion','standing',41.85611,-87.62024,'exact','view','walk','','1884; enlarged 1902',
  'Marshall Field, the department store owner, bought this house beside his own in 1890 as a wedding gift for his son. Solon S. Beman had designed it in 1884, by the Glessner House\'s walking brochure and Chicago Magazine; the marker on Prairie Avenue dates it 1867. D. H. Burnham and Company enlarged it in 1902 to about 30,000 square feet. The son died in it in November 1905. From 1909 it was the Gatlin Institute, for treating addiction, and it then stood mostly empty for decades until it was made into six condominiums, first lived in in 2008. The elder Field\'s house next door is gone.',
  look='A large house of red brick and red sandstone, much deeper than its front suggests because of the 1902 addition behind. The copper cornice is a copy made in the restoration. Thirteen of the old fireplaces were kept inside.',
  hook='A wedding present from Marshall Field, now six condos.',
  accn='Six private homes, not open; 1919 South Prairie Avenue. Look from the sidewalk. The Prairie Avenue markers are along the fence of Chicago Women\'s Park, to the north.',
  links=[W('Prairie Avenue'),['Glessner House: Prairie Avenue brochure','https://www.glessnerhouse.org/s/Prairie-Avenue-brochure-updated-2022.pdf'],['Historical Marker Database: A Heritage Preserved','https://www.hmdb.org/m.asp?m=308723'],['Chicago Magazine: Marshall Field Jr. mansion','https://www.chicagomag.com/?p=3804'],['YoChicago: Marshall Field Jr. Mansion','https://yochicago.com/?p=903']],
  conf='mixed', brick='yes', bcol='red', arch='Solon Spencer Beman; D. H. Burnham and Company', archw='Glessner House\'s Prairie Avenue brochure: 1884, Solon S. Beman, architect; enlarged in 1902, D.H. Burnham & Co., architect'),

N('samuel-m-nickerson-house-chicago','Samuel M. Nickerson House (Driehaus Museum)','Chicago','il','mansion','standing',41.89435,-87.62652,'exact','open','walk','','1879–1883',
  'Samuel Nickerson, a founder of the First National Bank of Chicago, spent $450,000 on this house, said to be the largest and most lavish in the city when it was finished. With the Great Fire of 1871 fresh in mind, Edward J. Burling gave it brick inner walls carried up to the roof and floors on brick arches and iron beams. In 1916 a group of Chicagoans bought it for the American College of Surgeons, an early rescue of an old building. Richard Driehaus bought it in 2003 and made it a museum.',
  look='The outside is plain and severe in limestone and Ohio sandstone. The inside is not: seventeen kinds of marble, which earned it the name Marble Palace, with onyx, alabaster, carved and inlaid wood, tiles and mosaics, nearly all original. Next door is the Murphy Memorial, the surgeons\' classical auditorium, where visitors now come in.',
  hook='A fireproof Marble Palace with seventeen marbles inside.',
  accn='The Driehaus Museum. The house is 40 East Erie Street, but the entrance is at 50 East Erie, up the grand stairs of the Murphy Memorial. Adults $23 when read, 12 and under free, and pay what you wish on Wednesdays from 4 to 7 p.m. No parking of its own; it validates at 50 East Ohio Street. It shuts January 6 to 15 for cleaning. Hours from the museum\'s own page; last entry an hour before closing.',
  links=[W('Nickerson House'),NR('76000700','Nickerson, Samuel, House'),['Driehaus Museum: plan your visit','https://driehausmuseum.org/visit/plan-your-visit']],
  conf=None, brick='no', bcol='none', hours='Wednesday 11 a.m. to 7 p.m., Thursday to Sunday 11 a.m. to 5 p.m.; closed January 6 to 15',
  arch='Burling and Whitehouse', archw='Wikipedia and the National Register record: Edward J. Burling of Burling and Whitehouse'),

N('mcgill-house-chicago','Dr. John A. McGill House','Chicago','il','mansion','standing',41.80483,-87.60486,'exact','view','drive','','1890–1891',
  'Henry Ives Cobb designed this château in Kenwood for John A. McGill, a physician and businessman. Work began in 1890 and it was built by 1891. In 1928 it became the Carrie McGill Memorial YWCA, and Berlin and Swern added a plainer three-story wing across the back. It is a Chicago Landmark, and has since been divided into 34 condominiums.',
  look='Smooth gray Bedford limestone in the manner of a French Renaissance château, with copper finials and two round towers on the boulevard side. The city\'s landmark report says it looks much as it did when new, apart from changed windows and doors and a carriage porch closed in on the north side. The wing of 1928, also limestone, is set back behind.',
  hook='A gray limestone château that spent decades as a YWCA.',
  accn='Private apartments, not open; 4938 South Drexel Boulevard. Look from the sidewalk or from the park strip down the middle of the boulevard. Street parking.',
  links=[['City of Chicago landmark report: McGill House','https://www.chicago.gov/dam/city/depts/zlup/Historic_Preservation/Publications/McGill_House.pdf'],W('List of historic mansions in the United States')],
  conf=None, brick='no', bcol='none', arch='Henry Ives Cobb', archw='City of Chicago landmark report: Henry Ives Cobb; the 1928 wing by Berlin and Swern'),
]

PIN_NOTES={
 'hegeler-carus-mansion-la-salle':'OpenStreetMap building named Hegeler Carus Mansion, checked on the aerial.',
 'william-w-kimball-house-chicago':'OpenStreetMap building named William W Kimball House, moved a few meters onto its roof on the aerial.',
 'marshall-field-jr-house-chicago':'OpenStreetMap building named Marshall Field Jr. Mansion, checked on the aerial.',
 'samuel-m-nickerson-house-chicago':'OpenStreetMap building named Nickerson House, checked on the aerial.',
 'mcgill-house-chicago':'Address point for 4938 South Drexel Boulevard; the aerial shows it on the main house, with its two round front towers, not on the rear wing where OpenStreetMap has it.',
}
