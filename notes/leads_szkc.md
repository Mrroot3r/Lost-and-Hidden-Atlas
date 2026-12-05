# leads_szkc: Leads settled: Tacoma, Providence, Philadelphia, Trinidad and Leslie
state: Arkansas, Colorado, Pennsylvania, Rhode Island, Washington
region: ar, co, pae, riprov, wa
date: 2026-12-05
places: 6
file: data_leads_szkc.py

## What this batch is
A scheduled leads session (PROMPTS.md job 3): twelve leads from `leadq.py next 12`, all settled. **6 added, 1 on the map, 1 gone, 1 dropped, 3 nosource, 0 later.** Added: the Pythian Temple and the National Realty Building (Key Bank Center) in Tacoma, Carrie Tower at Brown University, the Main Building of Drexel University, the Bloom Mansion in Trinidad (Colorado) and the Leslie Commercial Historic District (Arkansas). Sources: Register records and forms through `form.py` (85001811, 100001257), Wikipedia through `wiki_raw.py`, and with `page.py` the Pacific Coast Architecture Database, Brown University's 2023 news article, SAH Archipedia, WHYY and History Colorado's museum page (hours from there). Pins are address points or Wikipedia coordinates, looked at on the aerial; Carrie Tower's is the street corner it stands on (`site`). Build dates recorded for four places (`built_tvnn.py`), facts for six (`facts_qqbc.py`), pictures for two (`pics_qbre.py`). Not checked: the brick of the Pythian Temple's side walls, the National Realty tower and the Bloom Mansion (`?`); Leslie's brick colour; Drexel's visitor-centre hours; whether the Pythian lodge rooms are ever shown; how much of the National Realty tower's upper detail survives the 1942 refacing.
Closed without a place: the old Minneapolis Public Library (gone: the 1889 building was torn down after 1961, Wikipedia); the Fort Fremont hospital (dropped: private since 1930 and 0.3 mile off Land's End Road); the Pictou lead (on the map as pictou-iron-foundry and the station; the academy is gone); the State Savings Bank in Ann Arbor (nosource: the 1908 building is described by the district library, but nothing read says whether it stands or which corner building it is); Camp Shawnee at Knob Noster (nosource: a reservation-only group camp and no source places it in the park); "Hotel Plaza", Chattanooga (nosource: no such hotel found, not in the downtown district form).

Hesitations: the Tacoma video's "temple from 1905" was taken to be the Pythian Temple (1906-07), as the lead row guessed; the Pythian Temple stands on its own merits whatever the video meant. The Minneapolis lead was taken to mean the 1889 building; the 1961 one was modern and is gone too. The Pictou lead holds three names and was closed as on the map on the foundry.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| State Savings Bank (1908) | Ann Arbor, MI, north-east corner of Main and Washington | Three-storey stone-and-brick bank by Spier and Rohns, opened 1908 (Ann Arbor District Library) | Whether it stands today and which building it is |
| Camp Shawnee Historic District | Knob Noster State Park, MO (Register 85000506) | 30 WPA buildings of 1936-41; group camp by reservation, dining hall rented May to October (Missouri State Parks) | A position in the park; the Register form is not digitized |

## Tips
- `facts.py set` refuses a source of one word ("Wikipedia"): give the article and what it says.
- `photo_find.py look` on two places ran past two minutes; start it in the background as PROMPTS.md says.
- `leadq.py done <key> added <id>`: the outcome comes before the id.
