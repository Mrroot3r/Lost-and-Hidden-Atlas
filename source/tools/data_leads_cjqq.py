# December 10, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: the William Brinton 1704 House near Chadds Ford; the former Worcester YWCA on Chatham Street;
# the Merchants Bank in Vancouver; the Blackfoot depot (Idaho Potato Museum); the Story Mansion in Bozeman.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_cjqq','label':'Leads settled: a 1704 stone house, a Worcester YWCA, a Vancouver bank, an Idaho depot, a Bozeman mansion','added':'2026-12-10 16:57'}

PLACES=[
N('william-brinton-1704-house','William Brinton 1704 House','Chadds Ford Township','pae','landmark','standing',39.89615,-75.56062,'site','open','drive','','1704',
  "William Brinton the younger, known as William the Builder, built this stone house in 1704, and his family lived in it for more than 150 years until it was sold in 1860. A serpentine stone wing was added in 1881; Brinton descendants bought the house back in 1947, and in the 1950s the architect G. Edwin Brumbaugh took off that wing and the other later trimmings to bring it back to its first form. It was one of fourteen houses standing on the ground of the Battle of Brandywine in 1777, and it became a National Historic Landmark in 1967.",
  look="A two-storey house of locally quarried stone laid in courses of uneven height, with walls 22 inches thick, a steep roof, pent eaves over the ground-floor windows on the north and south sides and a brick chimney on the outside of each end wall. The leaded diamond-pane windows are reproductions; most of the original floors are still in use. It is a house museum shown by tour.",
  hook='A 1704 Quaker stone house that a later owner dressed up and a descendant stripped back.',
  accn="Owned and shown by the Brinton Association of America, 21 Oakland Road, West Chester, on the east side of Oakland Road south of Brinton's Bridge Road. Admission $10 for adults, $5 for children 12 and under, $8 for members, and off-season visits by arrangement, as the house's own site gives them. Brinton Run Preserve is across the street. Parking not checked.",
  links=[W('William Brinton 1704 House'),L('Brinton 1704 House Museum (Brinton Association of America)','https://www.brintonfamily.org/')],
  brick='?',hours='May to October: Saturdays and Sundays 1 to 5 p.m.'),

N('worcester-ywca-chatham-street','Worcester YWCA (former), Chatham Street','Worcester','worc','inst','standing',42.26211,-71.80373,'site','view','walk','','1892–1963',
  "The Young Women's Christian Association of Worcester, founded in 1885, built its home on this lot in 1892 and grew it to three joined buildings: Stephen C. Earle's Romanesque Revival building of 1892, the Education Building of 1915 by George H. Clemence, with a two-storey gymnasium, a bowling alley and later a swimming pool, and the Administration Building of 1925 by Frost, Chamberlain and Edwards, which mixed Classical Revival with Romanesque details to match the first one. The YWCA served working women here until 1963, when it moved to a new building. In 1964 the 1892 building was cut down to a one-storey parking structure. The two later buildings became 24 apartments in 2018 to 2021, and the group was listed on the National Register in 2023.",
  look="The 1915 Education Building on Chase Court and the 1925 Administration Building on the corner of Chatham Street and Chase Court, both Classical Revival, and the one-storey remnant of the 1892 building used for parking. Apartments; interior not open.",
  hook="A six-storey clubhouse for Worcester's working women, with a pool that doubled the membership.",
  accn="Private apartments at 6 Chatham Street, one block west of Main Street downtown; look from Chatham Street, High Street and Chase Court. Street parking and downtown garages.",
  links=[W('YWCA of Central Massachusetts'),L('Massachusetts Historical Commission: meeting minutes of June 14, 2023 (the Worcester YWCA nomination)','https://www.sec.state.ma.us/divisions/mhc/download/meetingminutes/FINAL-June-14-2023-meeting-minutes.pdf')],
  brick='?',arch='Stephen C. Earle; George H. Clemence; Frost, Chamberlain and Edwards',archw="Massachusetts Historical Commission minutes, June 14, 2023: the 1892 building by Stephen C. Earle, the 1915 Education Building by George H. Clemence, the 1925 Administration Building by Frost, Chamberlain & Edwards"),

N('merchants-bank-vancouver','Merchants Bank (Montreal Merchants Bank, Vancouver branch)','Vancouver','bc','civic','standing',49.28180,-123.10474,'site','view','walk','','1912–1913',
  "The first Vancouver branch of the Merchants Bank of Canada, of Montreal, a Beaux-Arts bank of 1912 to 1913 by the architects Somervell and Putnam. Its fireproof steel frame was made to carry seven storeys that were never built, and the bank moved its office west along Hastings Street when the financial district did. The odd shape of the building follows the Canadian Pacific tracks that once cut across the street grid here; when they were taken up in the 1930s the ground in front became a park, today's Pigeon Park. The building has since been restored.",
  look="A Beaux-Arts bank on an odd-shaped lot at Carrall and West Hastings Streets, with a sandstone front carved on the spot. Interior not checked.",
  hook='A bank built to be seven storeys that stopped at the first.',
  accn="Privately owned, at 1 West Hastings Street and 369 Carrall Street, facing Pigeon Park on the edge of Gastown; protected by the City of Vancouver. Look from the street and the park. Street parking.",
  links=[L('Vancouver Heritage Foundation, Heritage Site Finder: Merchants Bank','https://www.heritagesitefinder.ca/location/1-w-hastings-st-vancouver-bc'),L("Canada's Historic Places: Merchants Bank",'https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=1518')],
  brick='?',arch='Somervell and Putnam',archw="Vancouver Heritage Foundation's Heritage Site Finder, which prints the name as 'Someroell and Putnam'",conf='mixed'),

N('blackfoot-railway-depot-id','Blackfoot Railway Depot (Idaho Potato Museum)','Blackfoot','id','rail','standing',43.18956,-112.34364,'exact','open','walk','','1912–1913',
  "The Oregon Short Line, a Union Pacific company, built this depot from October 1912 to August 15, 1913, in the Craftsman style, as the National Register record gives it. It was listed on the Register in 1974. When Union Pacific gave the building to the city, a group from Blackfoot's potato trade made it into the Idaho Potato Museum, which had a trial opening in the summer of 1988 and opened to visitors in 1989; the old baggage room became the Potato Station Café in 2016.",
  look="The 1912 to 1913 depot on Northwest Main Street, a museum of the potato inside. Interior not checked beyond that.",
  hook='A Union Pacific depot that became a museum of the potato.',
  accn="The Idaho Potato Museum, 130 Northwest Main Street, Blackfoot. Opening hours and admission not checked: the museum's own site could not be opened when this was written.",
  links=[W('Idaho Potato Museum'),L('National Register record: Blackfoot Railway Depot (74000731)','https://npgallery.nps.gov/AssetDetail/NRIS/74000731')],
  brick='?',hours='?'),

N('story-mansion-bozeman','Story Mansion (T. Byron Story Mansion)','Bozeman','mt','landmark','standing',45.67078,-111.03953,'site','open','walk','','1910',
  "Built in 1910 for T. Byron Story, son of the cattle baron Nelson Story, his wife Katherine Ferris and their five children, to the design of C. S. Haire, who drew on the Queen Anne, Shingle and Tudor Revival styles. The 22-room house of about 9,000 square feet cost an estimated $50,000 and fills a whole block, one of three Montana mansions that do. Money troubles after the First World War made Story sell it in 1922 to the Sigma Alpha Epsilon fraternity, which kept it until 2003. It now belongs to the City of Bozeman.",
  look="Steep roofs, a porch, a half-round tower and a carriage entrance under cover; a foundation of Bridger Canyon stone, a ground floor of brick from Hebron, North Dakota, and shingles and false half-timbering above, with the carriage house. The Friends of the Story Mansion show the first floor on their monthly open house.",
  hook="A cattle baron's son's mansion that spent 81 years as a fraternity house.",
  accn="Owned by the City of Bozeman, which rents it for events through Bozeman Parks and Recreation (406-582-2290), at 811 South Willson Avenue by West College Street, in Story Mansion Park. The free open house and tour of the first floor are run by the Friends of the Story Mansion, as their events page gives them. Street parking.",
  links=[L('HMdb: Byron Story Mansion (Montana Historical Society marker)','https://www.hmdb.org/m.asp?m=192236'),L('Friends of the Story Mansion: events','https://friendsofthestory.org/current-events/')],
  brick='?',arch='C. S. Haire',archw='The Montana Historical Society marker at the house (HMdb 192236): designed by architect C. S. Haire',hours='First Sunday of each month, noon to 2 p.m. (free open house)'),

]

PIN_NOTES={
 'william-brinton-1704-house':'The ArcGIS geocoder for 21 Oakland Road, West Chester; Wikipedia gives 39.89639, -75.56111. The aerial shows the house inside the ring.',
 'worcester-ywca-chatham-street':'The ArcGIS geocoder for 6 Chatham Street, Worcester; the Register list point is 42.2620, -71.8039. The aerial shows the building on the corner inside the ring.',
 'merchants-bank-vancouver':'The geocoder for 1 West Hastings Street, which it names Merchants Bank; on the satellite picture the pin falls among the trees of Pigeon Park in front of the bank, so it marks the site.',
 'blackfoot-railway-depot-id':'The ArcGIS geocoder for 130 NW Main Street, Blackfoot; the Register list gives 43.1894, -112.3431. The satellite picture shows the depot under the pin beside the tracks.',
 'story-mansion-bozeman':'The ArcGIS geocoder for 811 South Willson Avenue; the marker is at 45.67072, -111.03907. The satellite picture shows the mansion in the middle of its block under the pin.',
}
