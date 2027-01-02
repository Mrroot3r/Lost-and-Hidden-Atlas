# January 1, 2027: one place from the pages-waiting-for-Chrome list, Nanih Waiya mound in Winston County, Mississippi. Sources read: the
# Mississippi Band of Choctaw Indians' own pages (the mound is open to the public; the cave mound is closed) and Wikipedia. The pin was set on
# the mound seen on the Esri satellite picture and the coarse elevation model. Not checked: nothing seen on the ground; the state encyclopedia refused the page.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'winston_ms_qqhm','label':'Mississippi: Winston County','added':'2027-01-02 00:50'}
PLACES=[
N('nanih-waiya-mound-winston-county',
  'Nanih Waiya Mound','Noxapater','ms',
  'landmark','traces',
  32.92143,-88.94792,'exact',
  'public','drive',
  '','c. 300–600',
  'An ancient flat-topped earth mound, now worn rounder, that the Choctaw and Chickasaw hold as the place where their people began. Wikipedia dates it to about 300 to 600; the Mississippi Band of Choctaw Indians says it goes back more than 2,000 years. The Choctaw lost the land at their removal in the 1830s; it passed to private owners and became a state park, and in 2008 it was deeded to the Tribe.',
  'A grassy mound about 25 feet high, 140 feet wide and 220 feet long, standing in open ground. A circle of earthworks about 10 feet high once ran round it. It has never been excavated.',
  'A sacred mound the Tribe welcomes the public to, asking for respect.',
  'Owned by the Mississippi Band of Choctaw Indians, whose own page says the mound is open to the public and asks visitors to respect the site and its meaning to the Choctaw people. The cave mound nearby is closed to the public and needs the Tribe\'s permission. Pull off beside the road next to the mound.',
  [W('Nanih Waiya'),L('Mississippi Band of Choctaw Indians: visit us','https://www.choctaw.org/visit-us/'),L('Mississippi Band of Choctaw Indians: culture','https://www.choctaw.org/culture/')],
  stars=3,
  brick='no',
  th=[32.92179,-88.94882],thn='Pull-off by the road beside the mound',
  conf='mixed'),
]
PIN_NOTES={
'nanih-waiya-mound-winston-county':'Wikipedia\'s point falls beside the road; the pin was moved about 64 m east onto the mound that shows in the field on the satellite picture and the elevation model.',
}
