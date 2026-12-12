# leads_pqvw: Leads settled: the Parmley House, the Channahon locks, a Vancouver bank, the 1909 Women's Building, Battery 204, the Weckerling Brewery and Schumann-Heink's chalet
state: British Columbia, California, Illinois, Louisiana, New Hampshire, South Dakota, Washington
region: bc, ca, il, la, nhl, sd, wa
date: 2026-12-12
places: 7
file: data_leads_pqvw.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Sixteen leads handed out: 7 added, 1 onmap, 2 gone, 1 dropped, 1 nosource, 3 later, 1 not reached (the East Tintic headframes, left in the queue). Added: the J. W. Parmley House in Ipswich, South Dakota (Park Service record, Wikipedia, Edmunds County Tribune notices of its museum openings in 2021 and 2024); Locks 6 and 7 and the locktender's house of the I&M Canal in Channahon State Park (Illinois DNR park page, Wikipedia, a 2019 Shaw Local article; lock positions from OpenStreetMap); the Merchants Bank at 1 West Hastings Street, Vancouver (Canada's Historic Places and the Vancouver Heritage Foundation's site finder); Cunningham Hall at the University of Washington, the 1909 fair's Women's Building (UW Women's Center page, a 2008 BOLA historic resources report, the Pacific Coast Architecture Database; `conf='mixed'` because the 2008 report counts Architecture Hall as a second surviving fair building while the database calls Cunningham Hall the last); Battery 204 at Odiorne Point (Wikipedia, NH State Parks page; `apart=` from the Fort Dearborn entry); the Weckerling Brewery, now the National WWII Museum's Louisiana Memorial Pavilion (Wikipedia, 64 Parishes); and Ernestine Schumann-Heink's 1916 chalet at Grossmont, La Mesa (San Diego County historic sites sheet, San Diego Jewish World 2015). Gone: Worcester's Old South Meeting House (City Hall stands on its site; the city hall entry tells its story) and the 1897 Vander Veer Park conservatory in Davenport (torn down 1954, Davenport Public Library blog). Dropped: Purdue's Electrical Engineering Building (an ordinary working campus building; nothing read sets it apart beyond its age). Nosource: the Lihue Hongwanji Mission (no source says which building is the 1901 one or whether it stands). Onmap: Henry Ford Hospital. Later: the Buckeye Mower and Reaper works in Akron (nps.gov page 404, heritagepursuit.com 403), the Pisgah State Park mill sites (the state's management plan PDF answered 403) and West Elementary School, Osawatomie (no Park Service record or form, crexi.com 403).

Not checked: hours for the Weckerling Brewery (the museum's visit page answered 403; `hours='?'`) and the Parmley House (only newspaper notices of past openings; `hours='?'`); Channahon State Park's hours; red brick for every place (all `'?'` except Cunningham Hall, a wood-frame building); which corner of Fourth Street and Fourth Avenue the Parmley House is on (pin is the intersection, `prec='area'`).

Hesitations:
- Merchants Bank of Canada: Vancouver had two branches, 1 West Hastings (1913) and one on Granville Street (1916, now part of a university); the video's words do not say which. The Hastings building was added because it had a full heritage statement; the Granville one is a lead below.
- J. W. Parmley House and Ipswich Masonic Temple: one lead for two listings. The house was added; the Masonic Temple (318 2nd Avenue, listed June 30, 2020, Register 100005320) has no Park Service record or form online and nothing else was found, so it waits as a lead below.
- Purdue: dropped by judgement; a later session with a source on its architecture may think otherwise.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Ipswich Masonic Temple | 318 2nd Ave., Ipswich, SD (address lookup 45.44549, -99.02744) | National Register 100005320, listed June 30, 2020; also known as Devotion Lodge No. 76 A.F. & A.M. (historypointer) | Any description or date: the Park Service has no record page and only a placeholder form |
| Merchants Bank of Canada, Granville Street branch | Granville Street, Vancouver, BC | Archiseek lists a 1916 Merchants Bank of Canada on Granville Street; PCAD has it as the Segal Graduate School of Business | A source read in full, and the address |

## Tips
- historicplaces.ca and heritagesitefinder.ca both read in full with `page.py`.
- The Kansas Historical Society's register search by county (`county:MI`) returned the same page for pages 2 to 4; it did not show a 2024 listing.
- photo_find.py look on seven places took about 15 minutes without a Commons login: run it in the background.
