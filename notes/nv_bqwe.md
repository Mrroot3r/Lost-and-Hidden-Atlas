# nv_bqwe: Nevada: Washoe County ranches, a bottling plant, a church and a stone cottage
state: Nevada
region: nv
date: 2026-12-03
places: 9
file: data_nv_bqwe.py

## What this batch is
Nine places in Washoe and Carson City counties, all National Register listings the Atlas lacked (from `tools/gaps.py nv "Washoe"`): Frey Ranch, Twaddle–Pedroli Ranch, the Rainier bottling plant, the California Building in Idlewild Park, the old Immaculate Conception Church in Sparks, the Newlands Home, the Field Matron's Cottage, Old Winters Ranch and the Raycraft Ranch (first flight in Nevada). Sources: Register records and forms (`tools/form.py`), Wikipedia (`tools/wiki_raw.py`) and one web search for the Peavine marker. Pins were looked at on the Esri aerial (no LiDAR; this is town and valley ground). Three pins were off: Twaddle–Pedroli's Register point is an empty field (moved onto the barn group in Wilson Commons Park), Immaculate Conception's is a vacant lot (moved to the building beside it), Raycraft's lies on a golf course so the place is marked traces, area. Winters Mansion's house could not be picked out on the aerial (area). Not checked: hours, ownership of the Twaddle–Pedroli, Winters and Raycraft sites, interiors, whether the old Sparks church is still a church, brick on most places (left '?'). Thunderbird Lodge was already on the map and the Rainier plant is now a cabaret. The `app_smoke.js` test could not load its local page in this environment, so it was not run to completion.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Peavine Ranch | 11220 N. Virginia St., Reno (39.62944, -119.92028 is the Register point) | NRHP 2000, five buildings, stage stop on the Honey Lake road, marker dates 1856–1863 | The Register point is empty desert on the aerial; the buildings were not found and the form is not online |
| Alamo Ranchhouse (Moffat house) | Steamboat / Washoe Valley | NRHP 1979, built 1887 for John Sparks, moved in December 1978 | Where it stands now |
| Black Springs Volunteer Firehouse | Black Springs, Reno | NRHP 2023-ish (100010950) | No record or coordinate found |
| Carson City NRHP houses, Tonopah houses | Carson City, Tonopah | 12 and 13 listings still lacking | Not read this session |

## Tips
- `choose.py --thinnest` gave Nevada, but most Washoe gaps are plain Reno houses; the ranches and Washoe Valley ones were the worthwhile ones.
- The Register points for rural ranches (Peavine, Twaddle–Pedroli) can lie in empty fields: look at a 500 m `look.py` view before trusting them.
- Wikipedia's Raycraft and Winters articles have almost no description; the NPS record gave years only.
