# December 27, 2026: Jasper County, Mississippi (batch ms_cgij), claimed by name with tools/choose.py --claim.
# Sources opened in this session: the state historic resources inventory (MDAH) records and their photographs, the Montrose
# Presbyterian Church nomination form, historical marker pages (HMdb), Wikipedia, the Jasper County pages of MSGenWeb (county,
# town and church histories, cemetery transcriptions), Mississippi Catholic, the Diocese of Jackson parish finder, the City of
# Bay Springs, and government aerial pictures of 2025 for what still stands. Stars are this session's own judgement.
from data_b import N
def L(t,u): return [t,u]
def NR(n): return L('National Register record (Park Service)','https://npgallery.nps.gov/AssetDetail/NRIS/'+n)
def NF(n): return L('National Register nomination form (MDAH)','https://www.apps.mdah.ms.gov/nom/prop/'+n+'.pdf')
def HRI(n): return L('State historic resources inventory (MDAH)','https://www.apps.mdah.ms.gov/Public/prop.aspx?id='+n+'&view=facts&y=900')
def HM(n,t): return L('Historical marker: '+t+' (HMdb)','https://www.hmdb.org/m.asp?m='+n)
def WP(t,u): return L('Wikipedia: '+t,'https://en.wikipedia.org/wiki/'+u)
def MW(t,p): return L(t+' (MSGenWeb)','https://www.msgw.org/jasper/'+p)
BATCH={'key':'ms_cgij','label':'Jasper County, Mississippi','added':'2026-12-27 10:34'}

