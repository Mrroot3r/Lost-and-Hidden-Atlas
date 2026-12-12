# December 12, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Three places added: the Alberta Wheat Pool elevator at Paradise Valley (now the Climb Thru Time Museum), St. Anthony's
# Church in Dubuque, and the second Helena High School of 1935 (now Helena Middle School), which the October 1935
# earthquakes wrecked weeks after it was dedicated. Sources opened: the Canadian Register of Historic Places, Go East of
# Edmonton and Lakeland Connect for the elevator; Encyclopedia Dubuque, the Loras College digital collections and the
# parish's own newsletter for St. Anthony's; helenahistory.org and Wikipedia for the Helena school.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]
BATCH={'key':'leads_krjc','label':'Leads settled: the Paradise Valley grain elevator, St. Anthony\'s in Dubuque and the 1935 Helena High School','added':'2026-12-12 10:54'}
PLACES=[
N('paradise-valley-wheat-pool-elevator','Alberta Wheat Pool Grain Elevator (Climb Thru Time Museum)','Paradise Valley','ab','industry','standing',53.03041,-110.29544,'site','open','drive','','1929; annex 1962',
  "The Canadian Pacific built a spur line west from Saskatchewan in 1929 and laid out the townsite of Paradise Valley, and six grain elevators went up along the track. The Alberta Wheat Pool's 40,000-bushel wooden crib elevator with its drive shed was built that year; a 40,000-bushel annex followed in 1962. By the 1980s the Pool owned every elevator in town, and all but this one were later torn down (a local paper says two fell to tornadoes and one to a lightning fire). It became a provincial historic resource in 2008.",
  "The elevator and annex in horizontal wood siding, painted maroon and white with \"ALBERTA WHEAT POOL LTD PARADISE VALLEY\" on them, the drive shed reached up a grassy berm, the pressed-metal elevator office and powerhouse, and a small station on the site. Inside, the Register lists the old equipment and machinery; since 1995 the elevator has been the Climb Thru Time Museum, with farm displays on its floors as you climb.",
  '','The museum is run by the community at 405 Railway Avenue, Paradise Valley, beside the old railway line; park on the street. The regional tourism listing (Go East of Edmonton) gives summer opening, June to August, with telephone numbers; the museum\'s own page was not read, so check before going.',
  [HP('Alberta Wheat Pool Grain Elevator',10403),L('Go East of Edmonton: Paradise Valley Climb Thru Time Museum','https://goeastofedmonton.com/places/paradise-valley/paradise-valley-climb-thru-time-museum/'),L('Lakeland Connect (2020): Climbing Thru Time in Paradise Valley','https://lakelandconnect.net/2020/07/13/climbing-thru-time-in-paradise-valley')],
  brick='no',bcol='none',hours='?'),
N('st-anthonys-church-dubuque','St. Anthony\'s Church','Dubuque','ia','worship','standing',42.50362,-90.69791,'exact','view','drive','','1900',
  "The parish began as a school that Archbishop John Hennessy had built at St. Ambrose and Seminary streets in 1866; Mass was first said in it in 1875, and the parish went by the names St. Malachi, St. Aiden and St. Ambrose before it became St. Anthony's in 1898. Guido Beck designed the present church, built in 1900 under Father Peter O'Malley at the corner of Rosedale Avenue and St. Ambrose Street; O'Malley stayed until his death in 1952. The church was enlarged and its sanctuary rededicated on December 14, 1996.",
  "The 1900 church on the corner of Rosedale Avenue and St. Ambrose Street, with the parish school buildings behind and across Rosedale. Interior not checked.",
  '','1870 St. Ambrose Street, Dubuque: street parking. The parish\'s newsletter for October 2026 says weekend Masses are no longer held at St. Anthony\'s, which now belongs to a larger pastorate, though some Masses and parish events still take place there; look from the street, and see the parish\'s newsletter for what is on.',
  [L('Encyclopedia Dubuque: St. Anthony\'s Church','https://encyclopediadubuque.org/index.php/ST._ANTHONY%27S_CHURCH'),L('Loras College digital collections: St. Anthony (Dubuque, Iowa)','https://digitalcollections.loras.edu/items/show/5704'),L('St. Anthony\'s parish newsletter, October 2026','https://irp.cdn-website.com/8ce257a7/files/uploaded/2026_10_OCT_StAnthonys_VOICE_FINAL+%281%29.pdf')],
  brick='?',hours='?',arch='Guido Beck',archw='Encyclopedia Dubuque: "Guido BECK designed the present church", built in 1900.'),
N('helena-high-school-1935-middle-school','Second Helena High School (Helena Middle School)','Helena','mt','civic','standing',46.59536,-112.02569,'site','view','drive','','1934–1935; repaired by 1937',
  "Built in 1934 and 1935 with federal Public Works Administration money, after union disputes delayed the work; parts of five streets were closed for good to make room for it. It had just been finished when the earthquakes of October 1935 struck (Helena History says it was dedicated on September 21, 1935; Wikipedia says it was completed in August and dedicated in early October), and it was the most heavily damaged building in Helena: Army engineers put it at about 75 per cent destroyed. Repairs took nearly two years, while classes met in railway passenger coaches set on rails along Lyndale Avenue. It was the high school until the new one on Montana Avenue opened in 1955, then the junior high, and is now Helena Middle School.",
  "The school on North Rodney Street, with its gymnasium and Vigilante Stadium beside it. A working school: look from the street. Interior not checked.",
  'Dedicated weeks before the earthquake that nearly destroyed it.','1025 North Rodney Street, Helena, a public school in use; the grounds are not open to visitors during the school day. Street parking.',
  [L('Helena History: The Second Helena High School, 1935 to 1955','https://www.helenahistory.org/helena_high_school_2.htm'),W('1935 Helena earthquake')],
  conf='mixed',brick='?',hours=''),
]
PIN_NOTES={
 'paradise-valley-wheat-pool-elevator':'Street address placed with the ArcGIS geocoder (PointAddress), checked on the aerial.',
 'st-anthonys-church-dubuque':'Street address placed with the ArcGIS geocoder (PointAddress), checked on the aerial.',
 'helena-high-school-1935-middle-school':'Street address placed with the ArcGIS geocoder (PointAddress), checked on the aerial.',
}
