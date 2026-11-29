# id_hqwn: Idaho: a scatter of Register buildings across the state
state: Idaho
region: id
date: 2026-11-29
places: 10
file: data_id_hqwn.py

## What this batch is
Ten National Register buildings spread over Idaho (Latah, Custer, Idaho, Valley and Bear Lake counties), taken from the Register gap list for the state, which had the fewest places of any state when drawn. Sources: the Park Service record and nomination form for each (tools/form.py), Wikipedia (tools/wiki_raw.py), and web search results quoting the Idaho Heritage Trust and cinema listings. Not checked: whether any building is open or in what use now (hours are '?' for the two entered as open), current owners, interiors, whether the Carey Dome lookout is staffed. Pins are the Register points seen on the aerial; six are marked site because the building could not be told apart (Clayton, Georgetown, Juliaetta, Challis, Mackay, Gold Point). Pictures: Juliaetta and Challis from Commons; Clayton has none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hotel Bovill | Bovill, ID (46.86095, -116.39639) | Register form 1994: wood hotel and store of 1903-1911, vacant and dilapidated then | Whether it still stands |
| Kenworthy Theatre | Moscow, ID | 1926 theatre, Register 2001 (NPS lists style as Modern Movement) | Style check against the no-modernism rule; hours |
| Bethany Memorial Chapel | Kendrick, ID (46.66432, -116.62374) | Latah County Register listing 79000798 | Form not read |
| Warren Guard Station | Warren, ID (45.26701, -115.67207) | Register 94000271 | Form not read |

## Tips
- tools/choose.py --thinnest did not exist; the plain listing sorts regions, and the claim chose Idaho (82 places).
- tools/app_smoke.js cannot test the hosted build; tools/smoke.js with a server on dist/ does.
- The Mackay and Rice Meetinghouse forms in the kept text are photo captions only; Wikipedia gave the description.
