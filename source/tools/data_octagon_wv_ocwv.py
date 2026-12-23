from data_b import N
from data_ma import W
BATCH={'key':'octagon_wv_ocwv','label':'Octagon houses and many-sided old buildings, West Virginia','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('alberts-chapel-sand-ridge','Alberts Chapel','Sand Ridge','wv','worship','standing',38.80611,-81.06136,'exact','view','drive','',
 '1903–',
 "The church has eight sides so that the devil couldn't corner you in it, or so the saying goes. A carpenter, Charles Poling, built it in 1903 for his nephew Albert. The bars in the top of each three-cornered window make a cross. Services stopped in the 1920s, and it was declared unsafe in 1995. A local report has it restored and in use again that Christmas Eve; another account says it was entirely rebuilt in 2004. The floor, altar and pulpit are the old ones.",
 'A small eight-sided church of upright boards with a belfry, and a cemetery with a carved stone tree stump.',
 'No corner for the devil.',
 'By US 33 and 119 at Sand Ridge, Calhoun County. Look from the road and the cemetery. No service times were found.',
 [['Hur Herald: Alberts Chapel','https://www.hurherald.com/obits.php?id=69432'],W('Alberts Chapel'),NR('82004315')],
 conf='mixed',brick='no',builder='Charles Poling',archw='the National Register form names the carpenter'),
]
PIN_NOTES={
 'alberts-chapel-sand-ridge':'The many-sided roof with its belfry shows beside the cemetery at the published coordinate; the plain roof south of it is a shelter.',
}
