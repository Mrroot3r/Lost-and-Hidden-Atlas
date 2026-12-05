# December 5, 2026: three places taken from the leads queue, each checked in sources opened for this batch: the
# Park Service's record and Register form, the Kentucky Historical Society's marker page, the Kentucky Atlas and
# Gazetteer and a Kentucky Transportation Cabinet notice of 2021 for Bennett's Mill Covered Bridge; Wikipedia, the
# Grand Lodge of Indiana's library page and the Masonic Library and Museum of Indiana's own page for the Indianapolis
# Masonic Temple; the Park Service's record, the Texas Historical Commission's copy of the Register form, SAH
# Archipedia and a 2017 Waymarking visit for the 1929 Clear Fork bridge. The Masonic Temple was named in a video;
# nothing comes from the video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]

BATCH={'key':'leads_ckqe','label':'Leads: a Kentucky covered bridge, a Masonic temple and a Texas truss bridge','added':'2026-12-05 05:51'}

PLACES=[
N('bennetts-mill-covered-bridge-ky',"Bennett's Mill Covered Bridge",'Greenup County','ky','landmark','standing',38.63056,-82.92694,'site','public','drive','','1855–',
  "A wooden covered bridge over Tygarts Creek, put up about 1855 or 1856 for B. F. Bennett and his brother Pramley so that customers could reach their mill. The Register form says the brothers hid guns in the hills on either side to guard it during the Civil War. It is one of the longest single-span covered bridges in Kentucky and still carries a county road; the state transportation cabinet closed it for a month in 2021 for timber and masonry repairs and erosion work.",
  look="A single wooden span on stone abutments; the Kentucky Atlas says the stone came from a dismantled iron furnace nearby. The 1976 Register form describes unpainted siding weathered silver-gray, board-and-batten sides cut short of the roof for light and air, and saw-toothed portals. Sources disagree on its size and truss: the Register form and the state marker give 195 feet and a Long truss (the form also quotes 159 feet from the state's own measurement), and the Kentucky Atlas gives 159 feet and calls it a Wheeler truss, the only one still standing.",
  hook="Kentucky's long single-span covered bridge, guarded by hidden guns in the Civil War.",
  accn="A public road bridge on Brown Covered Bridge Road (County Road 2125), just off KY 7 about eight miles south of South Shore (Kentucky Transportation Cabinet notice, 2021). The 1976 form gave a 5-ton load limit. Look from the road and its approaches; parking at the ends not checked. A state historical marker stands nearby.",
  links=[W("Bennett's Mill Covered Bridge"),
         L("National Register record: Bennett's Mill Covered Bridge",'https://npgallery.nps.gov/AssetDetail/NRIS/76000892'),
         L("Kentucky Historical Society marker: Bennett's Mill Bridge",'https://history.ky.gov/markers/bennetts-mill-bridge'),
         L('Kentucky Atlas and Gazetteer: Bennetts Mill Covered Bridge','https://kyatlas.com/CoveredBridges/bennetts-mill.html'),
         L("KYTC: Bennett's Mill Covered Bridge to close for repairs (2021)",'https://content.govdelivery.com/accounts/KYTC/bulletins/2fbf555')],
  conf='mixed',brick='no',bcol='none',hours='',
  th=None,thn=None),
N('indianapolis-masonic-temple','Indianapolis Masonic Temple (Indiana Freemasons Hall)','Indianapolis','in','civic','standing',39.77722,-86.15917,'site','open','walk','','1908–',
  "The third Masonic temple built in Indianapolis by the city's lodges and the Grand Lodge of Indiana together: begun in 1908 and dedicated in May 1909, to plans by the Indianapolis firm of Rubush and Hunter. The two earlier temples stood near the Statehouse; the first was pulled down in 1873 and the Hyatt Regency now stands on their corner. This one is still the Grand Lodge's state headquarters and the home of many lodges, and the Masonic Library and Museum of Indiana is on its fifth floor.",
  look="An eight-storey Classical Revival block faced in Indiana limestone, with rows of engaged Ionic columns (Wikipedia). Wikipedia describes an auditorium with two stages, a ballroom, a dining hall and seven lodge rooms, among them a Knights Templar asylum with galleries and a small Red Cross room in Egyptian Revival style with murals and furniture original to the building. The museum on the fifth floor is open to visitors; the lodge rooms were not checked.",
  hook="Seven lodge rooms stacked in a limestone cube, one of them Egyptian.",
  accn="Owned by the Masons; 525 North Illinois Street, at North Street, downtown (Grand Lodge of Indiana's library page). The Masonic Library and Museum of Indiana on the fifth floor is free; donations welcome. Its hours differ between two of its own pages (see Hours), and its summer 2026 notice asks visitors to get in touch a day ahead. Downtown street and garage parking, not checked.",
  hours="Library and museum: Wednesday and Thursday 10 a.m. to 4 p.m., Friday and Saturday by appointment (summer 2026 notice); the Grand Lodge page gives Monday to Friday 10 to 4",
  links=[W('Indianapolis Masonic Temple'),
         L('National Register record: Indianapolis Masonic Temple','https://npgallery.nps.gov/AssetDetail/NRIS/08000193'),
         L('Indiana Freemasons: Library and Museum','https://indianafreemasons.com/library-museum'),
         L('Masonic Library and Museum of Indiana: summer 2026 hours','https://mlmindiana.org/news/summer-2026-hours-at-the-museum/')],
  conf='',brick='no',
  arch='Rubush and Hunter',archw="Wikipedia: designed by the Indianapolis architectural firm of Rubush and Hunter.",
  th=None,thn=None),
N('sh-23-bridge-clear-fork-brazos','State Highway 23 Bridge at the Clear Fork of the Brazos','Fort Griffin','tx','landmark','standing',32.93273,-99.21543,'exact','public','walk','','1929–',
  "A riveted steel Parker through truss of 150 feet with ten concrete approach spans, built in 1929 by the contractors Maney and Alley for the Texas Highway Department on State Highway 23, later U.S. 283, just north of Fort Griffin. SAH Archipedia calls it the earliest and only surviving example of the department's standard Parker through-truss design. The 1996 Register form found it little changed since 1929, apart from approach railings cut down in the late 1940s and a steel beam put in place of the portal bracing; a 1995 rating had made it eligible for replacement.",
  look="The steel truss on concrete piers over the Clear Fork, with its long run of concrete girder approaches. A Waymarking visitor in 2017 reported it closed to cars and open to people on foot only; that has not been checked against the highway department.",
  hook="The last of the Texas Highway Department's standard Parker trusses.",
  accn="Highway land on U.S. 283, 2.3 miles south of the Throckmorton County line and just north of Fort Griffin State Historic Site (Register record; SAH Archipedia). Who maintains the old bridge now and whether it is open on foot is not confirmed: a 2017 visitor's report says pedestrians only. Look from the roadside; do not stop on the highway.",
  links=[L('National Register record: State Highway 23 Bridge at the Clear Fork of the Brazos River','https://npgallery.nps.gov/AssetDetail/NRIS/96001106'),
         L('Texas Historical Commission: Register form (PDF)','https://atlas.thc.texas.gov/NR/pdfs/96001106/96001106.pdf'),
         L('SAH Archipedia: Fort Griffin bridges','https://sah-archipedia.org/node/84899'),
         L('Waymarking: State Highway 23 Bridge (2017)','https://www.waymarking.com/waymarks/WMVG9W_State_Highway_23_Bridge_at_the_Clear_Fork_of_the_Brazos_River_Shackelford_County_TX')],
  conf='mixed',brick='no',bcol='none',hours='',
  builder='Maney and Alley',archw="National Register record (Maney & Alley, et al.; Virginia Bridge & Iron Company); the Register form: Maney & Alley constructed the bridge in 1929 under contract to the Texas Highway Department.",
  th=None,thn=None),
]

PIN_NOTES={
 'bennetts-mill-covered-bridge-ky':"From the Register list's coordinates, as given in Wikipedia; the aerial shows the pin on the covered span over the creek.",
 'indianapolis-masonic-temple':"From Wikipedia's coordinates for the building; the aerial shows the pin on a large flat-roofed block at the corner, taken to be the temple.",
 'sh-23-bridge-clear-fork-brazos':"From a 2017 Waymarking visitor's reading at the bridge; the aerial shows the pin on the old truss over the Clear Fork, just south of and beside the newer highway bridge.",
}
