# leads_jpfb: Leads: Wallula, Philadelphia, Richmond, Alpine
state: New Jersey, Pennsylvania, Virginia, Washington
region: njn, pae, va, wa
date: 2026-12-05
places: 4
file: data_leads_jpfb.py

## What this batch is
A leads session (PROMPTS.md job 3) on twelve leads from `leadq.py next 12`. Outcomes: 4 added, 0 onmap, 2 gone, 3 dropped, 1 nosource, 2 later.

- Added: the drowned site of Fort Nez Percés at Wallula, WA, pinned on the Walla Walla 2020 marker (HMdb 129498) whose ground holds stones from the forts' foundations; the 1907 John Christian Bullitt statue on the north plaza of Philadelphia City Hall (Wikipedia, Philadelphia Public Art); the 1913 Hotel Rueger, now The Commonwealth, 901 Bank Street, Richmond (Historic Hotels of America's history page only: no Register form was found under that name); the ruins of Cliff Dale, George Zabriskie's 1911 house on the Palisades at Alpine, NJ (Scouting NY, Scenes from the Trail, Atlas Obscura; the Palisades Interstate Park Commission's own Cliffdale pages answered 403, so the park's hours and fees were not checked and the year the house was taken down was not found).
- Gone: the 1890 Cheyenne High School (Cheyenne Public Schools Register form 64500927: demolished 1964); the Hotel Westminster, Los Angeles (PCAD: built 1887-1888, demolished 1960).
- Dropped: Kaniakapūpū, the Port Hadlock Methodist church and the Enterprise Foundry, each because its own row says it was left out on purpose.
- Nosource: the Wysor Building Arch, Muncie: nothing read says what the arch OpenStreetMap maps is. Echoes of Muncie gives the Wysor Block's demolition as 1986 after a fire; the Walnut Street district form gives April 1987.
- Later: Lee Hall, Lynn (the MHC Lynn town report 404, mass.gov 403; nothing read names a Lee Hall); Cody, BC (tracksandtrails.ca and ronperrier.net 403; the pages read say nothing of who owns the ground).

Hesitations: the Hotel Rueger rests on the hotel group's own history page alone; its brick is `no` with `bcol='maybe'` from a Commons photograph showing a pale front that may be brick or stone, and only a finish year (1913) was recorded, because the page's "1912" is when design began, not construction. For Cliff Dale, Atlas Obscura's point is 1 km north of the OpenStreetMap ruin; the bare-ground LiDAR shows a squared foundation and terraces at the OpenStreetMap point, so that one was kept. The Bullitt statue's base, as Wikipedia quotes it, reads "1842-1892", which does not match his life (1824-1902); it was not recorded as words on a stone.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `leadq.py done ... nosource` refuses a reason that names a 403 or 404 anywhere in it, even when other pages were read; such leads go to `later`.
