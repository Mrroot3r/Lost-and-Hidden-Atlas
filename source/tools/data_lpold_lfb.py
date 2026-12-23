# The last leftover names from Wikipedia's lists of the oldest buildings in Connecticut, Rhode Island, Vermont, New Hampshire, Maine,
# New York, Pennsylvania and Delaware that no earlier batch had matched. Forty-eight rows; most were on the map already.
from data_b import N
from data_ma import W

def NR(n, t): return ['National Register record: ' + t, 'https://npgallery.nps.gov/AssetDetail/NRIS/' + n]

BATCH={'key':'lpold_lfb','label':'Oldest buildings, the Northeast, the last ones','added':'2026-12-23 05:20'}

PLACES=[
N('edward-sewall-garrison-exeter','Edward Sewall Garrison','Exeter','nhl','house','standing',42.98396,-70.96046,'exact','view','drive','','c. 1676, enlarged c. 1730–1751',
  'A shoemaker built this fort. Edward Sewall, a cordwainer with a grant of land from the town, put up walls of two-inch upright planks, partly lined with three-inch ones, and old accounts say the walls were packed with brick as well for protection. It was a safe house at the edge of the settlement, and it is one of the few in New Hampshire still on its first site. The National Register form dates it 1676; a book on the colonial garrisons says "probably about 1676", and the town\'s survey also hedges.',
  look='It passes for a plain clapboarded farmhouse facing the Park Street Common: four windows wide, an off-center door, a porch at each side. The north part is the garrison, 32 by 22 feet; the south part with its big chimney was added about 1730 to 1751, and the rear wings about 1810 and 1880. The form says gunstock posts and traces of the small first windows survive inside.',
  hook='A plank fort hiding inside an ordinary clapboard house.',
  accn='A private home at 16 Epping Road, not open. Look from the street or the common. Parking was not checked.',
  links=[W('Edward Sewall Garrison'), ['National Register form: Edward Sewall Garrison','https://npgallery.nps.gov/GetAsset/25863821-37f7-496f-b6d2-0e6b9e5cf832'], ['Town of Exeter: Park Street area survey','https://www.exeternh.gov/sites/default/files/fileattachments/heritage_commission/page/59182/final_park_street_area_hd_exeter_survey.pdf'], ['The Colonial Garrisons of New Hampshire, part 3','https://ldsgenealogy.com/NH/books/The-Colonial-garrisons-of-New-Hampshire-part-3.htm']], conf='mixed', brick='?'),

N('amos-chase-house-saco','Deacon Amos Chase House','Saco','mes','house','standing',43.48997,-70.41923,'exact','view','drive','','c. 1743',
  'Two houses make up this one. By the account in Wikipedia, Amos Chase had the second hauled over on logs used as rollers and joined it to the first, because his family had outgrown it. Chase kept the ferry and a tavern near here, was the first deacon of the town\'s church, and lived to be a hundred. The city\'s property record gives 1743; Wikipedia\'s state list calls it the oldest in Saco, which no other page read confirms.',
  look='An old clapboarded house close to Ferry Road. It was restored not long before 2012, Wikipedia says. Interior not checked.',
  hook='Two houses rolled together on logs.',
  accn='A private home at 144 Ferry Road, not open. Look only from the road; no parking was found.',
  links=[W('Amos Chase'), ['City of Saco property record: 144 Ferry Road','https://gis.vgsi.com/sacome/Parcel.aspx?pid=1340'], W('List of the oldest buildings in Maine')], conf='mixed', brick='?'),

N('first-church-in-albany-reformed','First Church in Albany (North Dutch Church)','Albany','alb','worship','standing',42.65351,-73.75058,'exact','open','walk','','1797–1799',
  'The pulpit is more than a century older than the church. It came from the Netherlands in 1656 for a blockhouse church by the river, and is said to be the oldest in the United States. The congregation goes back to 1642, and this is its fourth building: a brick church by Philip Hooker, his first large work, begun in 1797 and dedicated in January 1799. The front took on its Romanesque look in 1858, and the sanctuary was redone from plans by Tiffany Studios in the early 1900s.',
  look='Two matching three-stage towers with clocks, and between them a stone porch of three round arches with "Reformed Dutch Church 1642" cut above. The older walls are brick laid in Flemish bond, the front in plain stretcher bond. The weathervane is a copy; the one of 1656 is kept in the church\'s archives.',
  hook='A Hooker church built round a pulpit from 1656.',
  accn='First Church in Albany, 110 North Pearl Street at Orange Street. An active congregation; its page gives the worship time. It has run public tours on some first Fridays (one was announced for July 2024), entered from the parish house on Sheridan Avenue, with pay parking there. Ask the church before planning on seeing the inside.',
  links=[W('First Church in Albany'), NR('74001214','First Reformed Church'), ['Reformed Worship: The First Church in Albany','https://reformedworship.org/resource/first-church-albany'], ['First Church in Albany','http://www.firstchurchinalbany.org/'], ['WAMC: First Friday, First Church tours','https://www.wamc.org/community-calendar/event/going-dutch-experiences-through-the-capital-region-first-friday-first-church-tours-20-06-2024-15-19-59']],
  was='lm-first-church-in-albany-hooker', brick='yes', arch='Philip Hooker', archw='The National Register record names Philip Hooker as architect',
  hours='Sunday worship 10 a.m., held as a drive-in service in the church lot, or in the James Chapel in bad weather'),

N('wayside-cottage-scarsdale','Wayside Cottage','Scarsdale','midh','house','standing',40.99229,-73.79405,'exact','view','drive','','c. 1715–1720, enlarged 1828',
  'Soldiers of both sides drank here in the Revolution, when it was a drovers\' tavern on the Post Road, and the tablet of 1927 calls it "the scene of repeated attacks by British soldiers". Edmund Tompkins built the first part; the pages that tell its story say 1715, 1717 or 1720, and a sign by the road says 1729. It has also been a post office and, from 1928 to 1951, the town library.',
  look='Three houses in a row. The low south end, a story and a half on fieldstone with a porch on square piers, is the old one; the taller clapboarded middle is of 1828, and the last part, once the caretaker\'s, is late 1800s. The roof, frame and siding have been repaired in recent years. Interior not checked.',
  hook='A Revolutionary tavern that spent 23 years as the town library.',
  accn='1039 Post Road. The Village of Scarsdale owns it, given by Emily Butler in 1919, and the Junior League of Central Westchester looks after it under a lease to 2028. The League gives tours to schoolchildren and local groups and has held holiday open houses; no regular hours were found. Parking was not checked.',
  links=[W('Wayside Cottage'), ['Junior League of Central Westchester: Wayside Cottage','https://www.jlcentralwestchester.org/?p=3193'], ['Historical Marker Database: Scarsdale','https://www.hmdb.org/m.asp?m=42524'], ['Wayside Cottage restoration work','https://www.jhpokorny.com/projects/wayside']], conf='mixed', brick='?'),

N('king-of-prussia-inn','King of Prussia Inn','King of Prussia','pae','hotel','standing',40.08434,-75.38284,'exact','view','drive','','1769, with later additions; moved 2000',
  'For almost fifty years this tavern stood empty on an island in a highway, with the lanes of Route 202 running past on either side. The state had bought it in 1952 to clear the road, and preservationists talked it into going round. In August 2000 the whole stone building, given as 510 to 580 tons, was rolled half a mile to this street in three days. The Rees family farmed here from 1719, but the Park Service says their small wooden house was later pulled down: what stands is the tavern built on to it in stone in 1769, and a second stone part added after.',
  look='A long stone tavern of two and a half stories with a two-story veranda across the front, on a new site beside an office road. Wikipedia tells it differently and has the cottage of 1719 turned into the inn. George Washington visited in November 1777.',
  hook='The inn that named a town, marooned in a highway and then rolled away.',
  accn='101 Bill Smith Boulevard. It holds the offices of the Montgomery County Chamber of Commerce; the King of Prussia Historical Society says to call the Chamber to arrange to see inside. The aerial shows a small parking lot beside it.',
  links=[W('King of Prussia Inn'), ['National Park Service: At a Crossroads, the King of Prussia Inn','https://home.nps.gov/articles/at-a-crossroads_teaching-with-historic-places.htm'], ['King of Prussia Historical Society: the move of the inn','https://www.kophistory.org/?p=4780'], ['King of Prussia Historical Society: seeing the inn','https://www.kophistory.org/?p=1238'], NR('75001656','King of Prussia Inn')], conf='mixed', brick='?'),

N('william-penn-guest-house-new-castle','William Penn Guest House','New Castle','de','house','standing',39.65940,-75.56382,'exact','view','walk','','late 1600s; front 1850s–1860s',
  'William Penn probably never slept here. The story that he lodged in the house when he landed in 1682 seems to be fairly recent, says a study of the town\'s deeds, which found no record of it and showed that the supposed host never owned the place. The house itself may be just as old as the tale needs: the deeds put its oldest part on the lot by 1685 and perhaps as early as 1670, while Wikipedia\'s state list says about 1720.',
  look='A narrow town house whose front gives nothing away. The brick front gable and third story are a remodeling, probably of the 1850s or 1860s; the old two-story house is behind it, and the small rear wing still had very old window frames when the study was made. The first-floor fireplaces were taken out in the 1900s.',
  hook='A house famous for a guest it probably never had.',
  accn='206 Delaware Street, across from the Court House and the Green. Privately owned; the online street map shows a cafe in it, whose hours were not checked. Look from the sidewalk.',
  links=[['New Castle house histories (Eckman): 206 Delaware Street','https://www.nc-chap.org/eckman/pdfs/21_206DelawarePenn.pdf'], ['SAH Archipedia: New Castle','https://sah-archipedia.org/node/3770'], W('List of the oldest buildings in Delaware')], conf='mixed', brick='?'),
]

PIN_NOTES={
'edward-sewall-garrison-exeter':'Placed on the roof at 16 Epping Road, matched by its address point; on the aerial it is the angled gray roof set back from the road.',
'amos-chase-house-saco':'On the brown-roofed L-shaped house at the address point for 144 Ferry Road, close to the road.',
'first-church-in-albany-reformed':'The middle of the church roof, behind the two towers on North Pearl Street, seen on the aerial.',
'wayside-cottage-scarsdale':'On the long roof among trees at the address point for 1039 Post Road.',
'king-of-prussia-inn':'The outline named King of Prussia Inn in OpenStreetMap, moved onto the roof beside its small parking lot on the aerial.',
'william-penn-guest-house-new-castle':'The outline numbered 206 Delaware Street in OpenStreetMap and its address point; on the aerial it is one of a tight row, so the roof was matched by number, not by its looks.',
}
