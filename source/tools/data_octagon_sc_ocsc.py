from data_b import N
from data_ma import W
BATCH={'key':'octagon_sc_ocsc','label':'Octagon houses and many-sided old buildings, South Carolina','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('mcbee-chapel-conestee','McBee Methodist Church (McBee Chapel)','Conestee','sc','worship','standing',34.76622,-82.35341,'exact','view','drive','',
 '1842 or 1856–',
 "John Adams, a millwright, gave this brick church eight sides so that more people would fit. It holds 150. The money came from the family of Vardry McBee, who owned the mill here and is called the father of Greenville. The National Register dates it to 1842, other accounts to 1856. Enslaved people sat in a balcony with its own door. The balcony was taken out after the Civil War and the door is now a window.",
 'A small eight-sided brick church with a white louvered cupola.',
 'One of its windows used to be the door to the slave balcony.',
 'On Main Street in Conestee. Look from the street; no service times were found.',
 [W('McBee Methodist Church'),NR('72001212')],
 conf='mixed',brick='yes',bcol='red',arch='John Adams',archw='the National Register form and Wikipedia name him'),
N('zelotes-holmes-octagon-house-laurens','Zelotes Holmes House (Octagon House)','Laurens','sc','house','standing',34.49976,-81.99880,'exact','view','drive','',
 'about 1861–',
 "Lime, cement, sand and crushed rock were poured between planks to make these walls, and the marks of the boards still show in the basement. It was thought to be the first concrete house in the state. The minister Zelotes Holmes drew it and ran the work, and the people he enslaved did most of the building. His 12-year-old son carried mortar in paint kegs. Air passages run inside the walls. It was turned into apartments about 1940.",
 'A pale two-story octagon with low square wings, eight-sided porch columns and a cluster of chimneys.',
 'The mortar was carried in paint kegs.',
 '619 East Main Street. Private. The house is set well back from the street: look from the public road.',
 [['SAH Archipedia: Zelotes Holmes House','https://sah-archipedia.org/node/81043'],W('Octagon House (Laurens, South Carolina)'),NR('73001715')],
 brick='no',arch='Zelotes L. Holmes',archw='SAH Archipedia: designed by the owner'),
N('frazier-pressley-house-cedar-springs','Frazier-Pressley House','Cedar Springs','sc','mansion','standing',34.08226,-82.30222,'exact','view','drive','',
 'about 1856–',
 "Three octagons stand joined together here, each three stories high, with a single room on every floor of each. The plan is believed to be the only one like it in the country. The house is thought to have been built for Captain James Frazier between 1852 and 1856. The other name is that of his son-in-law, the doctor Joseph Pressley. Family lived in it until 1966.",
 'A three-story stuccoed house in three eight-sided parts, with four tall columns and five chimneys.',
 'Not one octagon but three.',
 'Private house in the Cedar Springs historic district, on the line of Abbeville and Greenwood counties. It is set back among trees and may be hard to see from the public road. Do not go up the drive.',
 [W('Frazier-Pressley House'),['South Carolina Historic Properties: Cedar Springs','https://schpr.sc.gov/index.php/Detail/objects/S10817701009'],['Roots and Recall: Frazier-Pressly House','https://www.rootsandrecall.com/abbeville/buildings/frazier-pressly-house/']],
 brick='no',bcol='maybe'),
]
PIN_NOTES={
 'mcbee-chapel-conestee':'Moved from the published coordinate to the eight-sided roof beside Main Street, about 75 m southwest.',
 'zelotes-holmes-octagon-house-laurens':'Moved from the published coordinate to the large eight-sided roof with its wings, about 245 m east on the same street.',
 'frazier-pressley-house-cedar-springs':'The three joined octagons show plainly on the aerial, 19 m from the published coordinate.',
}
