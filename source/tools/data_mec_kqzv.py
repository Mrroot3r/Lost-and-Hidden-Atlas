# December 1, 2026: Kennebec County, Maine (a first scatter across the county: Augusta, Gardiner, Winslow, Vassalboro,
# China, Vienna, Readfield, Monmouth and Winthrop). Facts come from the linked sources, opened in this session: the
# National Register records and forms (tools/form.py), Wikipedia read as raw text, the Maine Bureau of Parks and Lands
# page for Fort Halifax, the Old Fort Western site, and the Theater at Monmouth's page on Cumston Hall.
from data_b import N
from data_ma import W

BATCH={'key':'mec_kqzv','label':'Kennebec County, Maine: forts, meeting houses, a mill, an arsenal and an opera hall','added':'2026-12-01 07:28'}

def NR(n, label): return [label + ' (National Register record)', 'https://npgallery.nps.gov/AssetDetail/NRIS/%s' % n]

PLACES=[
N('old-fort-western-augusta','Old Fort Western','Augusta','mec','fort','standing',44.31599,-69.77106,'site','open','drive','forts','1754–',
  'A fortified trading post put up in 1754 by the Kennebec Proprietors, a Boston land company, at the head of navigation on the Kennebec River. Its main house is the only original part of the fort left, and it is described as the oldest surviving wooden fort in America. The post was never attacked. Benedict Arnold\'s column stopped here in 1775 on the way to Quebec. The house later became a tenement; descendants of its first owner bought it back in 1919, restored it in 1920 and built two new blockhouses and a stockade (the stockade was rebuilt in 1960). The city of Augusta owns it. It is a National Historic Landmark.',
  'The two-storey 1754 house, 100 by 32 feet, shown as a trading post, with a log stockade and two blockhouses that are 20th-century replacements. Costumed guides lead the tours. Interior furnishings not checked.',
  'The oldest surviving wooden fort in America, on the Kennebec.',
  'A city-run museum on the river at Bowman Street. Open in a summer season: the museum\'s own page listed the 2025 season (opening day May 24, last tour of the day at 3:30 pm) and said tickets for the 2027 season were not yet on sale, so check before going. Fees and parking not checked.',
  [W('Fort Western'), ['Old Fort Western (museum site)','https://www.oldfortwestern.org'], NR('69000009','Fort Western')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours='Summer season (Memorial Day weekend to Columbus Day in recent years); 2025 days were Fri–Mon in June and daily July–August, 10–4, last tour 3:30; 2027 season not yet posted',
  arch='Gershom Flagg', archw='The Park Service record lists Gershom Flagg as the architect.'),

N('fort-halifax-blockhouse-winslow','Fort Halifax blockhouse','Winslow','mec','fort','standing',44.5396,-69.6297,'area','public','walk','forts','1754–',
  'The only part left of a fort that Massachusetts built in 1754 to 1756 where the Sebasticook River joins the Kennebec, to block the river route the French and their Native allies could use against the settlements. The fort was given up in 1766. The blockhouse is called the oldest in the United States. In April 1987 flood water took it apart completely; crews picked the logs out of the river for miles downstream and put it back together the next year. It is a National Historic Landmark and a state historic site.',
  'A two-storey log blockhouse with an overhanging upper floor, on a grassy point by the river. Interior and tour times not checked.',
  'A 1754 log blockhouse that a flood took apart and the state put back together.',
  'Fort Halifax State Historic Site, run by the Maine Bureau of Parks and Lands (the state owns and runs it): its page says open all year, 9 am to sunset daily unless a sign at the gate says otherwise, fee charged. It stands on US 201 in Winslow. Parking not checked.',
  [W('Fort Halifax (Maine)'), ['Maine Bureau of Parks and Lands: Fort Halifax','https://www.maine.gov/forthalifax'], ['Maine Bureau of Parks and Lands: Fort Halifax history','https://maine.gov/dacf/parks/discover_history_explore_nature/history/fort_halifax/index.shtml']],
  conf='', th=None, thn=None, brick='no', bcol='none', hours=''),

N('kennebec-arsenal-augusta','Kennebec Arsenal','Augusta','mec','fort','standing',44.30833,-69.76944,'site','view','drive','forts','1828–1901',
  'A U.S. Army arsenal built from 1828 on the east bank of the Kennebec, mostly of granite, when a border quarrel with New Brunswick made Maine seem exposed. The officers\' and commandant\'s quarters were given Greek Revival fronts between 1832 and 1838. General Winfield Scott used it in 1838 while he talked the border crisis down. It made weapons for the Mexican and Civil wars, was closed in 1901 and went to the state, whose Maine State Hospital used the granite buildings for many years. The hospital closed in 2004 and the site was sold in 2007 to a developer; the redevelopment stalled, vandals broke windows, and the state went to court over its neglect in 2013. It is a National Historic Landmark District. Who owns it and what state it is in now was not checked.',
  'A group of granite buildings with slate roofs, a granite and iron perimeter fence and a small brick storage building, on Arsenal Street. Seen from the street only.',
  'A granite arsenal built in 1828 for a border war that never came.',
  'Private or state-controlled ground that has been fenced and unsafe; look from Arsenal Street only. Ownership today and any public events were not checked.',
  [W('Kennebec Arsenal'), NR('70000046','Kennebec Arsenal')],
  conf='mixed', th=None, thn=None, brick='?', hours=''),

N('pond-meeting-house-china','Pond Meeting House','China','mec','worship','standing',44.43667,-69.52806,'site','view','drive','','1807–',
  'A plain Quaker meeting house built in 1807, one of the oldest buildings in China. Rufus Jones, the Quaker writer who grew up in South China, worshipped here as a boy until the South China Meeting House was built nearer his home. When Friends Camp was founded in 1953 this was its only building, used for meals, sleeping and worship; it is now the camp\'s arts building.',
  'A one-and-a-half-storey clapboarded building with a small cross-gabled porch. The pews and the shutters that divided the room have been taken out, and part of the room is walled off as a kitchen.',
  'The 1807 Quaker meeting house that is now a summer camp\'s arts building.',
  'On the grounds of Friends Camp, run by New England Yearly Meeting of Friends, on the east side of US 202 about 3 miles north of South China village. View it from the road; ask the camp before going onto the grounds. Parking not checked.',
  [W('Pond Meeting House'), NR('83000458','Pond Meeting House')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours=''),

N('oak-grove-chapel-vassalboro','Oak Grove Chapel (River Meetinghouse)','Vassalboro','mec','worship','standing',44.4675,-69.675,'site','view','drive','','1786–1895',
  'The first religious building in Vassalboro, built in 1786 as the meeting house of the Quakers who had come from Nantucket in the 1770s. It became the site of regional quarterly meetings. In 1895 it was deeded to the Oak Grove School, which the Quakers had founded, and rebuilt in the Shingle style to a design by William H. Douglas, with money from Sophia D. Bailey; it served as the school\'s chapel. The school merged with Coburn Classical Institute in 1970 and closed in 1989.',
  'A one-storey T-shaped wooden building covered in shingles, with round arches over the door and porch and a square tower with an open belvedere. Interior not checked.',
  'A 1786 Quaker meeting house wrapped in 1895 shingle-style dress.',
  'At the corner of US 201 and Oak Grove Road, across the road from the Maine Criminal Justice Academy. View from the road; whether it is open was not checked.',
  [W('River Meetinghouse'), NR('77000073','River Meetinghouse')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours='',
  arch='William H. Douglas', archw='Wikipedia, from the National Register nomination: the 1895 alteration was designed by William H. Douglas and paid for by Sophia D. Bailey.'),

N('vienna-town-house','Vienna Town House','Vienna','mec','civic','standing',44.54005,-70.00034,'site','view','drive','','1854–1855',
  'A town meeting hall given to Vienna in 1854 to 1855 by Joseph Whittier, a Vienna native who lived in Boston, and still used for town business. It is a rare well-dressed small-town hall, between Greek Revival and Italianate. Its architect is not known; Wikipedia suggests a Boston architect because of the donor.',
  'One storey, clapboarded, on a granite foundation, with paired brackets under the eaves and two round-arched doors either side of a window; a marble panel in the gable honours the donor. Interior not checked.',
  'A village hall given by a native son who made good in Boston.',
  'Town-owned. It stands on Town House Road (Route 41), northwest of the village. View from the road; open when the town uses it. Parking not checked.',
  [W('Vienna Town House'), NR('82000424','Vienna Town House')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours=''),

N('readfield-union-meeting-house','Readfield Union Meeting House','Readfield','mec','worship','standing',44.38944,-69.96694,'site','view','drive','','1828–',
  'A brick meeting house built in 1828 for several denominations together, the National Register form calls it a distinctive Federal-style country church; its supporters call it Maine\'s second oldest brick church. It was remodelled in 1866 to 1868 by Hubbard Lovejoy, a central Maine builder, and the sanctuary walls and ceiling carry painted trompe-l\'oeil work that is said to be by Charles J. Schumacher of Portland. A local group is raising money to restore it and uses it for community events.',
  'A brick building with a framed clock tower on the front, topped by an octagonal belfry with Doric pilasters and a bell-shaped roof; tall round-arched windows, some stained glass, down the sides. Inside, the painted walls and ceiling. Whether the interior can be visited was not checked.',
  'A brick Federal meeting house with a painted ceiling, being restored.',
  'In Readfield village on Church Road, a short way north of Route 41. Run by a community group (unionmeetinghouse.org), which lists events and not regular hours; ask before expecting the door open. Parking not checked.',
  [W('Readfield Union Meeting House'), ['Readfield Union Meeting House','https://www.unionmeetinghouse.org'], NR('82000756','Readfield Union Meeting House')],
  conf='', th=None, thn=None, brick='?', hours=''),

N('cumston-hall-monmouth','Cumston Hall','Monmouth','mec','civic','standing',44.24111,-70.03444,'site','open','drive','','1899–1900',
  'A gift to the town of Monmouth from Dr. Charles M. Cumston, a former Boston headmaster, who hired Harry Cochrane, a Monmouth-schooled painter and musician, to design it. It holds an opera hall, a library, a caucus room and town offices under one roof, and was the first building in town with electric light and indoor plumbing. It was built in about a year for $20,000. The Theater at Monmouth, a Shakespeare company, plays in the hall. The sources differ on dates: the theatre says Cumston gave the money in 1899, Wikipedia says it was finished in 1900, and the Register listing date is given as 1973 by Wikipedia and 1976 by the theatre.',
  'A tall wooden Romanesque Revival and Queen Anne building with a 70-foot corner tower, round columns under an arcaded ground floor, and a great deal of applied woodwork. Inside: stained glass, painted cherubs on the ceiling and moulded plaster round the stage (from the theatre and Wikipedia). 250-seat theatre.',
  'A fantastical wooden town hall and opera house from 1900.',
  'The building is the Cumston Public Library and the home of the Theater at Monmouth, at 796 Main Street (Route 132). Open for shows (the house opens 30 minutes before the curtain) and library hours; the theatre\'s box office is open weekdays 10 to 4 outside show weeks, but the library\'s hours were not read. Parking not checked.',
  [W('Cumston Hall'), ['Theater at Monmouth: Cumston Hall','https://theateratmonmouth.org/about-us/cumston-hall/'], NR('73000130','Cumston Hall')],
  conf='mixed', th=None, thn=None, brick='no', bcol='none', hours='?',
  arch='Harry Hayman Cochrane', archw='Wikipedia and the Theater at Monmouth both say Dr. Cumston chose Harry Cochrane to design it.'),

N('east-vassalboro-mills','East Vassalboro Grist and Saw Mill','Vassalboro','mec','industry','standing',44.45194,-69.60667,'site','view','drive','','1798–',
  'Two water-powered mills either side of a mill race at the mouth of Outlet Stream, which drains China Lake. The sawmill was built in 1798 by John Getchell upstream and moved here in 1805 by Jabez Dow, who built the grist mill about then. The Butterfield family owned them in the mid-1800s; the Vassalboro Woolen Company bought them in 1870 and the Masse family in 1912. The 1982 Register form says the mill still worked entirely on water power with its grist and lumber machinery; whether it runs now was not checked.',
  'A timber-framed sawmill, one-and-a-half storeys, with some frame members a foot wide and 57 feet long, beside a frame grist mill set on a cut-granite foundation with a granite doorway.',
  'A 1798 sawmill and 1805 grist mill still driven by the stream.',
  'Seen from Route 32 at the north end of East Vassalboro village; ownership and whether visitors are let in were not checked. Do not enter the buildings or the race.',
  [W('East Vassalboro Grist and Saw Mill'), NR('82000752','East Vassalboro Grist and Saw Mill')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours=''),

N('christ-church-gardiner','Christ Episcopal Church','Gardiner','mec','worship','standing',44.22763,-69.77475,'site','view','drive','','1820–',
  'The home of the oldest Episcopal congregation in Maine, organised in 1772 by Sylvester Gardiner, the landowner the town is named for. This is its third church, built in 1820 to a design by the Rev. Samuel Farmar Jarvis in the "Gothick" manner, which Wikipedia calls the oldest known example of ecclesiastical Gothic Revival architecture in New England. It is on the National Register.',
  'A rectangular stone church with a battlemented roofline, a square battlemented tower topped by an octagonal spire, pointed doors with traceried windows above, and three tall Gothic windows on each side. Interior not checked.',
  'A castle-like stone church of 1820, early Gothic Revival in New England.',
  'On the east side of the town common at 1 Dresden Avenue. View from the common; the church\'s website could not be opened, so service times and any open hours were not checked.',
  [W('Christ Episcopal Church (Gardiner, Maine)'), NR('73000129','Christ Episcopal Church')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours='',
  arch='Samuel Farmar Jarvis', archw='Wikipedia: the church was designed by the Rev. Samuel Farmar Jarvis.'),

N('ladies-delight-light-winthrop','Ladies Delight Light','Winthrop','mec','light','standing',44.30778,-69.89278,'area','boat','boat','','1908–',
  'A 25-foot lighthouse on a tiny island over a reef in the north bay of Cobbosseecontee Lake, built in 1908 for $500 by the Cobbosseecontee Yacht Club to keep the lake\'s passenger launch off the rocks. It was designed by Frank Morse, a Boston marine architect, and is believed to be the only active inland-water lighthouse in Maine; the yacht club has always kept it. The club members carried two oxen to the island one at a time to help build it. A solar LED beacon replaced the old lamp in 2017.',
  'A small tower on a rocky island, lit every night. An aluminium top made in 2005 copies the original.',
  'A $500 inland lighthouse built with two oxen on a lake island.',
  'Out on the water: it can only be seen from a boat on the lake or from the shore across the bay; the island and tower belong to the yacht club\'s care. No landing.',
  [W('Ladies Delight Light'), NR('84001369','Cobbossee Lighthouse')],
  conf='', th=None, thn=None, brick='no', bcol='none', hours='',
  arch='Frank Morse', archw='Wikipedia: the lighthouse was designed by Frank Morse, a Boston marine architect.'),
]

PIN_NOTES={
 'old-fort-western-augusta':'Wikipedia coordinate, moved about 45 m south onto the stockade and main house seen on the aerial.',
 'fort-halifax-blockhouse-winslow':'Wikipedia coordinate, on the grassy point that is the state historic site; the aerial shows small structures there but the blockhouse could not be told from them, so the pin marks the site as a whole.',
 'kennebec-arsenal-augusta':'Wikipedia coordinate for the arsenal grounds; checked against the aerial.',
 'pond-meeting-house-china':'Wikipedia coordinate; checked against the aerial.',
 'oak-grove-chapel-vassalboro':'Wikipedia coordinate; checked against the aerial.',
 'vienna-town-house':'Wikipedia coordinate; checked against the aerial.',
 'readfield-union-meeting-house':'Wikipedia coordinate; checked against the aerial.',
 'cumston-hall-monmouth':'Wikipedia coordinate; checked against the aerial.',
 'east-vassalboro-mills':'Wikipedia coordinate; checked against the aerial.',
 'christ-church-gardiner':'Wikipedia coordinate fell on the road junction; moved onto the building on the east side of the common that matches the Register listing point.',
 'ladies-delight-light-winthrop':'Wikipedia coordinate on the lake island; the aerial would not load for this pin, so it was not checked and the Register listing point is about 40 m away.',
}
