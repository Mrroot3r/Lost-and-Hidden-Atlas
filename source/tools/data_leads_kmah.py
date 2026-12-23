# December 23, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Two places added: Bethel AME Church on Christian Avenue, Setauket, New York, and the Old Post Cemetery
# of the Plattsburgh Barracks, Plattsburgh, New York.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_kmah','label':'Leads settled: a Setauket AME church and the Plattsburgh post cemetery','added':'2026-12-23 04:57'}

PLACES=[
N('bethel-ame-church-setauket','Bethel AME Church, Christian Avenue','Setauket','nyc','worship','standing',40.94229,-73.12209,'site','view','walk','','1909–1910',
  "Setauket's African Methodist Episcopal congregation bought this land on Christian Avenue in 1874 and soon built a modest church, its second after the first at the Old Bethel burying ground. That church burned in 1909; the cornerstone of the new one was laid eight months after the fire, and it was finished in 1910, the National Register nomination says. The church is the heart of the Bethel Christian Avenue Historic District, the last neighbourhood of its kind in this part of Long Island, home to a community of African-American, Native-American and mixed families who gathered round the church and the Laurel Hill burying ground across the road.",
  look="A one-storey concrete-block church with a pointed window in the gable, rectangular stained-glass windows and a short steeple with a pyramid roof; the two-storey concrete-block parsonage wing is as old as the church, and rear additions and a community centre were added from 1950 to 1979, covered in stucco (the nomination's description). Laurel Hill Cemetery and the Irving Hart American Legion hall are across the road. Interior not checked.",
  hook="Rebuilt within a year of the fire, the centre of Setauket's old Black and Native neighbourhood.",
  accn="An active church at 33 Christian Avenue. Seen from Christian Avenue; no page of the church's own giving service times was found, so it is marked view only. Street parking; the road has few sidewalks.",
  links=[L('National Register nomination: Bethel Christian Avenue Historic District (Park Service)','https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001808.pdf'),W('Bethel-Christian Avenue-Laurel Hill Historical District')],
  brick='no',
  apart='old-bethel-cemetery-stony-brook: the burying ground of the congregation\'s first church, about a kilometre away; this is its later church'),

N('old-post-cemetery-plattsburgh','Old Post Cemetery, Plattsburgh Barracks','Plattsburgh','adk','burial','standing',44.67847,-73.44578,'area','view','walk','','1867–1970',
  "The burying ground of the Army post at Plattsburgh. Two wounded soldiers of the Veteran Reserve Corps garrisoned in the stone barracks, Henry McKay and John Rigby, were buried west of the barracks on May 17, 1867, and the ground became the Post Cemetery. In 1868 the remains of 91 War of 1812 soldiers dug up while the railway was built near the wharf were reburied here under marble stones marked Unknown; 25 more graves found when Fort Moreau was destroyed came in 1892, Go Adirondack's history says, and in 1888 the War Department put up a monument to the unknown soldiers and sailors of the Battle of Plattsburgh of September 11, 1814. Another Go Adirondack article gives 137 unknown soldiers and sailors and says they were found while the parade ground was built. After the Second World War, when the Army meant to move the graves to Elmira, two veterans' posts offered to keep the cemetery; the Air Force stopped burials in 1970 (Peru Gazette).",
  look="Rows of graves, the unknown soldiers' marble stones in some twenty plots at the northwest, and the 1888 monument to the unknowns of 1814. Many graves are of infants, children and mothers, among them victims of the 1918 influenza (Go Adirondack).",
  hook='Unknown soldiers of 1812, reburied in an Army post cemetery.',
  accn="On the former Plattsburgh Air Force Base, south of the Old Stone Barracks. Who owns and keeps it today was not confirmed: veterans' groups hold a wreath-laying here each December (Peru Gazette) and guided tours have walked it, but no page of a manager giving hours or rules was read, so it is marked view only. Parking not checked.",
  links=[L('Go Adirondack: First National Monument to Unknown Soldiers','https://www.goadirondack.com/post/first-national-monument-to-unknown-soldiers'),L('Go Adirondack: Old Post Cemetery (2016)','https://goadirondack.com/post/spooky-spots-on-the-adirondack-coast-old-post-cemetery'),L('Peru Gazette: wreaths at the Old Post Cemetery (December 2021)','https://perugazette.com/?p=66881')],
  conf='mixed',brick='?'),
]

PIN_NOTES={
 'bethel-ame-church-setauket':'Address point for 33 Christian Avenue.',
 'old-post-cemetery-plattsburgh':'The position of the Old Post Cemetery historical marker (HMdb 47375), in trees beside the road. On the leaf-off aerial rows of small pale marks, likely headstones, show about 100 m to the north-east, but the cemetery\'s bounds could not be told for certain, so the pin marks the area.',
}
