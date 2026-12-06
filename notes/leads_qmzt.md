# leads_qmzt: Leads settled, December 6
state: California, Massachusetts, Minnesota, Nebraska, Saskatchewan, Tennessee
region: ca, mn, ne, pv, sk, tn
date: 2026-12-06
places: 6
file: data_leads_qmzt.py

## What this batch is
A scheduled leads session: twelve leads from `leadq.py next 12`, settled in `tools/lead_wmme.py`. Outcomes: 6 added, 0 onmap, 1 gone, 0 dropped, 5 nosource, 0 later. No page failed that mattered (the Indiana Memory page warned of rate limits but answered).

Added: the Split Rock Bridge at Ihlen, Minnesota (MnDOT's historic-bridge page and the Register record); the Ebenezer Mill in Knoxville (Wikipedia, Clio and a photographer's 2025 blog post; conf='mixed' because they disagree on the earlier mill's name and on when the dam went, 1942 or about 1930); the California Theatre in San Diego (Cinema Treasures, the Prebys Foundation's own pages, Times of San Diego, a KPBS event listing: still standing in December 2026 but bought for demolition, which the entry says); Richards Hall, the University of Nebraska's mechanical engineering laboratories (UNL archives); the 1908 Massachusetts Mutual Life Insurance Building at 1200 Main Street, Springfield (two HMdb marker pages and Lost New England); and the Land Titles Building in Regina (Canadian Register). Sources read with `page.py`, `form.py`, `wiki_raw.py` and the web fetch tool (Clio only). Pins are address points, a MnDOT point and an OpenStreetMap building, all looked at on the aerial. Not checked: interiors, parking, the state park's rules beside the Split Rock Bridge, the Regina building's present use. Red brick: Regina 'yes' from a Commons photograph; Mass Mutual and Split Rock 'no' from their sources; the other three '?'.

Hesitations: the Springfield lead was a video name ("mutual life insurance building", Main Street). Lost New England shows Mass Mutual had two Main Street buildings: the 1868/1873 one north of Court Street, demolished before the late 1950s, and the 1908 one at Main and State, which stands. The standing one was added; the video may have meant either. The Regina lead bundled four buildings; only the Land Titles Building was added, and the other three are listed below. The Gerstmeyer lead said Paducah, but the video covers Paducah and Terre Haute, and the school was in Terre Haute; it was closed as gone from an Indiana Memory photograph of its demolition (no year given, so no --lost). The Tri State Bakery (Belle Fourche) and the Shaub mill (Ohio) had only their Park Service records readable and were closed as nosource rather than written up from a record alone.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Canada Life Assurance Building, Northern Crown Bank, Regina Armoury | Regina, SK (50.447, -104.613) | Listed in the Canadian Register (from note sk_ptlv); the Land Titles Building of the same lead is now on the map | Their Register pages read; pins and present use |

## Tips
- historicplaces.ca pages (`place-lieu.aspx?id=N`) read in full with `page.py --all`: name, address, dates, architect and heritage value in one page.
- The leads queue can give a video name the wrong town when one video covers two cities: check the video record's own rows (Gerstmeyer was filed under Paducah but is in Terre Haute).
