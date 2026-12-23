from data_b import N
from data_ma import W
BATCH={'key':'barn_ca_rbca','label':'Round barns, California','added':'2026-12-23 03:47'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
TR=['Dale Travis round barn list','https://www.dalejtravis.com/rblist/rbca.htm']
PLACES=[
N('octagon-barn-san-luis-obispo','San Luis Obispo Octagon Barn (Pereira Octagon Barn)','San Luis Obispo','ca','landmark','standing',35.23687,-120.67955,'exact','open','drive','',
 '1906',
 "Volunteers spent nearly fifteen years saving this dairy barn, piecing it out with wood from another of the same age. John Damaso, a carpenter from the Azores, built it in 1906 with Henri LaFranchi and a third man remembered only as a milk farmer. Cows were milked here for the Santa Fe Dairy and then the Home Dairy until the 1950s.",
 'Eight white walls of rough-hewn redwood, each 32 feet wide and only 10 feet high, under an enormous shingled roof with a 10-foot louvered cupola.',
 'All roof: ten-foot walls under a 5,000-square-foot hat.',
 'On Octagon Way, off South Higuera Street, a mile south of the city; seen from South Higuera and from US 101. Run by the Land Conservancy. If the gates are shut or a private event is on, come back another day.',
 [W('San Luis Obispo Octagon Barn'),['The Octagon Barn Center: visiting','https://octagonbarn.org/visit/'],NR('13001068')],
 brick='no',hours='Grounds and history signs when the gates are open; tours by appointment, April to October',builder='John Damaso',archw='National Register form: the barn was built by John Damaso'),
N('de-turk-round-barn-santa-rosa','De Turk Round Barn','Santa Rosa','ca','landmark','standing',38.44087,-122.72523,'exact','public','drive','',
 '1891',
 "Wine paid for it and racehorses lived in it. Isaac De Turk ran what was called the largest winery in Northern California, and in 1891 he hired Thomas J. Ludwig to build this stable across the street for his trotters. One of them, Silas Skinner, ran in what was billed as one of the greatest races ever trotted in California. The city used it as a works yard from 1910 to the 1980s, then made a park round it and rebuilt the inside for events.",
 'A true circle 76 feet across and 32 feet high in redwood siding, low and wide, with six skylights, a cupola and a copper weathervane of a trotting horse. Some stall windows still have iron grates in a diamond pattern.',
 'A copper trotting horse spins on top.',
 '819 Donahue Street, in De Turk Round Barn Park, a city park. Walk all round it; the inside opens for events.',
 [W('De Turk Round Barn'),['Press Democrat: Saving history, one round barn at a time','https://www.pressdemocrat.com/article/news/saving-history-one-round-barn-at-a-time/'],['Sonoma County tourism: DeTurk Round Barn','https://www.sonomacounty.com/profiles/deturk-round-barn'],NR('04000334')],
 brick='no',builder='Thomas J. Ludwig',archw='National Register form: De Turk hired the builder Thomas J. Ludwig to construct his round barn'),
N('fort-crook-museum-round-barn-fall-river-mills','Fort Crook Museum Round Barn','Fall River Mills','ca','landmark','standing',41.00183,-121.44624,'exact','open','drive','',
 'c. 1910–1916; moved 2009',
 "Wild horses were broken and trained inside this cone for the army, in the years of the First World War. Its steep roof was meant to shed snow, and there was room in it for hay. It was built in Little Valley: 1916 by one account, about 1910 by another. In 2007 it was taken apart, and by 2009 it stood again beside the Fort Crook Museum, where it holds stagecoaches and farm machinery.",
 'A steep cone of a roof coming nearly to the ground, on sixteen or eighteen short sides, depending on who counted. A log fence runs round the yard, and the old jail cell of Fall River Mills stands just outside.',
 'Built to train army horses.',
 'On the grounds of the Fort Crook Museum in Fall River Mills. The outside can be seen from the road when the museum is shut.',
 [['ABC10: Roadside round barn a real head-turner','https://abc10.com/article/news/local/roadside-round-barn-a-real-head-turner-bartells-backroads/103-918978a7-0ce7-4e69-a63c-ea93c148178c'],['Fort Crook Museum','https://fortcrook.com/'],TR],
 conf='mixed',brick='?',hours='May 1 to October 31; days and times not found'),
]
PIN_NOTES={
'octagon-barn-san-luis-obispo':"The middle of the eight-sided roof on the aerial.",
'de-turk-round-barn-santa-rosa':"The middle of the round roof on the aerial, in the park.",
'fort-crook-museum-round-barn-fall-river-mills':"The point of the cone-shaped roof on the aerial.",
}
