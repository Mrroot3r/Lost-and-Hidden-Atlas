# leads_cxyf: Leads settled: Port Deposit, Yaphank, Summerside, Tampa, Willcox, Dallas, Washington
state: Arizona, District of Columbia, Florida, Maryland, New York, Prince Edward Island, Texas
region: az, dc, fl, md, nyc, pe, tx
date: 2026-12-12
places: 7
file: data_leads_cxyf.py

## What this batch is
A scheduled leads run. Handed 16 leads from `leadq.py next 16`; all 16 settled: 7 added, 0 on the map already, 2 gone, 0 dropped, 7 nosource, 0 later, 0 not reached. Added: the Port Deposit Historic District (Maryland), the Mary Louise Booth Girlhood House (Yaphank, NY, tours by appointment), Holman's Department Store at 250 Water Street (Summerside, PEI), El Centro Español of West Tampa, the Willcox Women's Club (Arizona), the Cliff Towers Hotel, now Lake Cliff Tower (Dallas), and Hubbard Memorial Hall with the 1932 administration building of the National Geographic Society (Washington). Sources read with `form.py` (Register records and forms), `wiki_raw.py`, `page.py` (Canadian Register, Yaphank Historical Society, DC Preservation League, the Dallas Lake Cliff landmark nomination PDF, CandysDirt). Gone: Pine Falls paper mill (Manitoba Historical Society: demolished 2011 to 2014) and the Evangelical Lutheran Church of West Berlin (HMdb 135102: burned 1968, its successor 1982). Not checked: present use of Holman's store and of El Centro West Tampa (the lease read ran from 2010 for ten years); the Willcox club's opening times; the National Geographic museum's hours; which tall building at North Zang and East Colorado is the hotel on the aerial (pin marks the corner, `area`); brick for El Centro, Holman's and Hubbard Hall.

Where I hesitated:
- Port Deposit lead named three listings. Added the district only. The Tome School for Boys campus is closed, posted against trespassers and has had arrests (Wikipedia, citing the Cecil Daily), with no public viewpoint found, so it was not given its own entry; the Haviland House is a private Dutch Colonial house of 1913 and was left out as an ordinary house.
- Willcox lead: only the Women's Club was added; the houses in the same Register group are ordinary houses.
- Cliff Towers: the landmark form gives 13 storeys, CandysDirt 12; National Geographic: Wikipedia gives 1902, the DC Preservation League 1904. Both entries are `conf='mixed'` and say so. The 1963 Edward Durell Stone headquarters is modern and was kept out of the entry.
- Six video names were closed as nosource because the name could fit more than one building (Hartford's old post office: the 1882 one, demolished 1934, or the Cotter Federal Building; East Rock Park has several bridges) or no building could be found (Libbey-Owens-Ford works, a Northwestern Mutual building in Springfield, a La Crosse YMCA of 1890, the early Fair Park art building whose fate no source gave).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| YMCA building of 1909 (Western Technical College administrative center) | 7th and Main streets, La Crosse, WI | La Crosse Public Library Archives blog "La Crosse YMCA: The First 140 Years": dedicated 1909 with President Taft speaking; YMCA until 1970; now Western Technical College's administrative center | A Register or state record, a pin, brick |
| Textile and Fine Arts Building, Fair Park | Dallas, TX | Dallas Museum of Art blog (2014): held the Dallas Free Public Art Gallery from April 1909 to 1929 | Whether it stands, where it stood |

## Tips
- HMdb marker pages and nearby lists read fine with `page.py` today (403 only to plain curl).
- photo_find.py `look` on five places took about nine minutes; give it the full ten-minute limit.
