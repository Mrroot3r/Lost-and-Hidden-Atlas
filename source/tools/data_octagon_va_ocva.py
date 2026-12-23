from data_b import N
from data_ma import W
BATCH={'key':'octagon_va_ocva','label':'Octagon houses and many-sided old buildings, Virginia','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('abijah-thomas-octagon-house-marion','Abijah Thomas House (Octagon House)','Marion','va','house','standing',36.77431,-81.56988,'exact','view','drive','',
 '1857–',
 "Fingerprints are pressed into the bricks of this house, some of them small. Enslaved people made the bricks by hand on the property, children among them. The owner, Abijah Thomas, had mines, iron furnaces and a cloth mill. Inside are 17 rooms and ten closets, with painted graining, marbling and stencils on the walls. It has stood empty and decaying for many years. A nonprofit formed in 2014 now owns it and plans to restore it.",
 'A big eight-sided brick house in an open yard among farm buildings.',
 'The makers left their fingerprints in the clay.',
 'On Thomas Bridge Road (Route 657), western Smyth County. Owned by the Octagon House Foundation, which has shown it at special events. Look from the road; the house is in poor condition.',
 [['Virginia Department of Historic Resources: Abijah Thomas House','https://www.dhr.virginia.gov/historic-registers/086-0004/'],W('Abijah Thomas House'),['Virginia 250: the Octagon House','https://va250.org/placestovisit-detail?id=342']],
 brick='?'),
N('hexagon-house-winchester','Hexagon House','Winchester','va','house','standing',39.18768,-78.17505,'exact','view','drive','',
 '1873–',
 "Six sides, not eight: this is said to be the only hexagonal house in Virginia. James Burgess, who sold furniture and caskets, had it built between 1871 and 1873. Each main room has a vent to carry off \"bad\" air. The brick was yellow, was later painted red with the joints picked out in white, and has been painted yellow again. The Museum of the Shenandoah Valley keeps it, and a preservation group has its office there.",
 'A six-sided yellow house with scroll-sawn brackets and a decorated front porch.',
 'Built by a man who sold furniture and coffins.',
 '530 Amherst Street. It is used as an office. Look from the sidewalk.',
 [['Preservation of Historic Winchester: 530 Amherst Street','https://phwi.org/rf/530amherst.php'],['Virginia Department of Historic Resources: Hexagon House','https://www.dhr.virginia.gov/historic-registers/138-0034/'],W('Hexagon House')],
 brick='no',bcol='painted',arch='Brice Leatherman',archw='Wikipedia names him as the architect'),
N('round-house-mouth-of-wilson','The Round House','Mouth of Wilson','va','house','standing',36.58395,-81.32966,'exact','view','drive','',
 '1874–',
 "Called round, this house has eight sides. Dan Idol built it in 1874 beside the New River, where Big Wilson Creek comes in. It is a wooden frame covered in weatherboard, on a foundation of stone and brick.",
 'An eight-sided wooden house near the river.',
 'The road is named for it.',
 'On Round House Road, two tenths of a mile east of Old Mill Road. Taken to be a private home: look from the public road.',
 [['SAH Archipedia: The Round House','https://sah-archipedia.org/node/2099']],
 brick='some',builder='Dan Idol',archw='SAH Archipedia names him as the builder'),
]
PIN_NOTES={
 'abijah-thomas-octagon-house-marion':'Moved from the published coordinate to the large eight-sided roof about 39 m east.',
 'hexagon-house-winchester':'Moved from the published coordinate, in the street, to the six-sided roof about 49 m northeast.',
 'round-house-mouth-of-wilson':'A many-sided roof shows inside the bend of the river road at the published coordinate.',
}