PLACES=[
N('montrose-presbyterian-church','Montrose Presbyterian Church','Montrose','ms','worship','standing',32.12332,-89.23660,'exact','view','walk','','1907–1910',
'A white wooden Gothic church with a tall steep bell tower, left without a congregation and kept up beside the old town cemetery. The church was organised in the 1840s '
'(the marker says 1841, the National Register form 1848). Its marker says this building dates to 1907; the form puts it at about 1910. John N. Waddel, a charter '
'member who gave the land, was later chancellor of the University of Mississippi. The congregation disbanded in 1983. Montrose itself was once a school town, with '
'an academy opened in 1841.',
look='Pointed Gothic windows eleven feet tall, two round windows high on the front and a tower about 48 feet above the floor. Inside, the 2002 form found pine boards '
'on the walls and curved ceiling, the old pews and pulpit. Photographs from 2012 show long braces propped against both sides of the building. In 2002 townspeople '
'still rang the bell on Sunday mornings. Whether anyone can go in today was not checked.',
accn='On County Road 20 in Montrose, about a quarter mile off Highway 15. The Montrose Cemetery Association owned the building in 2002. See it from the road or the '
'cemetery, and ask the association before expecting to go inside.',
links=[NR('03000388'),NF('15261'),HRI('15261'),HM('173381','Montrose Presbyterian Church'),WP('Montrose Presbyterian Church','Montrose_Presbyterian_Church')],
brick='no',stars=3),

N('vossburg-methodist-church','Vossburg Methodist Church','Vossburg','ms','worship','standing',31.92908,-88.93882,'exact','view','walk','','1884',
'A small wooden Gothic Revival church of 1884 on a quiet street in Vossburg, a railroad village that once had four stores, a school, a cotton gin and a lithia spring '
'sold for its healing water.',
look='A rectangular white clapboard church with a tower in the middle of the front, pointed windows and a scalloped wooden trim along the roof edges, raised off the ground '
'on short piers. That is how photographs from 2007 show it; the roof was still there in aerial pictures of 2025. Interior not checked.',
accn='In the village of Vossburg, off US 11. Look from the street. Whether services are still held was not checked.',
links=[HRI('15259'),WP('Vossburg, Mississippi','Vossburg,_Mississippi')],
brick='?',stars=3),

N('st-michael-catholic-church-paulding','St. Michael Catholic Church','Paulding','ms','worship','standing',32.03338,-89.03956,'exact','open','walk','','about 1944',
'The church of a Catholic parish founded in 1843, which the diocese newspaper calls the second oldest in Mississippi, after Natchez. It has outlasted its town: Paulding '
'was called the Queen City of the East before the railroad went by way of Bay Springs. Lightning set the old church on fire in July 1942. A photograph of 1944 shows '
'the priest in front of the new one while it was being built.',
look='The present church and, behind it, the parish cemetery, with burials from the 1860s on, among them many of the founding families. A plaque at the back of the '
'church honours the many sisters and brothers of religious orders who came out of the parish. The building was not seen from the ground for this entry.',
accn='1823 Highway 503, Paulding. The diocese lists Mass on the first and third Saturdays of the month at 10:00 a.m. At other times look from outside.',
links=[L('Mississippi Catholic: 180 years of St. Michael, Paulding','https://www.mississippicatholic.com/2023/12/06/families-gather-for-180th-celebration-of-st-michael-paulding/'),
L('Diocese of Jackson parish finder','https://jacksondiocese.org/parishfinder'),MW('The 1944 postcard','church/phstmichaelschurch.html')],
brick='?',hours='Mass 1st and 3rd Saturdays 10 a.m.',stars=2),

N('paulding-cemetery-ms','Paulding Cemetery','Paulding','ms','burial','standing',32.02814,-89.04196,'exact','view','walk','','1838 on',
'The old burying ground of Paulding, once one of the biggest towns in this part of the South and now a hamlet. Paulding was settled in 1833 and became the county seat. '
'Its brick courthouse of 1837 burned in 1932 with the county records, so these stones are among the plainest things left from the town\'s great days.',
look='Among the graves a volunteer copied in 1997: Charles Bowman, born in Poughkeepsie, New York, in 1789, who died in 1838, with a stone put up by his widow; and Andrew '
'and Mary Huskins Read, both born in England in the 1790s, who died in the 1870s. The state of the stones today was not checked.',
accn='About a quarter mile west of Paulding on County Road 16. Who owns it was not checked. Walk quietly, leave everything as it is, and keep to the cemetery.',
links=[MW('Paulding Cemetery, a partial copy of the stones','cemetery/pauldcem.html'),MW('A history of Paulding','community/commpaulding.html'),HRI('19255')],
brick='?',stars=2),

N('heidelberg-confederate-monument','Heidelberg Confederate Monument','Heidelberg','ms','curio','standing',31.89699,-88.99509,'exact','public','drive','','1911',
'A tall stone shaft of 1911 with a soldier standing at rest on top and two more figures, a sailor and a woman in classical dress, at its sides.',
look='The state inventory calls it virtually the same as the Confederate monument in Hattiesburg, with the two lower figures swapped round.',
accn='Out of doors in front of the Mary Weems Parker Memorial Library, the town library, inside the loop of its drive by the road. Open ground to walk up to; who holds title was not checked.',
links=[HRI('15254')],
brick='no',stars=2),

N('downtown-bay-springs-ms','Downtown Bay Springs','Bay Springs','ms','town','standing',31.97780,-89.28645,'site','public','walk','','about 1900–1935',
'The store blocks beside the railroad at the crossing of Highways 15 and 18, in one of the county\'s two county seats. The town grew from a sawmill settlement once the '
'railroad came through. A county history says a fire destroyed most of it soon after 1904 and that it was rebuilt by 1906; the state inventory dates most of the '
'buildings still standing to about 1925.',
look='One and two story commercial fronts along Third Street South and Highway 18, among them the buildings the inventory lists as Standard Drugs, Alexander\'s Furniture '
'and the old post office (about 1927). By the tracks are warehouses it dates to about 1900 and 1910. How much of the old fronts shows today was not checked from the ground.',
accn='The streets are public and open at any time. The buildings are businesses and private property: look from the sidewalk.',
links=[HRI('2145881425'),HRI('2145881429'),HRI('2145881446'),MW('A history of Bay Springs','community/commbaysprings.html'),
L('City of Bay Springs','https://www.cityofbaysprings.com/about')],
brick='?',stars=2),

N('emily-street-queen-anne-house-bay-springs','Queen Anne House on Emily Street','Bay Springs','ms','house','standing',31.98195,-89.28976,'exact','view','walk','','about 1910',
'A two story house of about 1910 in the Queen Anne manner, the only one the state inventory records in that style among the houses it lists on Emily Street. Its history '
'was not found.',
look='Two stories with a many-angled roof. The house was not seen from the ground for this entry, and trees may hide part of it.',
accn='11 Emily Street, Bay Springs. A private home: look from the street only.',
links=[HRI('2145881412')],
brick='?',stars=2),
]

PIN_NOTES={
'montrose-presbyterian-church':'The pin is on the church roof in the 2025 aerial picture.',
'vossburg-methodist-church':'The pin is on the church roof, partly under trees, in the 2025 aerial picture.',
'st-michael-catholic-church-paulding':'OpenStreetMap\'s point for the church, on its roof in the 2025 aerial picture.',
'paulding-cemetery-ms':'The pin is among the headstones, which show in the 2025 aerial picture.',
'heidelberg-confederate-monument':'The pin is on the monument, whose shadow shows in the 2025 aerial picture.',
'downtown-bay-springs-ms':'The pin is in the middle of the store blocks on Third Street.',
'emily-street-queen-anne-house-bay-springs':'The state inventory\'s point, on the roof of the house in the 2025 aerial picture.',
}
