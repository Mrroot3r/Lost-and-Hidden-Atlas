# leads_mcga: Leads: three Erie houses, a Lancaster market house and a Queenston printery
state: Ontario, Pennsylvania
region: on, pae, paw
date: 2026-12-07
places: 5
file: data_leads_mcga.py

## What this batch is
A scheduled leads run that took twelve leads from `leadq.py next 12` and settled eleven: 3 added (5 places), 1 on the map, 2 gone, 1 dropped, 4 nosource, 0 later. Richmond Hill at Livingston, New York, was not reached and stays in the queue. Added: the Dickson Tavern (1815), the Pierre S. V. Hamot House (1827–31) and the Watson-Curtze Mansion (1891–92) in Erie, from one lead row that named all three; the Eastern Market house in Lancaster (1883, a video name); and the Mackenzie Printery at Queenston (a note's lead). Sources: the Park Service's records through `form.py` (none of the three Erie forms is digitised), Wikipedia through `wiki_raw.py`, the Erie Reader, Clio and SAH Archipedia (these two read with the web fetch tool), the Hagen History Center's own page for the mansion's hours, the City of Lancaster and Lancaster Streetscape, Niagara Parks, Stones of Rebellion and an HMdb marker. Every pin is an address or OpenStreetMap point looked at on the aerial; the Hamot House could not be picked out among the hospital buildings and is `site`. Not checked: red brick for four of the five (left `?`; only the Watson-Curtze picture settles it, brownstone), parking everywhere, the printery's daily times (Niagara Parks gave only the May–October season and said it was closed), and admission at the Hagen History Center. The Hamot House's address differs: 302 French Street (Park Service) and 305 (Clio); the entry says both and is `conf='mixed'`.

Outcomes and hesitations:
- Old Noxubee County Jail of 1870 and the older jail: closed as onmap (`old-noxubee-county-jail-1870-macon`). The lead's "older jail" is in fact the newer one: the Register listing 79001333, "Old Noxubee County Jail", is the 1907 Romanesque jail at 209 Monroe Street (William S. Hull, built by Pauly Jail Company), which its 1979 form says was vacant. It is not on the map; see Leads.
- Erie Extension Canal locks: gone. The Hagen History Center's blog says Lock 10 at Sharpsville is the only lock left; that lock is not on the map (see Leads).
- Southeast Greyhound Line Building, Lexington: dropped. Its Register form classes it Modern Movement: Moderne and describes a plain garage; a judgement call under the rule against modernist buildings.
- Janesville YMCA (1895): nosource. The YMCA that the state inventory describes, at 54 South Franklin Street, is of about 1925; no 1895 building was found.
- Bay City Michigan Central depot, Lowery Mill Creek bridge, Denver's first cabin: nosource (no source places or describes the building).
- The Erie lead also named the West 21st Street Historic District, which was not written up.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Old Noxubee County Jail (1907) | Macon, MS, 209 Monroe Street (Register point 33.1061, -88.5606) | Register form 79001333 (1979): T-shaped two-storey brick Romanesque jail of 1907 by William S. Hull, built by Pauly Jail Company; county-owned and vacant then | Whether it stands today and who owns it; a look at the aerial |
| Erie Extension Canal Lock 10 | Sharpsville, Mercer County, PA | Hagen History Center blog: the only remaining lock of the canal, with a walking trail through it | The owner's page, a coordinate and parking |
| West 21st Street Historic District | Erie, PA (Register point 42.1144, -80.0803) | On the county Register list (90000418) | Sources read and a pin |

## Tips
- The Park Service form for many Erie County, Pennsylvania listings is not digitised; Wikipedia plus Clio and SAH Archipedia (through the web fetch tool) carried the entries.
- `photo_find.py look` on a name like "Eastern Market" offers only Washington, D.C. and Melbourne pictures; a place-name-only match is worth skipping fast.
