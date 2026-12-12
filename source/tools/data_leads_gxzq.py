# December 12, 2026: a leads session (tools/leadq.py next 16), six places from leads that stood up: a railway station
# museum in Prince Rupert, a fire hall in Edmonton, a cemetery in Winnipeg, a stone church at Schuyler Lake, a Methodist
# church in Sioux Falls and a chapel on Shelter Island. Facts come from sources opened in this session: the Canadian
# Register of Historic Places, RETROactive (Alberta's historic places blog), The Northern View, the Museum of Northern BC,
# the City of Winnipeg's cemetery page, Wikipedia read as raw text, the New York State Convention of Universalists'
# archive, HMdb, a South Dakota marker text on Waymarking, the church's own site and the Park Service's Register record.
# Two videos named places here (Sioux Falls); a video is a tip and nothing here rests on it.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def HP(t,i): return ['Canadian Register of Historic Places: '+t,'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=%d'%i]
BATCH={'key':'leads_gxzq','label':'Leads finished: Prince Rupert, Edmonton, Winnipeg, Schuyler Lake, Sioux Falls and Shelter Island','added':'2026-12-12 13:53'}
PLACES=[
N('kwinitsa-station-prince-rupert','Kwinitsa Railway Station (Kwinitsa Station Railway Museum)','Prince Rupert','bc','rail','standing',54.31369,-130.3311,'exact','open','walk','stations','1911',
  'A Grand Trunk Pacific station built in 1911 at Kwinitsa, on the line about halfway between Prince Rupert and Terrace: a "Type E" station, the commonest of the railway\'s six standard designs, of which hundreds were put up between Winnipeg and Prince Rupert and, The Northern View wrote in 2011, only four survive. The small stations were made redundant by centralised traffic control in the later twentieth century. At the request of the Museum of Northern BC\'s curator the city took the station, and it came down the coast on a barge to arrive on the Prince Rupert waterfront, at the old CN Dock, on Canada Day 1985.',
  'A little white station with a bell-cast roof, standing in the waterfront park. Inside, the museum shows the station agent\'s office and kitchen as they were in the early 1900s and a Grand Trunk Pacific velocipede, with exhibits on the railway families and Prince Rupert\'s years as the railway\'s tent-town terminus.',
  'A standard Grand Trunk Pacific station that came to town on a barge.',
  accn='Run by the Museum of Northern BC, in Prince Rupert\'s waterfront park on the site of the old CN Dock. Its season and hours were not found: the museum\'s site gives no hours on the station page that could be read, and the tourism page for it answered not found when this was written. Parking not checked.',
  hours='?',
  links=[L('The Northern View: Rupert\'s colourful past comes to life (2011)','https://www.thenorthernview.com/entertainment/ruperts-colourful-past-comes-to-life/'),L('Museum of Northern BC: Kwinitsa','https://www.museumofnorthernbc.com/new-page-4')],
  brick='?'),
N('strathcona-fire-hall-no-1-edmonton','Strathcona Fire Hall No. 1 (Walterdale Theatre)','Edmonton','ab','civic','standing',53.51923,-113.49635,'site','open','walk','','1909–1910',
  'The fire hall of the City of Strathcona, begun in 1909 and finished in 1910 on the site of the town\'s 1901 wooden hall, beside the city waterworks. Wilson and Herrald designed it and J. M. Eaton built it, with room for three horse-drawn wagons, a stable for nine horses behind, and a chief\'s office, hall, bedrooms and a band room upstairs. When Strathcona joined Edmonton in 1912 it became Edmonton Fire Hall No. 6, and it served until a new hall was built nearby in 1954. The Walterdale Theatre moved into the renovated building in 1974; it was made a Provincial Historic Resource in 2007.',
  'A two-storey red brick hall with three sets of double doors under quoined round arches of cast stone, a classical cornice and a rebuilt pedimented parapet lettered "FIRE HALL No 1". The brick bell tower has nine-over-nine windows and an octagonal brick cupola with a white domed roof; the Register notes firefighters\' initials carved into the brick of the front. It is now a theatre; the interior was renovated in the 1970s and was not checked.',
  'A horse-era fire hall with its bell tower, now a playhouse.',
  accn='At 10322 83 Avenue NW in Old Strathcona, a block north of Whyte Avenue; the Walterdale Theatre uses it, so the inside is seen at performances (times not checked). Street parking in Old Strathcona not checked.',
  hours='?',
  links=[HP('Strathcona Fire Hall No. 1',8225),L('RETROactive (Alberta\'s historic places blog): Strathcona Fire Hall No. 1','https://albertashistoricplaces.com/2012/03/20/strathcona-fire-hall/')],
  brick='yes',bcol='red',arch='Wilson and Herrald',builder='J. M. Eaton',archw='Canadian Register: "Designed by local architectural firm Wilson and Herrald and built by contractor J. M. Eaton".'),
N('brookside-cemetery-winnipeg','Brookside Cemetery','Winnipeg','mb','burial','standing',49.9205,-97.2224,'area','public','drive','cemeteries','1878',
  'One of Winnipeg\'s oldest cemeteries, run by the city: the first burial was in 1878. The city gives more than 110,000 burials since then; Wikipedia says the graves of more than 200,000 people. Its Field of Honour, opened in 1915, is one of Canada\'s largest and oldest military burial grounds, and holds the only Stone of Remembrance in Canada, unveiled in 1960 by the Commonwealth War Graves Commission (Wikipedia). It became a National Historic Site in 2023.',
  'A park-like cemetery with mature trees along Omand\'s Creek, just west of RRC Polytech. Look for the Field of Honour with its Stone of Remembrance, the firefighters\' section and its monument, and the monument to people who gave their bodies to the University of Manitoba (Wikipedia).',
  'Canada\'s only Stone of Remembrance, among the war graves of the west.',
  accn='City of Winnipeg cemetery at 3001 Notre Dame Avenue; the City of Winnipeg owns and runs it (its own page). Drive in from Notre Dame Avenue; where to park inside was not checked. The city\'s page gives winter hours only (November 1 to February 28); summer hours not found, and the city closes its cemeteries on days of drifting snow.',
  hours='November to February 8 a.m. to 4:30 p.m. (December 24 and 25 to 6:30 p.m.); summer hours not given',
  links=[L('City of Winnipeg: Brookside Cemetery','https://www.winnipeg.ca/services-programs/cemeteries/brookside-cemetery'),W('Brookside Cemetery (Winnipeg)')],
  conf='mixed',brick='?'),
N('schuyler-lake-stone-church','Schuyler Lake Stone Church (Old Stone Church)','Schuyler Lake','scho','worship','standing',42.78062,-75.02753,'site','view','drive','','1839–1840',
  'A stone union church built in 1839 and 1840 and dedicated on March 5, 1840, at a cost of $4,000, paid for by people of four faiths who shared it by turns: Universalists, Free Will Baptists, Methodists and the Christian Society. George Herkimer planned and built it. The Universalists formed a society here in 1874 and a church in 1877 and kept the building after the others left; in 1950 it was still theirs. The National Register listed it in 2024.',
  'A trim stone church on Route 28 in the village. A New York State marker at the corner of Route 28 and County Road 22 reads "Site of the Old Stone Church, built 1839-1840 by George Herkimer", oddly for a church that stands. What the building is used for now was not found; interior not checked.',
  'A church four faiths built together and took turns in.',
  accn='At 7378 State Route 28, at County Road 22. Who owns it now was not found: look from the road. Roadside parking not checked.',
  links=[L('New York State Convention of Universalists archive: The Old Stone Church at Schuyler Lake (1950)','https://nyscu.org/Archives/Places%20C-E/Exeter%20(Schuyler%20Lake)%201950.pdf'),L('HMdb: Old Stone Church marker','https://www.hmdb.org/m.asp?m=258621'),L('HistoryPointer: Schuyler Lake Stone Church (National Register 100010979)','https://historypointer.com/nris/resource/100010979')],
  conf='mixed',brick='?',arch='George Herkimer',archw='1950 Universalist history: a portrait in the vestibule names "George Herkimer, architect and builder of the old stone church"; the state marker says built by George Herkimer.'),
N('first-methodist-episcopal-sioux-falls','First Methodist Episcopal Church (First United Methodist Church)','Sioux Falls','sd','worship','standing',43.5432,-96.73308,'site','open','walk','','1913',
  'The congregation began as a Methodist class in 1871, meeting in the log barracks of the abandoned Fort Dakota. Its first church, at 11th Street and Main Avenue in 1880, was flooded by the Big Sioux in 1881; a larger church followed in 1890 at 11th Street and Minnesota Avenue, and the third, designed by the architect John Chapman, a member, was dedicated on this site in 1913 (the South Dakota marker here). The congregation remodelled the sanctuary and restored the outside in 2025.',
  'Inside, a 42-foot dome and a J. F. Nordlie three-manual organ, kept when the sanctuary was remodelled in 2025 with new pews, flooring and lighting (the church\'s own page). A South Dakota historical marker on the site tells the story.',
  'Sioux Falls Methodists\' third church, under a 42-foot dome.',
  accn='Active congregation; services are open to all, the church\'s own page says. Downtown street parking not checked.',
  hours='Sundays 8:30, 9:45 and 11:01 a.m.',
  links=[L('Waymarking: First United Methodist Church marker text','https://www.waymarking.com/waymarks/WMD1X_First_United_Methodist_Church'),L('First United Methodist Church: Sanctuary grand reopening (2025)','https://firstchurchsf.squarespace.com/events/2025/3/30/sanctuary-grand-reopening'),L('First United Methodist Church of Sioux Falls','https://firstchurchsf.squarespace.com/')],
  brick='?',arch='John Chapman',archw='South Dakota marker text (Waymarking): the 1913 church was "designed by architect and member John Chapman".'),
N('manhanset-chapel-shelter-island','Manhanset Chapel (Mechanics\' Hall)','Shelter Island','nyc','worship','standing',41.06825,-72.33576,'site','view','drive','','1890',
  'A small nondenominational chapel built in 1890 on the grounds of the Manhanset House hotel and moved here in 1924, when the Junior Order of United American Mechanics used it as their hall. The Osofsky family gave it to the Shelter Island Historical Society in 1986, which restored it to its look of 1924; in 2011 Randy Osofsky and her husband Stephen Kessler bought it back to use as an arts and events space (Wikipedia). It was listed on the National Register in 1997.',
  'A modest frame Gothic Revival chapel: a gabled nave, a square tower set into the front, a lower gabled chancel and a rear entrance wing (Wikipedia, from the Register form). Interior not checked.',
  'A hotel chapel that moved and became a lodge hall.',
  accn='At 24 North Ferry Road. Privately owned arts and events space: look from the road. Parking not checked.',
  links=[W('Manhanset Chapel'),L('National Register record 97000979','https://npgallery.nps.gov/AssetDetail/NRIS/97000979')],
  brick='?',arch='Wasburn, Beale & Co.',archw='National Register record and Wikipedia infobox: "Wasburn, Beale & Co., Architects" (spelling as given there).'),
]
PIN_NOTES={
 'kwinitsa-station-prince-rupert':'OpenStreetMap\'s point for Kwinitsa Station Museum on the waterfront; on the aerial the ring is on a small building on the shore beside the tracks.',
 'strathcona-fire-hall-no-1-edmonton':'Address lookup of 10322 83 Avenue NW. On the aerial the ring takes in the corner of the block; the small hall could not be picked out with certainty, so the pin marks the site.',
 'brookside-cemetery-winnipeg':'Wikipedia\'s coordinate for the cemetery as a whole; on the aerial it falls among trees and paths inside the grounds.',
 'schuyler-lake-stone-church':'Address lookup of 7378 State Route 28, the Register address; the state marker stands about 10 m away. On the aerial the ring is on a building at the road junction.',
 'first-methodist-episcopal-sioux-falls':'The position given for the South Dakota marker that says the 1913 church was dedicated on this site; on the aerial the ring is on a large church with a round dome.',
 'manhanset-chapel-shelter-island':'Address lookup of 24 North Ferry Road; on the aerial the ring is on a small building set back from the road.',
}
