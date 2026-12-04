# December 4, 2026: leads from the queue (tools/leadq.py), settled one by one.
# Sources read: Wikipedia (Hilton Milwaukee; New Opera House, Charles Town), Historic Hotels of America's history page and
# OnMilwaukee's tour of the Schroeder Hotel, The Ticker (Traverse City, 2019), e-WV (the West Virginia Encyclopedia).
# Interiors were not visited by any source opened unless the entry says so.
from data_b import N
from data_ma import W
BATCH={'key':'leads_sbjj','label':'Leads settled: Milwaukee, Traverse City and Charles Town','added':'2026-12-04 07:51'}

PLACES=[
N('schroeder-hotel-milwaukee','Schroeder Hotel (Hilton Milwaukee)','Milwaukee','wi','hotel','standing',43.0385,-87.91814,'exact','open','walk','hotels','1928',
  'A 25-storey hotel that Walter Schroeder opened in 1928, designed by Holabird and Roche of Chicago; when it opened it was the tallest hotel in Wisconsin, with 811 rooms. Sheraton ran it from 1965, Ben Marcus bought it in 1972 and renamed it the Marc Plaza, and it has been a Hilton since 1995. A 13-storey addition went up beside it in 2000, and a renovation of rooms, lobby and meeting rooms was under way in 2024 and 2025.',
  look='A plain neoclassical tower outside; inside, a two-storey lobby in the Art Deco manner of the 1920s, with stairs up to the upper lobby, its original chandeliers, and the Empire and Crystal ballrooms. The hotel compares itself with the Palmer House in Chicago, by the same architects at the same time. The rooftop antenna added in 1953 was reported in 2024 as due to come down.',
  accn='A working hotel owned by the Marcus Corporation, at 509 West Wisconsin Avenue; the lobby is the public part. Parking garage at the hotel. Interior after the 2024 to 2025 renovation not checked.',
  links=[W('Hilton Milwaukee'),['Historic Hotels of America: history of the hotel','https://www.historichotels.org/us/hotels-resorts/hilton-milwaukee-city-center/history.php'],['OnMilwaukee: Urban spelunking, Schroeder Hotel','https://onmilwaukee.com/articles/hiltontour']],
  conf='', brick='?', hours='?', arch='Holabird & Roche', archw='Wikipedia, Hilton Milwaukee: "designed by Holabird & Roche"'),

N('hotel-traverse-remnant-traverse-city','Hotel Traverse (lower floors)','Traverse City','mi','hotel','standing',44.76369,-85.6242,'site','view','walk','hotels,burned','',
  'The Hotel Traverse stood on the southwest corner of Front and Union streets, one of the town\'s early hotels. It burned in 1960, and only its bottom two floors were left. In 2019 they held shops and a restaurant.',
  look='A two-storey commercial block on the corner, all that is left of the hotel above it. When it was built is not given by any source read.',
  accn='Private shops on public streets in downtown Traverse City: see it from the sidewalk.',
  links=[['The Ticker: Traverse City\'s hotel scene, then and now (2019)','https://www.traverseticker.com/news/traverse-citys-hotel-scene-then-and-now']],
  conf='', brick='?', hours=''),

N('old-opera-house-charles-town','Old Opera House','Charles Town','wv','civic','standing',39.28996,-77.86077,'exact','open','walk','','1911',
  'A 500-seat theatre built with $50,000 that Annie G. Packette raised in 1910, to designs by T. A. Mullett of Washington, D.C., son of the architect Alfred B. Mullett. It opened on February 11, 1911, with vaudeville, minstrel shows, touring plays and films, and also held town meetings, conventions and church services. It closed in 1948 and was condemned in 1956, then restored by community leaders in the 1970s; it reopened in 1976 and is a live theatre again. Its street front is an older building of the 1890s, once apartments and a tavern with two bowling lanes.',
  look='Red brick with white trim and concrete keystones over the windows, and three sets of double doors into the lobby, which keeps part of its high tin ceiling and a brass rail. The theatre seats 272 downstairs and 60 in a curved balcony, with the original curved rail round the orchestra pit. The downstairs of the front building is an art gallery.',
  accn='Run by the Old Opera House Theatre Company, on North George Street (200 to 204); it stages six main plays a year, a summer family show, a one-act festival and a ballet, and you go in on a show night. Its site lists the shows by date but gave no box office or gallery hours when this was written.',
  links=[W('New Opera House (Charles Town, West Virginia)'),['e-WV: Charles Town Opera House','https://www.wvencyclopedia.org/entries/1046'],['Old Opera House Theatre Company','https://www.oldoperahouse.org/']],
  conf='', brick='yes', bcol='red', hours='Performances by the season, dates on the theatre\'s site', arch='T. A. Mullett', archw='Wikipedia and its Register nomination: "designed by T.A. Mullett of Washington, D.C."'),
]

PIN_NOTES={
'schroeder-hotel-milwaukee':'The Wikipedia coordinate for the hotel, checked on the aerial.',
'hotel-traverse-remnant-traverse-city':'The two-storey building OpenStreetMap maps on the southwest corner of Front and Union streets.',
'old-opera-house-charles-town':'OpenStreetMap\'s outline of the building; Wikipedia\'s coordinate is about 30 m south.',
}
