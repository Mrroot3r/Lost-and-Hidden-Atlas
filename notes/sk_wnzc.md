# sk_wnzc: Saskatchewan: stone churches and schools, hotels, water towers and small-town landmarks
state: Saskatchewan
region: sk
date: 2026-12-02
places: 11
file: data_sk_wnzc.py

## What this batch is
The sixth Saskatchewan batch: eleven places from the Canadian Register of Historic Places (historicplaces.ca place pages, read with page.py at 3 to 4 second pauses) picked from Wikipedia's list of historic places in Saskatchewan: Heward, Yellow Grass, Shaunavon, Kerrobert, Maple Creek, Gravelbourg (two), Kamsack, Harris, Wapella and Whitewood. Museum and theatre hours come from the town or museums-association pages a web search returned (Kamsack's town page and the museums listing disagree; both are given). Pins are the Register's points except Wapella's, which fell on grass and was moved onto the hotel. Not checked: owners, parking, interiors, current use of most buildings; brick colour where the Register gives none (brick='?'). Pictures: two found on Commons (Kerrobert tower, Gaiety Theatre); the rest have none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Kristiania Lutheran Church | Atwater, SK | Register id 6611: wood church of 1920 rebuilt after a tornado. The Register point (50.7783, -102.226) falls in open fields; Wikipedia's coordinate for Atwater village (50.46, -102.13) looks wrong too | Where the church stands in the village |
| Girvin Pump House | Girvin, SK | Register id 4215: red wooden pump house of 1906 | A pin: the Register point fell among trees and the pump house could not be told apart on the aerial |
| Old Brick School | Dundurn, SK | Register id 5567: brick school of 1916 with bell tower, 300 Third Avenue | Which building on the school lot it is; the Register point fell on a small shed |
| Elrose Brick School, Hudson Bay School | Elrose, Hudson Bay, SK | Register ids 7845 and 3788, both read | Pins not checked on the aerial |

## Tips
- historicplaces.ca pages read well at 3 to 4 second pauses; the description sits between "Description of Historic Place" and "Character-Defining".
- Register points in small Saskatchewan towns are often off by 30 to 60 m or in a field: look at a 150 m `look.py` tile before trusting one, and drop the place if no building can be told from the aerial.
- `smoke.js` needs the address of a local server first (`node tools/smoke.js http://localhost:8766/web/ <id>`), not just a place id.
