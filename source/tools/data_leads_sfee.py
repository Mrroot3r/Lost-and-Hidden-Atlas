# December 4, 2026: six places taken from the leads queue (names heard in walk-through videos and one note's lead),
# each checked in sources opened for this batch: Wikipedia and the cathedral's own visiting page for Christ Church
# Cathedral; the City and County of Denver's building page and SAH Archipedia for the City and County Building;
# Wikipedia (citing the Parks Canada directory of federal heritage designations) for the Montreal Clock Tower; the
# Park Service's record and Wikipedia for the William Byrd Hotel; Historic Fort Worth's survey page, Wikipedia and a
# Bluffton University page on Cowtown Moderne for Fort Worth's 1930 central fire station; the museum's own pages, the
# Canadian Register statement for the courthouse and Waymarking for Touchstones Nelson. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_sfee','label':'Leads: six city landmarks from the video names','added':'2026-12-04 00:49'}

PLACES=[
N('christ-church-cathedral-new-orleans','Christ Church Cathedral','New Orleans','la','worship','standing',29.93023,-90.08786,'exact','open','drive','','1886–',
  "The seat of the Episcopal Bishop of Louisiana, and the congregation that Wikipedia calls the first non-Roman Catholic church founded anywhere in the Louisiana Purchase (1803). Its first three churches stood downtown on Canal Street; as members moved uptown the parish bought this corner of St. Charles Avenue and Sixth Street, and the cornerstone of the present Gothic church was laid on June 10, 1886, to a design by Lawrence B. Valk of New York. A chapel to match, by the New Orleans architect Thomas Sully, was added in 1889, and offices and a parish hall in the same Gothic manner from 1959 (Freret and Wolf).",
  look="A Gothic Revival cathedral on the St. Charles Avenue streetcar line, with Thomas Sully's matching chapel of 1889 beside it. Services are open to all (the cathedral's visiting page). What survives inside (glass, woodwork) not checked.",
  hook="The oldest Protestant congregation in the Louisiana Purchase, in an 1886 Gothic church.",
  accn="An active Episcopal cathedral at 2919 St. Charles Avenue, at Sixth Street; the St. Charles streetcar stops on the avenue. Service times from the cathedral's own visiting page, read December 2026; whether it opens outside services was not checked. Street parking, not checked.",
  links=[W('Christ Church Cathedral (New Orleans)'),L('Christ Church Cathedral: I\'m visiting','https://cccnola.org/im-visiting/')],
  conf='',brick='?',hours='Sunday 10 a.m. and 6 p.m.; Monday to Friday 12:15 p.m. (in the chapel)',
  arch='Lawrence B. Valk',archw="Wikipedia: the present church 'was designed by architect Lawrence B. Valk of New York'; the 1889 chapel by Thomas Sully, the 1959 additions by Freret and Wolf.",
  th=None,thn=None),
N('denver-city-and-county-building','Denver City and County Building','Denver','co','civic','standing',39.73920,-104.99087,'exact','open','walk','','1932–',
  "Denver's city hall, at the west end of Civic Center Park facing the State Capitol, opened in 1932 and was the grandest work of Mayor Robert Speer's City Beautiful plan (SAH Archipedia). A coalition of 39 local architects, the Allied Architects, drew it; it was kept low so the Capitol keeps its view of the mountains. It holds the mayor's office, the City Council's chamber and county and district courtrooms.",
  look="A curved Beaux-Arts Neoclassical front of granite (Cotopaxi granite at the base, Georgia granite above) with a columned portico, bronze doors and a slender clock and carillon tower with a gold eagle, given in Speer's memory by his widow. SAH Archipedia says the inside has eleven kinds of marble. The building has been lit with coloured lights every Christmas since 1932.",
  hook="Denver's 1932 city hall, built to face the Capitol across the park.",
  accn="Owned by the City and County of Denver, 1437 Bannock Street. The city's page, read December 2026, says the public enters on Bannock Street and 14th Avenue through security screening, and gives a self-guided walking tour. Paid street parking and garages round Civic Center, not checked.",
  links=[W('Denver City and County Building'),L('City and County of Denver: City and County Building','https://denvergov.org/Community/Parks-and-Public-Spaces/City-Venues-and-Buildings/City-and-County-Building'),
         L('SAH Archipedia: City and County Building','https://sah-archipedia.org/buildings/CO-01-DV010')],
  conf='',brick='no',hours='Monday to Friday 7:30 a.m. to 5 p.m. (later on Mondays for City Council); closed weekends',
  arch='Allied Architects',archw="SAH Archipedia: '1932, Allied Architects: Roland L. Linder, Robert K. Fuller, et al.'; the city's page: 'designed by a coalition of 39 leading local architects'.",
  th=None,thn=None),
N('montreal-clock-tower','Montreal Clock Tower (Tour de l\'Horloge)','Montreal (Old Port)','qc','landmark','standing',45.51234,-73.54579,'exact','public','walk','','1919–1922',
  "A white clock tower at the end of a pier in the Old Port, built by the Montreal Harbour Commission from 1919 to 1922 as a memorial to the sailors who died in the First World War; the Prince of Wales began the work in 1919. Wikipedia gives it as 148 feet high with 192 steps, and says the engineer Paul Leclaire of Montreal designed it. It was made a Classified Federal Heritage Building in 1996.",
  look="A Beaux-Arts tower of concrete with four lit clock faces 12 feet across, eagles on its corner piers, and a smaller matching tower joined to it by a curtain wall; a plaque to the sailors is on the north side. Whether the stair is open to climb, and when, was not checked.",
  hook="The Old Port's memorial to the sailors of the First World War.",
  accn="In the Old Port of Montreal; the federal government (Public Works) is its custodian, per Wikipedia. Seen from the quays, open ground. The Old Port's own page for the tower could not be opened when this was written, so hours inside are not checked. Paid parking in the Old Port, not checked.",
  links=[W('Montreal Clock Tower')],
  conf='',brick='no',bcol='none',hours='',
  arch='Paul Leclaire',archw="Wikipedia: 'The actual Clock Tower structure was designed by Montreal engineer, Paul Leclaire.'",
  th=None,thn=None),
N('william-byrd-hotel-richmond','William Byrd Hotel (Hotel Byrd)','Richmond','va','hotel','standing',37.56003,-77.46643,'exact','view','walk','','1925–',
  "An eleven-storey hotel of 1925 on West Broad Street, across from the old Broad Street Station, designed by Marcellus E. Wright Jr. It ran as a hotel until the 1980s, was made into apartments in 1996 and was listed on the National Register the same year; Wikipedia says the apartments are run for low-income older people.",
  look="A steel-framed Classical Revival tower built as base, shaft and top, faced in limestone and buff brick with terra cotta ornament, with a three-storey penthouse on the roof. Apartments: interior not open to visitors.",
  hook="The 1925 hotel that faced Richmond's grand railway station.",
  accn="Private apartments at 2501 West Broad Street; look from the street. Street parking, not checked.",
  links=[W('William Byrd Hotel'),L('Park Service record, NRIS 96001454','https://npgallery.nps.gov/AssetDetail/NRIS/96001454')],
  conf='',brick='no',bcol='buff',hours='',
  arch='Marcellus E. Wright Jr.',archw="Park Service record 96001454: architect 'Wright, Marcellus E., Jr.'",
  th=None,thn=None),
N('central-fire-station-2-fort-worth','Central Fire Station No. 2 and Fire Alarm Signal Station','Fort Worth','tx','civic','standing',32.74858,-97.33520,'exact','view','walk','','1930–',
  "Fort Worth's downtown fire headquarters and signal station, which began work in December 1930 (Wikipedia). It replaced the central fire station of 1899, which stood where the Public Safety and Courts Building is now and was torn down in 1938. Herman Paul Koeppe, chief designer in Wyatt C. Hedrick's office, designed it and R. E. Ball built it (Historic Fort Worth).",
  look="Two Zigzag Moderne buildings of concrete faced in buff Acme brick, with terra cotta trim, brick pilasters capped by cast-stone chevrons, patterned brickwork and a 70-foot siren tower. An old fire bell used at two earlier central stations stands by the main door, on a yoke made of timbers from the 1899 station. Historic Fort Worth says much of the inside has been altered. Whether it is still a working fire station was not checked.",
  hook="Fort Worth's Art Deco fire headquarters with its siren tower.",
  accn="Owned by the City of Fort Worth, 1000 Cherry Street, at Texas Street; look from the sidewalk. Not open to visitors as far as any page read says. Paid parking downtown, not checked.",
  links=[L('Historic Fort Worth: Central Fire Station No. 2 and Fire Alarm Signal Station','https://historicfortworth.org/property/central-fire-station-no-2-and-fire-alarsignal-stationm-cherry'),
         W('Fort Worth Fire Department'),L('Bluffton University: Central Fire Station headquarters (Cowtown Moderne)','https://homepages.bluffton.edu/~SULLIVANM/texas/ftworth/firestation/hedrick.html')],
  conf='',brick='no',bcol='buff',hours='',
  arch='Wyatt C. Hedrick',builder='R. E. Ball',archw="Historic Fort Worth: 'Herman Paul Koeppe, chief designer for the Wyatt C. Hedrick architectural firm, designed the new station building which was erected by contractor R.E Ball'.",
  th=None,thn=None),
N('touchstones-nelson-old-post-office','Touchstones Nelson (old Post Office and Customs House)','Nelson','bc','civic','standing',49.49263,-117.29421,'exact','open','walk','','1902–',
  "Built for the federal post office, customs and inland revenue on a lot the government bought in 1902 at the southeast corner of Ward and Vernon streets, across the corner from the courthouse. The post office moved out (1962 by the museum's page, 1957 by the heritage text quoted on Waymarking) and the city hall moved in; when city hall moved across the street the Nelson Museum, Archives and Gallery took the building, in 2006.",
  look="A Chateauesque and Richardsonian Romanesque building with a corner turret and arches, which the museum says combines granite, Kaslo marble, local common brick and pink brick from Spokane. Inside: museum and local history on the second floor, two art galleries, the archives and a Cold War bunker shown on Saturday tours.",
  hook="A turreted 1902 post office that became Nelson's city hall and now its museum.",
  accn="The Nelson Museum, Archives & Gallery, 502 Vernon Street. Hours and fees from the museum's visiting page, read December 2026: adults $10, seniors $8, under 19 free; free on Thursdays from 4 to 8 p.m.; archives Thursday to Saturday 10 a.m. to 4 p.m.; Cold War bunker tours Saturdays ($14). Street parking, not checked.",
  links=[L('Nelson Museum: the museum and its building','https://nelsonmuseum.ca/museum/'),L('Nelson Museum: visit','https://nelsonmuseum.ca/visit/'),
         L('Canadian Register: Nelson Courthouse (names the old post office beside it)','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=22997'),
         L('Waymarking: Post Office and Customs House, Nelson','https://www.waymarking.com/waymarks/wmH8HA_Post_Office_and_Customs_House_Nelson_BC')],
  conf='mixed',brick='?',hours='Tuesday to Saturday 10 a.m. to 4 p.m., Thursday to 8 p.m.; Cold War bunker Saturdays 11 a.m. to 3 p.m. by tour',
  th=None,thn=None),
]

PIN_NOTES={
 'christ-church-cathedral-new-orleans':'The address point for 2919 St. Charles Avenue from the ArcGIS geocoder, checked on the aerial.',
 'denver-city-and-county-building':'The point the City and County of Denver gives on its page for the building, checked on the aerial.',
 'montreal-clock-tower':'The Wikipedia coordinate, checked on the aerial.',
 'william-byrd-hotel-richmond':'The address point for 2501 West Broad Street from the ArcGIS geocoder, checked on the aerial.',
 'central-fire-station-2-fort-worth':'The address point for 1000 Cherry Street from the ArcGIS geocoder, checked on the aerial.',
 'touchstones-nelson-old-post-office':'OpenStreetMap\'s point for the Nelson Museum Archives & Gallery, 502 Vernon Street, checked on the aerial.',
}
