# December 7, 2026: leads from the queue (tools/leadq.py), settled by a scheduled leads session. Three places:
# the Erie Masonic Temple (Pennsylvania), the historic site of Rapide-Danseur (Quebec) and the remains of the Walhachin
# flume (British Columbia). Sources were read in the session; nothing was checked on the ground.
from data_b import N
from data_ma import W
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]
BATCH={'key':'leads_xjss','label':'Leads settled: Erie, Rapide-Danseur, Walhachin','added':'2026-12-07 06:51'}
PLACES=[
N('erie-masonic-temple','Erie Masonic Temple','Erie','paw','civic','standing',42.12737,-80.08511,'exact','view','walk','','1909–1910',
  'The Masonic Temple at the corner of West Eighth and Peach streets was built in 1909 and opened in 1910. It is still the meeting place of Erie\'s Masonic lodges, and it was placed on the National Register of Historic Places in 2020.',
  'A downtown temple of 1909 to 1910 at 32 West Eighth Street. A foundation looks after the building, which houses offices and event rooms. Interior not checked.',
  '',
  'Kept by the Erie Masonic Temple Preservation Foundation, which also lets event space in it (Hagen History Center). Not open as a museum: look from West Eighth or Peach Street; the inside is seen at events held there. Street parking downtown, or the Erie Parking Garage on West Ninth Street (OpenStreetMap).',
  [['Hagen History Center (Erie County Historical Society): Happiness & Long Life for All its Residents #61','https://eriehistory.org/blog/happiness-and-long-life-for-all-its-residents-61'],
   ['Old Time Erie: Masonic Temple at 8th and Peach','https://oldtimeerie.blogspot.com/2013/10/masonic-temple-at-8th-and-peach.html'],
   W('National Register of Historic Places listings in Erie County, Pennsylvania')],
  th=[42.12614,-80.08596],thn='Erie Parking Garage, West Ninth Street',brick='no',bcol='maybe',hours=''),
N('site-historique-rapide-danseur','Site historique de Rapide-Danseur (Saint-Bruno mission church)','Rapide-Danseur','qc','worship','standing',48.55226,-79.29974,'exact','view','drive','','1941–',
  'A fieldstone mission church and a wooden presbytery on a point of land at the rapide Danseur, a narrows of the Duparquet River in Abitibi. The fur traders\' canoe route to Hudson Bay portaged here, logs were floated through it from 1917, and the village grew up in the settlement schemes of the 1930s. The first resident priest, Charles-Auguste Dion, who had no training as an architect, designed both buildings, and the settlers built them from 1941 in work bees with stone, wood and sand from the spot. Quebec classed the site in 1985.',
  'The church: a rectangular nave with a narrower round apse, a steep metal roof, a belfry on the ridge, field stone left bare, pointed windows with stone lintels, a raised entrance with side stairs and a cross carved in relief on the front. Beside it the presbytery, a storey and a half of wood with a bell-cast roof and galleries front and back, and a covered walkway joining the two. Interior not checked.',
  '',
  'On Route du Village in the village of Rapide-Danseur. Look from the road; whether the church opens to visitors, and its service times, were not checked.',
  [HP('Site historique de Rapide-Danseur',11151)],
  brick='no',bcol='none',hours='?'),
N('walhachin-flume-remains','Walhachin flume remains (Ghost of Walhachin overlook)','Walhachin','bc','water','traces',50.79737,-121.10927,'area','view','drive','','1910',
  'The wooden flume that carried water 12 miles from Deadman\'s Creek to the orchards of the English colony at Walhachin was built in about six months in 1910, as a stopgap until a lasting supply was found. It wore out fast, and storms and wash-outs on it helped to finish the colony. Pieces of it are still scattered over the hills above the Trans-Canada Highway and in the Deadman valley.',
  'From the Ghost of Walhachin marker at a highway overlook, look for the remnants of the flume on the hillside north of Highway 1 (the marker and a local history in the Ashcroft-Cache Creek Journal both describe them). Where exactly the pieces lie was not checked.',
  '',
  'The overlook is on the Trans-Canada Highway (Highway 1) about 16 km east of Cache Creek, half a kilometre east of the Battle Creek Forest Service Road, on the right travelling east. Who owns the hillsides with the flume was not checked: look from the overlook.',
  [['HMdb: Ghost of Walhachin','https://www.hmdb.org/m.asp?m=188008'],
   ['Ashcroft-Cache Creek Journal: Ghosts of Walhachin, part eight','https://www.ashcroftcachecreekjournal.com/our-town/golden-country-past-present-and-beyond-ghosts-of-walhachin-part-eight/'],
   W('Walhachin')],
  brick='no',bcol='none'),
]
PIN_NOTES={
 'erie-masonic-temple':'Address lookup (ArcGIS) for 32 West 8th Street; the Register list gives a point a few metres away. On the aerial it falls on the corner building.',
 'site-historique-rapide-danseur':'OpenStreetMap point for the church of Rapide-Danseur on Route du Village; on the aerial it sits on the church, on the point of land beside the rapids; the Register point lies about a kilometre west.',
 'walhachin-flume-remains':'Position of the Ghost of Walhachin marker given by HMdb, at the highway overlook; the flume remnants are on the hills around it, not at the pin. On the satellite picture the pin is on a pull-off beside the highway.',
}
