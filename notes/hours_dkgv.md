# hours_dkgv: the last places waiting for hours: inns, hotels, museums and one Alberta church
state: several (Quebec, PEI, Nova Scotia, New Brunswick, Manitoba, Newfoundland and Labrador, Alberta, Florida, Arizona, Missouri, Wisconsin, Mississippi and others)
region: several
date: 2026-12-05
places: 0
file: hours_dkgv.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only one church was still waiting anywhere (Spasa / Muskalik, near Mundare, Alberta); the rest of the queue was 37 museums, inns, hotels, theatres and public buildings that earlier sessions had already found hard. Twenty-nine were looked up: 9 got hours or visiting terms from the page of whoever runs them, read in the session, with the address on the page checked against the place; 20 are recorded `?`.

Hours recorded:
- Maison Dumulon, Rouyn-Noranda QC: the Musée d'histoire de Rouyn-Noranda's own visit page (191 avenue du Lac). The page's body says Tuesday to Sunday 9 to 5 and its footer says Wednesday to Sunday; both are in the row.
- Tignish Heritage Inn (convent), Tignish PE: the inn's own site (206 Maple St). Reception daily 8 to 8.
- Curtiss Mansion, Miami Springs FL: the mansion's own tour page (500 Deer Run). Tour by appointment only, booked 2 days ahead; no fixed day.
- Corner Brook Public Building NL: the museum's own visit page (2 West Street). Closed for the winter until May 2027; group tours and research by appointment. No days or times given for the season.
- Hotel Magma, Superior AZ: the hotel's own site (100 W Main Street). Tea room and bar weekends 3 to 7.
- Hotel Paulin, Caraquet NB: the hotel's own site (143 boul. St-Pierre Ouest). Its dining room is temporarily closed; no times.
- Schroeder Hotel (Hilton Milwaukee): Hilton's own dining page (509 W. Wisconsin Ave). Café and coffee-shop hours.
- Rialto Building (AC Hotel Kansas City): Marriott's own dining page (906 Grand Boulevard). Breakfast and lounge hours.
- B. S. Ricks Memorial Library, Yazoo City MS: the Yazoo Library Association's own site (310 N Main Street).

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Wonder Cave, Monteagle TN | showcaves.com (a directory) | **Says the cave closed in 1999**; no owner page. The place text calls it a working tourist cave: check |
| Spasa (Muskalik) church, Mundare AB | Eparchy of Edmonton's Mundare parish page | The parish page does not mention this church; no services listed for it |
| Barachois Inn, Rustico PE | the inn's own site | Rooms for guests only; no hours for others |
| Howard Theatre, Washington DC | the theatre's own site | Open only for shows, door times differ per show |
| Elgin Opera House OR | the opera house's own site | Shows by date (A Christmas Carol, December 10-19, 2026); no opening hours |
| Hampton Gaol (library), Hampton NB | NB Public Libraries pages, Fundy region list | **Hampton is not among the Fundy region's libraries**: check whether the library in the gaol still operates |
| Old Washington County Courthouse, St. George UT | wchsutah.org courthouse and home pages | Tours and events mentioned, no schedule |
| Colfax County Courthouse, Springer NM | Colfax County's visitor page | Says only that the town-owned museum opens "during the summer season"; not the owner's page |
| Morrilton Post Office AR | USPS location page 1373801 | Gives lobby hours (Mon-Fri 9-4, Sat 9-12) but no street address, and lists Washington DC offices as "nearby": could not confirm it is this building |
| Manhattan School NV, Kaw City Depot OK, Merridun SC, Avalon Theater ND, Virden Aud MB, Les Cours Mont-Royal QC, Cross Keys House SC, Haus Treuburg NS, Electric Park Pavilion OK, Danish Immigrant Lot NB, SS Nenana AK, Brooks depot ME | own sites would not connect, or only directories and tourism listings were found | No page of their own giving times |

## Left for another session
Not looked up this time (still waiting): Old Lock Pump House MD, Saint-Pierre-Jolys convent museum MB, Selkirk Post Office (arts centre) MB, Circleville School WV, MacDonald Farm NB, Old Yarmouth Academy NS, Oddfellows Home AZ, Lee County Courthouse MS. Earlier sessions had already failed on most of them.

## Tips
- The shell reaches many small own-sites directly (curl), and `hours.py page` prints only lines with clock times; when it prints nothing, read the page's text for "closed for the season" wording before writing `?`.
- The Virden town heritage page (virden.ca/p/proud-heritage) gives the CPR station's hours and St Mary's Anglican's service time, which may help other Virden places.
