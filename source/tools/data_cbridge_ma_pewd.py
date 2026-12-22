from data_b import N
from data_ma import W
BATCH={'key':'cbridge_ma_pewd','label':'Covered bridges, Massachusetts','added':'2026-12-22 18:05'}
def R(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
NOLOT=' No parking lot was found: pull well off the road and do not block the bridge.'
LMA=['Wikipedia, List of covered bridges in Massachusetts','https://en.wikipedia.org/wiki/List_of_covered_bridges_in_Massachusetts']
PLACES=[
N('bissell-covered-bridge-charlemont','Bissell Covered Bridge','Charlemont','pv','bridge','standing',42.631672,-72.868925,'exact','public','drive','','about 1881; rebuilt 1951',
 'A town that fought for its covered bridge and got a new one. The first Bissell bridge went up about 1881, after the town voted $1,000 for it. When the state condemned it in the middle of the last century and planned concrete and steel, Charlemont objected loudly enough to make the news. The answer, in 1951, was a near copy in wood, the first covered bridge built in Massachusetts in the 20th century. It was given false streaks and stains so that it would look old from the start. It was repaired again in 2009.',
 look='A 92-foot span on stone-faced concrete abutments, 15 to 20 feet above the Mill Brook, with Douglas fir timbers, upright spruce boards and a cedar shingle roof. It is eight feet wider, four feet taller and about 30 feet longer than the old one, to let trucks through. Hidden in the joints, metal split rings lock the timbers together, a system borrowed from timber roof trusses. An old mill dam and the Bissell house are close by.',
 hook='Built new in 1951, and weathered on purpose.',
 accn='On Route 8A (Heath Road), a short way north of Charlemont village. Owned by the town and used by cars. The opening was made 14 feet high.'+NOLOT,
 links=[W('Bissell Bridge (Massachusetts)'),R('04000083'),LMA],arch='Michael J. Mahiljan',builder='T. J. Harvey and Son',archw='National Register form: "T J Harvey & Son (Builder)", "Michael J. Mahiljan (Designer of record)" of the state Department of Public Works',brick='no'),
N('burkeville-covered-bridge-conway','Burkeville Covered Bridge','Conway','pv','bridge','standing',42.507827,-72.711117,'exact','public','drive','','1870; rebuilt 1999',
 'The flood of October 1869 weakened the bridge that stood here, and the town voted for this one the next spring. The whole job came to $961.83, of which $384.19 went to Sylvanus Sherman, a carpenter who had moved to Conway after marrying a local woman. It has had a hard life since: closed after the 1938 hurricane, its roof brought down by snow in 1975 and put back by volunteers, closed again in 1985, and opened to cars once more in November 2013.',
 look='About 106 feet long and one lane wide, with upright boards and a metal roof. Inside, look for the pairs of thin iron rods where most bridges have upright timbers. That mix of wooden slants and iron rods is rare in this part of the country. The old stone abutments are faced in concrete.',
 hook='The town paid the main carpenter $384.19.',
 accn='On Main Poland Road over the South River, just south of Route 116 and west of Conway center. Town-owned, one lane.'+NOLOT,
 links=[W('Burkeville Covered Bridge'),R('88001456')],builder='Sylvanus P. Sherman',archw='National Register form: the payment to him "suggests that Sherman was the principal builder or contractor on the work"',brick='no'),
N('arthur-a-smith-covered-bridge-colrain','Arthur A. Smith Covered Bridge','Colrain','pv','bridge','standing',42.669899,-72.71891,'exact','public','drive','','1869–1870; moved 1896; rebuilt 2007',
 'First called the Fox Bridge, after a tavern in Shattuckville, downstream. A flood in 1878 left it unsafe, and it sat unused until 1896, when the town set it up again here and named it for Arthur A. Smith, a Civil War captain whose family farm was next to the river. In 1920 great plank arches were added so that the Carey Cider and Vinegar Company could send heavier loads of kegs across on the way to the railroad. It was off the river from 1982 until a rebuilding of 2007, and cars came back in 2021.',
 look='A 100-foot bridge with room for one lane, no windows, upright pine boards and a slate roof, much of it the old slate. The trusses are braced king posts sandwiched between long wooden arches, the Burr type. The arches of 1920 have steel rods hanging from them to hold up the floor; whether it had arches before that is not certain.',
 hook='Strengthened in 1920 to carry vinegar.',
 accn='On Lyonsville Road, just west of Route 112. Town-owned, one lane, reported open to cars since 2021.'+NOLOT,
 links=[W('Arthur A. Smith Covered Bridge'),R('83000592')],conf='mixed',brick='?'),
N('vermont-covered-bridge-old-sturbridge-village','Vermont Covered Bridge (Taft Bridge), Old Sturbridge Village','Sturbridge','worc','bridge','standing',42.105986,-72.096078,'exact','open','walk','','moved here by 1951',
 'A Vermont bridge in a Massachusetts museum. It stood in Dummerston, Vermont, where it was known as the Taft Bridge, until Old Sturbridge Village brought it here in 1951 to cross an arm of the Quinebaug River. In August 1955 the rains of Hurricane Diane broke dams upstream and flooded the museum for three days, and a covered bridge was swept off its foundation. The village has two covered bridges and the account does not say which one it was. No source read says when the Taft Bridge was first built.',
 look='A 55-foot span with Town lattice trusses, over a narrow neck of the mill pond. The other covered bridge, about 160 yards to the southeast, is not old: it dates from the 1930s and was roofed in 1953.',
 hook='A bridge that moved to another state.',
 accn='Inside Old Sturbridge Village, an open-air museum that charges admission. Check its own site for days and times before you go; they were not read for this entry.',
 links=[LMA,W('Old Sturbridge Village')],conf='mixed',hours='?',brick='?'),
N('pepperell-covered-bridge-east-pepperell','Pepperell Covered Bridge (Jewett\'s Bridge)','East Pepperell','nshore','bridge','standing',42.6697,-71.575125,'exact','public','drive','','1848; rebuilt 1962 and 2010',
 'The roof here is new and the crossing is not. In April 1775 Prudence Wright and a guard of local women stopped a Loyalist captain, Leonard Whiting, as he rode up to the bridge that stood on this spot, then called Jewett\'s Bridge. A covered bridge followed in 1848 and another in 1962, named for Chester H. Waterous. That one was closed in April 2008 and torn down that summer. The present covered bridge opened on July 30, 2010, two years to the day after the wrecking began.',
 look='A modern covered bridge in the old form, given as 108 feet long, on a variation of the Pratt truss.',
 hook='Where the women of the town caught a Loyalist officer.',
 accn='On Groton Street over the Nashua River. Town-owned and open to cars. A small lot is mapped at the river access on Lowell Street, about 95 yards southeast.',
 links=[LMA,W('Pepperell, Massachusetts'),W('Prudence Wright')],th=[42.66939,-71.57415],thn='Nashua River access lot, Lowell Street',brick='?'),
]
PIN_NOTES={
'bissell-covered-bridge-charlemont':'Midpoint of the mapped bridge; the state aerial shows its dark roof under the pin, with the mill dam beside it.',
'burkeville-covered-bridge-conway':'Midpoint of the mapped bridge; the state aerial shows its roof under the pin, across the river.',
'arthur-a-smith-covered-bridge-colrain':'Midpoint of the mapped bridge; the state aerial shows its roof under the pin, across the river.',
'vermont-covered-bridge-old-sturbridge-village':'Midpoint of the mapped bridge; the state aerial shows its roof under the pin, between trees on the neck of the pond.',
'pepperell-covered-bridge-east-pepperell':'Midpoint of the mapped bridge; the state aerial shows its long roof under the pin, across the river. The parking point is the mapped lot at the river access.',
}
