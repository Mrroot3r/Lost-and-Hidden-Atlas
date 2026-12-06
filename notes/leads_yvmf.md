# leads_yvmf: Leads: two Sound lighthouses, Mayowood, a Portland block and four more
state: Connecticut, Kansas, Maine, Minnesota, New Brunswick, New York
region: ctsw, ks, mes, midh, mn, nb, nyc
date: 2026-12-06
places: 8
file: data_leads_yvmf.py

## What this batch is
A scheduled leads run: twelve leads from `leadq.py next 12`, eleven settled, eight places added. Outcomes (in `tools/lead_yvmf.py`): added 6 leads (8 places: the Execution Rocks and Stepping Stones lights from one lead, the Woodstock AME church/Oddfellows hall and the Newnham & Slipp Pharmacy from one lead, Mayowood, the George S. Hunt Block in Portland, Morrison Hall at Wichita State, St. Paul's Church in New Haven); onmap 1 (Mount Royal Hotel, Montreal: `mount-royal-hotel-montreal`); gone 2 (Queen's Hotel, Montreal, demolished 1988, Archiseek; early Atlanta city hall, demolished 1885, Wikipedia); dropped 0; nosource 2 (Clifton Park Village general store; St. Mary's Academy, Oklahoma City); later 0. Not reached: Ohio and Erie Canal locks 26–30 at Lockbourne (left in the queue, no record). Sources were read with `page.py`, `wiki_raw.py` and `form.py` (Mayowood's Register form, text layer). Pins were looked at on the aerial (all on their buildings or islands; the Woodstock hall pin was set to site, at the edge of a building). Not checked: the lighthouses' boat-trip dates (the owners' sites, executionrocks.org and greatneckhistorical.org, could not be reached from the shell), the pharmacy's opening hours, Morrison Hall's style and whether visitors may go in, red brick for four places (left `?`). Mayowood's room count differs between the Register form (forty) and the History Center (38): both are given.

Where I hesitated:
- Early Atlanta city hall: the video's "old city hall" was taken to be the first one (1854, demolished 1885, on the Capitol's site); the second, in the old chamber of commerce building at Pryor and Hunter (city hall 1882–1911), is the other candidate and its fate was not read. The custom house the video names next is a separate video row.
- St. Mary's Academy, Oklahoma City: probably the 1903 building of Mount St. Mary High School, but only Waymarking describes the building, and its two entries disagree (four or five storeys); closed as nosource rather than added on that.
- Clifton Park general store: HMdb gives a sentence and says the buildings were condemned; the 2025 redevelopment news mentions only the hotel. Closed as nosource.
- Morrison Hall: the lead's "University of Wichita library" is the 1939 PWA library (Wikipedia, HMdb tablet), not the 1909 Carnegie library whose columns are already on the map; `apart=` says so.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Newnham & Slipp Pharmacy hours | Woodstock, NB, 604 Main Street | Added as `newnham-slipp-pharmacy-woodstock` with `hours='?'` | The pharmacy's own opening hours |

## Tips
- lighthousefriends.com reads in full with `page.py` and gives where each light can be seen from and who owns it now (IDs 749 Execution Rocks, 751 Stepping Stones).
- HMdb answered `page.py` normally on December 6, 2026 (marker pages 198016, 136089, 56282, 56257).
- Wikimedia Commons answered "cirrussearch-too-busy-error" on the first `photo_find.py look` and worked on the second.
