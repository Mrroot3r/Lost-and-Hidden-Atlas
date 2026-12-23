from data_b import N
from data_ma import W
BATCH={'key':'octagon_ga_ocga','label':'Octagon houses and many-sided old buildings, Georgia','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('mays-folly-octagon-house-columbus',"May's Folly (Octagon House)",'Columbus','ga','house','standing',32.45630,-84.99230,'site','view','drive','',
 '1829–30; octagons about 1862–',
 "A small fire in 1968 showed that this house is two octagons, not one: the back part turned out to be eight-sided as well. A plain house stood here from about 1830. The cabinetmaker Leander May bought it in the Civil War for $400 and put an octagon of four equal rooms on the front, all round one chimney. He sold it in 1865 for $15,000 in Confederate notes and $500 in gold. It is a National Historic Landmark.",
 'A small wooden house of joined octagons with a Gothic porch and leaded glass.',
 '$15,000 in Confederate notes and $500 in gold.',
 '527 First Avenue. Private. Look from the sidewalk.',
 [['Historic Columbus: the Octagon and the Folly','https://www.historiccolumbus.com/post/architecture-in-april-part-ii-the-octagon-and-the-folly'],W('Octagon House (Columbus, Georgia)'),NR('69000049')],
 conf='mixed',brick='no',builder='Leander May',archw='Historic Columbus: he added the octagons'),
N('seney-stovall-chapel-athens','Seney-Stovall Chapel','Athens','ga','worship','standing',33.95614,-83.38918,'exact','open','drive','',
 'about 1882–',
 "Schoolgirls wrote letters begging for a chapel, and Nellie Stovall's was called \"beautiful and girlish.\" It moved George Seney to pay for this eight-sided red brick hall at the Lucy Cobb Institute, a girls' boarding school. It cost $10,000. The university took it over in 1953 and it decayed for years before a restoration that ended in 1997. The band R.E.M. recorded two songs in it in 1986.",
 'A red brick octagon beside the old school building.',
 'Paid for by one girl\'s letter.',
 '201 North Milledge Avenue, University of Georgia. The city visitors\' page says visits are by appointment, starting with the receptionist in the Lucy Cobb building next door.',
 [W('Seney–Stovall Chapel'),['Visit Athens: Seney-Stovall Chapel','https://www.visitathensga.com/listing/seney-stovall-chapel/222/']],
 brick='yes',bcol='red',hours='?',arch='William Winstead Thomas',archw='Wikipedia names him as the architect'),
]
PIN_NOTES={
 'mays-folly-octagon-house-columbus':'Published coordinate for 527 First Avenue; trees half hide a many-sided roof there on the aerial.',
 'seney-stovall-chapel-athens':'The many-sided chapel roof shows on the aerial at the published coordinate.',
}
