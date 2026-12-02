# bc_nrtq: British Columbia: a fifth scatter
state: British Columbia
region: bc
date: 2026-12-02
places: 9
file: data_bc_nrtq.py

## What this batch is
Nine places in the interior and on the islands, claimed with `choose.py --thinnest` (British Columbia had 103 places, nearly all in Victoria, Vancouver and the West Kootenay): the courthouses of Nelson, Revelstoke, Kamloops and Fernie, the CPR station at Nelson, the Pandosy Mission at Kelowna, the Last Spike site at Craigellachie, the Chinese cemetery at Cumberland and the heritage farm in Ruckle Park on Salt Spring Island. Sources: Canadian Register statements read with `page.py --all -n 60000` (Nelson, Revelstoke, Kamloops, Pandosy, Cumberland), the City of Fernie's court house page and history sheet (PDF), the Okanagan Historical Society page, BC Parks' Ruckle page, Parks Canada's Eagle Pass record, Wikipedia. Pins are geocoder address points for the courthouses, the station and the mission, checked on the aerial; Ruckle's Wikipedia point fell in woods and was moved with `look.py` and `pix.py` onto the farm buildings (a Commons photograph of the barn is 38 m from the pin). Not checked: hours for the courthouses and the Nelson station, who owns the Nelson and Revelstoke courthouses and the Nelson station, parking, interiors, and the managing body at Craigellachie (its page was not read: the visit detail there comes from a search result and says so). Red brick: Kamloops from the Register, Revelstoke from a photograph on Commons. Fernie's brick is left unset, because the history sheet gives the architect's plans and not what was built. O'Keefe Ranch at Vernon was researched and dropped: it is already on the map as `okeefe-ranch`.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| O'Keefe Ranch, update | Vernon, BC (50.36477, -119.28072) | The ranch's own page says that the city ended its lease, the society is dissolving and it leaves by March 31, 2027; the grounds are open sunrise to sunset, buildings closed | The existing entry `okeefe-ranch` should say so and its hours be changed |
| Ashcroft Manor | Ashcroft, BC (50.71872, -121.32813) | Wikipedia: Cornwall brothers' ranch of 1863, a sod building survives | A source with what stands now, the owner and hours; no Register page found |
| Nelson Touchstones (old post office) | Nelson, BC | The Register statement for the courthouse names it beside the courthouse | Its own Register page, hours |

## Tips
- `historicplaces.ca` pages read at three-second pauses with no resets in this session; a search limited to `allowed_domains` historicplaces.ca finds the page id for a courthouse or station in one try.
- My own list of BC places made from a regex missed `okeefe-ranch`, so the duplicate check at publish time was the one that caught it: run `python3 tools/dupes.py <id>` for every place, not only the doubtful ones, before publishing.
- `photo_find.py look` for a town name such as Nelson fills the sheet with courthouses in other states: pick none quickly.
