# leads_rqvx: Leads settled: Pratt Institute, Wentworth, Milwaukee
state: New York, North Carolina, Wisconsin
region: nc, nyc, wi
date: 2026-12-23
places: 3
file: data_leads_rqvx.py

## What this batch is
A scheduled leads session handed 16 leads by `leadq.py next 16`. Outcomes: 3 added (Pratt Institute Main Building in Brooklyn, Wright Tavern at Wentworth NC, the Railway Exchange Building in Milwaukee), 2 on the map already (Tryon United Church, PEI: `tryon-united-church` in data_pe_vkrm; Rochroane Castle: told in `beltzhoover-teahouse-rochroane-irvington`), 2 gone (Bankers Trust Building, Tacoma, demolished 1956 per PCAD; Harrison Building, Philadelphia: both buildings of that name are gone, 1969 and about 1983), 2 dropped (Erskine L. Seeley House, an ordinary house; Highfields, a working state juvenile facility with no public way to see it), 6 nosource (Northern Furnace at Harvey MI, Ponn Humpback abutments, Cortland County Poor Farm, old Lincoln High School in Los Angeles, Central National Bank in Pueblo, St. Joseph's Orphan Asylum in New Orleans), 1 later (Lincoln National Life building, Fort Wayne: loopnet answered 403). All 16 were settled or put back; none left untouched.

Sources were read with `page.py` and `wiki_raw.py`: the Landmarks Preservation Commission's report LP-2010 and the Historic Districts Council for Pratt; Wikipedia, the Register record (70000467; the state's form PDF is a scan with almost no text layer) and the Museum and Archives of Rockingham County's pages for Wright Tavern; Urban Milwaukee and Milwaukee Magazine (2014) for the Railway Exchange. Not checked: the Pratt campus's own hours for the grounds (Wikipedia says open by day as park space); the inside of any of the three; red brick for Wright Tavern (wooden, chimneys not seen) and the Railway Exchange (the photo shows brown-red walls, but the source says terracotta panels on the front, so it was left '?').

Hesitations: the Harrison Building lead could be either of two buildings; both are gone, so it closed as gone without a year. Cortland County Poor Farm stays unplaced: the only account of its state is a 2024 ghost story by a trespasser. Wright Tavern is written as 1816 (the museum and Wikipedia's text) with Wikipedia's infobox "c. 1814" noted, so it is `conf='mixed'`; the museum's front page gives Wednesday to Saturday 10 to 4, while the older courthouse entry next door says Wednesday to Friday.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `grep -il ... | head` in a lead check can hide the match: Tryon United Church was in the tenth file and nearly went in twice. `dupes.py` caught it after `build_sites.py`; run it on every new id.
- sah-archipedia.org answered `page.py` on December 23, 2026 (node and building pages), though the guide lists it as unreachable from the shell.
