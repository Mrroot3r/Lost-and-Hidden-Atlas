# December 7, 2026: five places taken from the leads queue (three Erie houses from a note's Register-list lead, a
# market house named in a Lancaster video, and a Queenston printery from a note's lead), each checked in sources
# opened for this batch: the Park Service's records, Wikipedia, the Erie Reader, Clio and SAH Archipedia for the Erie
# houses and the Hagen History Center's own page for the mansion's hours; the City of Lancaster and Lancaster
# Streetscape for the market; Niagara Parks, Stones of Rebellion and an HMdb marker for the printery. Nothing comes
# from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_mcga','label':'Leads: three Erie houses, a Lancaster market house and a Queenston printery','added':'2026-12-07 11:51'}

PLACES=[
N('dickson-tavern-erie','Dickson Tavern (Perry Memorial House)','Erie','paw','hotel','standing',42.13376,-80.08622,'exact','view','drive','','1815–',
  "The oldest building in the city of Erie: a three-storey tavern that William Himrod built in 1815 for John Dickson, at the corner of Second and French Streets. Dickson called it the Exchange Coffee House and held summer banquets there, one of them for Lafayette on June 9, 1825. It became a house after 1841, when an addition in the Greek Revival manner was put on; the city bought it in 1924 and ran it as the Perry Memorial House museum until 2004. It then stood empty until an architecture firm, Kidder Wachter, bought it in 2009 and made it its office.",
  look="The Federal front of 1815 with its evenly spaced windows on the north, and the less regular Greek Revival addition on the south (Wikipedia). SAH Archipedia describes the walls as a narrow clapboard skin. Long-told stories of Underground Railroad tunnels under it have been disputed. It is an office: interior not checked.",
  hook="Erie's oldest building, where Lafayette dined in 1825, is now an architect's office.",
  accn="Privately owned office of Kidder Wachter Architecture & Design at 201 French Street (Erie Reader). Look from the sidewalks of French Street and East Second Street, across from the UPMC Hamot hospital. Street parking, not checked.",
  links=[L('National Register record: Dickson Tavern','https://npgallery.nps.gov/AssetDetail/NRIS/89002256'),
         W('Dickson Tavern'),
         L('Erie Reader: The Dickson Tavern, Erie\'s oldest building','https://www.eriereader.com/article/the-dickson-tavern-eries-oldest-building'),
         L('SAH Archipedia: Dickson Tavern','https://sah-archipedia.org/node/17380')],
  conf='',brick='?',hours='',
  arch='William Himrod',archw="National Register record (architect: Himrod, William); Wikipedia: built in 1815 by William Himrod and owned by John Dickson.",
  th=None,thn=None),
N('hamot-house-erie','Pierre S. V. Hamot House','Erie','paw','landmark','standing',42.13269,-80.08594,'site','view','drive','','1827–1831',
  "A two-storey brick house of a plain Federal kind, built between 1827 and 1831 for Pierre S. V. Hamot, with a rear wing of the 1870s, on a Pennsylvania bluestone foundation. Wikipedia and Clio call it the earliest brick house left in Erie. The Second Century Foundation bought and rehabilitated it, and it was listed on the National Register in 1991.",
  look="A low-roofed two-storey brick house with a later rear wing (Wikipedia). Clio says it holds offices of the Hamot Health Foundation. Interior not checked. The Park Service record gives the address as 302 French Street and Clio as 305 French Street; the pin is on 302.",
  hook="Erie's oldest brick house, a block from its oldest building.",
  accn="Offices (Clio: the Hamot Health Foundation), not a museum. Look from the French Street sidewalk, a block south of the Dickson Tavern. Street parking, not checked.",
  links=[L('National Register record: Hamot, Pierre S. V., House','https://npgallery.nps.gov/AssetDetail/NRIS/91001707'),
         W('Pierre S. V. Hamot House'),
         L('Clio: Pierre S. V. Hamot House','https://theclio.com/entry/117059')],
  conf='mixed',brick='?',hours='',
  arch='Peter Growotz',archw="National Register record (architect: Growotz, Peter).",
  th=None,thn=None),
N('watson-curtze-mansion-erie','Watson-Curtze Mansion','Erie','paw','landmark','standing',42.12674,-80.09374,'exact','open','drive','','1891–1892',
  "A 24-room brownstone mansion in the Richardsonian Romanesque manner, built in 1891–92 to designs by the Buffalo firm Green & Wicks for Harrison F. Watson, a paper manufacturer. Frederic F. Curtze, president of the Erie Trust Company, bought it in 1923 and lived there until his death in 1941, when his family gave it away and it became a museum. The Erie County Historical Society owns it and shows it as part of its Hagen History Center campus on West Sixth Street.",
  look="A three-and-a-half-storey brownstone house with a short tower, carved tympanum and deep-set windows; inside, by Wikipedia's account, carved and pierced woodwork, mosaics, stained glass, twelve fireplaces, a solarium and Tiffany light fittings. A carriage house of the Watsons' stands on the grounds.",
  hook="A paper baron's brownstone, with Tiffany fittings, open as Erie's history museum.",
  accn="Owned by the Erie County Historical Society and shown as part of the Hagen History Center, 356 West Sixth Street (the History Center's own page). Hours from that page; admission not checked. Street parking on West Sixth Street, not checked.",
  links=[L('National Register record: Watson-Curtze Mansion','https://npgallery.nps.gov/AssetDetail/NRIS/83002244'),
         W('Watson-Curtze Mansion'),
         L('Hagen History Center: Erie campus','https://eriehistory.org/visit/erie-campus')],
  conf='',brick='no',hours='Tuesday to Saturday 10 a.m. to 5 p.m., Sunday noon to 5 p.m.',
  arch='Green & Wicks',archw="National Register record (architects: Green & Wicks); Wikipedia: designed by the Buffalo firm Green & Wicks and built 1891–1892.",
  th=None,thn=None),
N('eastern-market-lancaster-pa','Eastern Market','Lancaster','pae','civic','standing',40.03847,-76.29891,'exact','view','drive','','1883–1927',
  "A farmers' market house built in 1883 to serve the east end of Lancaster, designed by John H. Evans, often called the city's first architect. It is Lancaster's only market house in the Second Empire style. The market closed in 1927; the building now holds offices, today those of Tenfold, a housing nonprofit.",
  look="A bell-curved mansard roof on a three-storey corner tower, the mark of the Second Empire style (City of Lancaster). It is offices: interior not checked.",
  hook="Lancaster's other market house, closed since 1927, still wears its mansard tower.",
  accn="Offices of Tenfold at 308 East King Street (Lancaster Streetscape). Look from the East King Street sidewalk, four blocks east of Penn Square. Street parking, not checked.",
  links=[L('City of Lancaster: Eastern Market','https://cityoflancasterpa.gov/eastern-market'),
         L('Lancaster Streetscape: 308 East King Street','https://www.lancasterstreetscape.com/308eastkingstreet')],
  conf='',brick='?',hours='',
  arch='John H. Evans',archw="Lancaster Streetscape: the architect was John H. Evans.",
  th=None,thn=None),
N('mackenzie-printery-queenston','Mackenzie Printery','Queenston','on','landmark','standing',43.16222,-79.05371,'exact','open','drive','','1823–',
  "The house in Queenston where William Lyon Mackenzie, later first mayor of Toronto and leader of the rebellion of 1837, lived in 1823–24 and began printing his newspaper, the Colonial Advocate, on May 18, 1824, before he moved to York in November 1825. The house standing now is a reconstruction, opened as a museum in June 1938 by Prime Minister William Lyon Mackenzie King. Since 1990 Niagara Parks and volunteers have run it as a working printing museum.",
  look="A restored Georgian house (Niagara Parks) with two of the honey locust trees Mackenzie planted still outside. Its doorstep stone reads 'Home of William Lyon Mackenzie - the Birthplace of Responsible Government' (Stones of Rebellion). Inside: a working Linotype and eight heritage presses, among them the Louis Roy press of about 1770, which Niagara Parks calls Canada's oldest printing press. The house is a reconstruction of 1938, not the house of 1823.",
  hook="Where Upper Canada's radical newspaper was first printed, with Canada's oldest press inside.",
  accn="Run by Niagara Parks at 1 Queenston Street, Queenston. Open in season, May to October; adult admission $8 (Niagara Parks page, which said it was closed for the season). Daily times not checked.",
  links=[L('Niagara Parks: Mackenzie Printery','https://www.niagaraparks.com/visit/heritage/mackenzie-printery/'),
         L('Stones of Rebellion: Mackenzie Heritage Printery','https://stonesofrebellion.ca/Mackenzie_Heritage_Printery_text.html'),
         L('HMdb: Home of William Lyon Mackenzie','https://www.hmdb.org/m.asp?m=277476')],
  conf='',brick='?',hours='May to October; times not checked',
  th=None,thn=None),
]

PIN_NOTES={
 'dickson-tavern-erie':'Address lookup of 201 French Street, Erie; on the aerial it falls on a small building on the corner of Second and French Streets.',
 'hamot-house-erie':'Address lookup of 302 French Street, Erie (the Park Service address). On the aerial the point lies at the edge of a parking lot among the hospital buildings and the house cannot be picked out with certainty, so the pin marks the block.',
 'watson-curtze-mansion-erie':'Address lookup of 356 West Sixth Street, Erie; on the aerial it falls on the mansion with its red roof.',
 'eastern-market-lancaster-pa':'Address lookup of 308 East King Street, Lancaster; on the aerial it falls on the corner building.',
 'mackenzie-printery-queenston':'OpenStreetMap: the museum at 1 Queenston Street; on the aerial it falls on a house among the trees.',
}
