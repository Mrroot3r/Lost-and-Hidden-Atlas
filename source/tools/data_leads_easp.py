# December 5, 2026: a leads session (tools/leadq.py). Three leads from the queue that stood up as places:
# the James Rumsey Monument at Shepherdstown, West Virginia; the 1906 marble quadrangle of Harvard Medical School
# in Boston; and the Broodmare Barn of the Hurricana Stock Farm at Amsterdam, New York.
# Sources read in this session: Wikipedia (James Rumsey Monument, Hurricana Stock Farm, Harvard Medical School), the
# Rumseian Society's page on the monument, Historic Shepherdstown's tour entry, SAH Archipedia, the Boston Preservation
# Alliance, Harvard Medical School's news page on the Gordon Hall ramp, the Harvard Crimson of November 30, 1903, the
# National Register record and form for the Hurricana Stock Farm (13000308) and the Friends of Sanford Stud Farm.
from data_b import N
from data_ma import W
BATCH={'key':'leads_easp','label':'Leads: Rumsey Monument, Harvard Medical quadrangle, Hurricana barn','added':'2026-12-05 12:49'}

PLACES=[
N('rumsey-monument-shepherdstown','James Rumsey Monument','Shepherdstown','wv','curio','standing',39.43278,-77.79917,'exact','public','drive','','1915–1916',
  'A 75-foot granite column topped by a globe, on a bluff over the Potomac, honouring James Rumsey, who showed a mechanically driven boat on the river here in 1787. Talk of a monument began in the 1800s; the Rumseian Society was chartered in 1906, the state paid $13,625 of its $15,200 cost and the rest was raised locally, and the Forbes Granite Company of Chambersburg, Pennsylvania, built it. The column was raised with an 80-foot derrick early in 1916 and the brass plaques came that August. It was a state park from 1956; the town has looked after it since the 1990s, and the society gave it the monument and park in 2007.',
  'The single shaft of Woodstock granite with its globe, on a raised concrete plaza in a small four-acre park, with two brass plaques: an inscription on the front and a picture of the steamboat on the back. Wikipedia and the society both note that the plaque\'s claims run ahead of the record. The park looks over the river, the old railroad bridge and the Maryland shore.',
  'A 75-foot column to a steamboat man nobody remembers.',
  'Owned by the Town of Shepherdstown (the Rumseian Society\'s page). At the end of Rumsey Monument Road off Mill Street, where a small parking lot is mapped beside the park. The society says brush on the river side of the bluff is hard to clear. Hours not checked; no page of the town\'s gives any. Sources differ on the dates: Historic Shepherdstown says it was dedicated in 1915, Wikipedia that work began in 1915 and it was finished in 1916, and the society that the column was up by March 1916.',
  [W('James Rumsey Monument'),['The Rumseian Society: The Rumsey Monument','https://jamesrumsey.org/the-rumsey-monument/'],['Historic Shepherdstown: James Rumsey Monument','https://historicshepherdstown.com/2015/10/51-james-rumsey-monument/']],
  conf='mixed',th=[39.43266,-77.79946],thn='Lot at the end of Rumsey Monument Road',brick='no',bcol='none',
  builder='Forbes Granite Company',archw='Wikipedia and the Rumseian Society: the Rumseian Society contracted with the Forbes Granite Company of Chambersburg, Pennsylvania, to build it'),

N('harvard-medical-school-quadrangle-boston','Harvard Medical School quadrangle (Gordon Hall)','Boston','bos','inst','standing',42.33620,-71.10410,'site','view','walk','','1903–1906',
  'Harvard Medical School moved here from behind the Boston Public Library in 1906, the first institution in what became the Longwood medical area. Shepley, Rutan and Coolidge laid out five buildings round a court, with Gordon Hall at its head, in a Classical Revival manner meant to look like Greek temples. Limestone and brick were planned at first; the buildings were done in white Vermont marble on pink Milford granite bases instead. Work had begun by November 1903, when about 250 men were on the job and the school expected to move in by the fall of 1905.',
  'The marble quadrangle opening off Longwood Avenue, with Gordon Hall\'s columned front closing its far end. Gordon Hall\'s marble was repaired over six months in a project that won a Boston Preservation Alliance award in 2017, partly carved by hand and partly by machine; a marble access ramp, from the original quarry at Danby, Vermont, was added in front of it later. Interiors not checked.',
  'A white marble medical school built like a row of temples.',
  'Harvard University. Look from Longwood Avenue at the quadrangle\'s open end; whether visitors may walk into the court or the buildings was not read on any Harvard page, so treat it as view only. Gordon Hall\'s back is at 25 Shattuck Street.',
  [['SAH Archipedia: Harvard Medical School, Longwood Medical Area','https://sah-archipedia.org/buildings/MA-01-FL21'],['Boston Preservation Alliance: Gordon Hall marble restoration','https://bostonpreservation.org/advocacy-project/harvard-medical-school-gordon-hall-marble-restoration'],['Harvard Medical School: Ramped for fall (the Gordon Hall ramp)','https://hms.harvard.edu/news/ramped-fall'],['Harvard Crimson, November 30, 1903: Medical School buildings','https://thecrimson.com/article/1903/11/30/medical-school-buildings-pcontracts-have-recently'],W('Harvard Medical School')],
  brick='no',bcol='none',
  arch='Shepley, Rutan and Coolidge',archw='SAH Archipedia and the Boston Preservation Alliance name Shepley, Rutan and Coolidge as the architects'),

N('hurricana-stock-farm-amsterdam','Hurricana Stock Farm Broodmare Barn (Sanford Stud Farm)','Amsterdam','mohawk','landmark','standing',42.95833,-74.18556,'area','view','drive','','1880–1950',
  'Stephen Sanford, of the Amsterdam carpet mills, bought land here in 1880 and began a stock farm that became one of the important Thoroughbred breeding and training farms of the Mohawk Valley; Rockton won the Saratoga Handicap in 1901, and the Friends of Sanford Stud Farm say it was the first American stable to win the English Grand National. The Broodmare Barn went up in 1880–81: a long, narrow frame barn 46 by 180 feet with a lantern of windows running its whole length, which the Register form likens to a mill. Much of the farm has gone under shopping plazas and houses, and the training track is now a mall. What was left, 22 old buildings on about 124 acres east of NY 30, was listed on the National Register in 2013.',
  'The Broodmare Barn and what is left of the Jumping Horse Barn (about 1920; its south half was pulled down), both seen from NY 30, the Register form says. The Broodmare Barn has novelty wood siding, end additions and a long clerestory; there are mare barns, sheds, a blacksmith\'s shop and a trainer\'s house further in. The Friends of Sanford Stud Farm say the barn has been neglected and a large part of it is near collapse; when they wrote that is not given.',
  'A Gilded Age racing barn built like a textile mill.',
  'The Register form counts the land as part private and part owned by the local government; the Friends of Sanford Stud Farm, a nonprofit, work with the Town of Amsterdam to restore it. No page read says the grounds open to visitors: look from NY 30 only. The pin is the Register coordinate for the whole farm; see the pin note.',
  [W('Hurricana Stock Farm'),['National Register record 13000308','https://npgallery.nps.gov/AssetDetail/NRIS/13000308'],['National Register form: Hurricana Stock Farm','https://npgallery.nps.gov/GetAsset/a7e1a09d-32c2-4aa2-b6a3-2f955a830c9c'],['Friends of Sanford Stud Farm','https://www.sanfordstudfarm.org/about']],
  conf='mixed',brick='?'),
]

PIN_NOTES={
 'rumsey-monument-shepherdstown':'Wikipedia coordinate; the parking point is the lot OpenStreetMap maps at the end of Rumsey Monument Road.',
 'harvard-medical-school-quadrangle-boston':'Between the Wikipedia coordinate for the school and the address point for 25 Shattuck Street (Gordon Hall), in the quadrangle.',
 'hurricana-stock-farm-amsterdam':'Register coordinate from the Wikipedia infobox, one point for the whole farm. It falls on NY 30 at the farm\'s west edge, beside the open fields the form describes east of the road; the Broodmare Barn itself was not picked out on the leaf-off aerial, so the pin was not moved.',
}
