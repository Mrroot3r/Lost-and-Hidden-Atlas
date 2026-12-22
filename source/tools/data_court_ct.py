# County courthouses of Connecticut the Atlas did not yet have.
# Read from Wikipedia, the National Register records and forms, the Tolland Historical Society, Historic Buildings of Connecticut and the Historical Marker Database.
from data_b import N
from data_ma import W

def NR(n): return ['National Register record', 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]
def F(g): return ['National Register form', 'https://npgallery.nps.gov/GetAsset/' + g]
def CC(n): return ['courthouses.co: the county\'s courthouses', 'https://courthouses.co/?p=' + n]

BATCH={'key':'court_ct','label':'County courthouses, Connecticut','added':'2026-12-22 15:33'}

PLACES=[
N('new-london-county-courthouse-new-london','New London County Courthouse','New London','cte','gov','standing',41.35521,-72.09986,'exact','view','drive','','1784–1786',
  'New London\'s earlier courthouse burned with much of the town in Benedict Arnold\'s raid of 1781. This wooden one was begun in 1784, the work of Isaac Fitch, a builder from Lebanon; Wikipedia has it built by 1786, while a marker outside says it was not fully finished until 1814. It has also been the town hall, a yellow fever hospital in the 1790s and a Civil War recruiting office, and it is the oldest courthouse in Connecticut, still in use. It was moved back from the street in 1839.',
  look='A big clapboard building facing down State Street, seven windows wide, with a gambrel roof and an eight-sided cupola. The wooden corner blocks are scored to look like stone, and there is a three-part Palladian window over the door. The parts behind and beside it were added in 1909 and 1982. Interior not checked.',
  hook='A wooden courthouse of 1784 that has also been a yellow fever hospital.',
  accn='A working state courthouse at 70 Huntington Street, at the head of State Street. Seen from the street; visiting hours were not checked.',
  links=[W('New London County Courthouse'), NR('70000705'), ['Historic Buildings of Connecticut: New London Courthouse','https://historicbuildingsct.com/?p=1574'],
         ['Historical Marker Database: the marker at the courthouse','https://www.hmdb.org/m.asp?m=268015']],
  conf='mixed', brick='no', bcol='none', arch='Isaac Fitch', archw='Historic Buildings of Connecticut and the marker at the courthouse'),

N('old-tolland-county-courthouse-tolland','Old Tolland County Courthouse','Tolland','cte','gov','standing',41.87165,-72.36951,'exact','open','drive','','1822',
  'Built in 1822 to replace a courthouse of 1785, when Tolland was the county seat. The courts left for Rockville about 1890, and the ground floor was the town library from 1899 to 1985. In 1930 the building was sold for $1 to Samuel Simpson, who gave it straight to the library association. The Tolland Historical Society has had it since 2001 and has put the courtroom back to its 19th-century look.',
  look='A clapboard building on the green, with corner pilasters, a pediment, a Palladian window and a two-part tower ending in a round cupola. Upstairs is the restored courtroom with its curved ceiling, judge\'s bench and railings, and exhibits on the courts and the jail. A French-Canadian genealogy library is on the ground floor.',
  hook='A small-town courtroom of 1822, put back the way it was.',
  accn='A museum of the Tolland Historical Society, 53 Tolland Green. The hours are from the society\'s calendar page, which says it closes on the July 4 and Labor Day weekends; its page on the courthouse gives 1 to 4 p.m. until Columbus Day instead, so call or check first.',
  links=[W('Tolland County Courthouse'), NR('09000084'), ['Tolland Historical Society: the Old Court House','https://tollandhistorical.org/?p=127'],
         ['Tolland Historical Society: calendar and hours','https://tollandhistorical.org/calendar/']],
  conf=None, brick='no', bcol='none', hours='Sunday noon to 3 p.m., Memorial Day through September; all year by appointment',
  arch='Harry Coggswell; Abner Davidson', archw='National Register record, which lists both names'),
]

PIN_NOTES={
 'new-london-county-courthouse-new-london':'OpenStreetMap has the street address; the aerial shows the gambrel-roofed front building with its cupola, facing the head of State Street.',
 'old-tolland-county-courthouse-tolland':'OpenStreetMap has the street address; the aerial shows a gabled building with a small white tower over its front at that point, on the west side of the green.',
}
