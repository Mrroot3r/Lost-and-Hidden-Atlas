# jfult_klov: Johnstown and Fulton County, New York
state: New York
region: adk, mohawk
date: 2026-12-17
places: 11
file: data_jfult_klov.py

## What this batch is
Eleven places in Fulton County outside Gloversville, filling the gaps left by the first pass there (`mohawk_qljt`). Johnstown: the 1816 Benjamin Chamberlain House with its blind-arcade brick front, the 1912–13 limestone post office (James Knox Taylor's office), Union Hall (a 1798 tavern, now a restaurant), James Burk's Inn (moved about 1788; the Johnstown Historical Society's since 2014) and the two Elizabeth Cady Stanton markers (birthplace site and her father's law office). Northampton: the 1920 Sacandaga Park railroad station. Bleecker: the 1873 District No. 3 school, now the Old School Museum. Caroga: the Wheelerville tannery site with its oxen barn (the Nick Stoner Inn) and Vrooman's Hotel. Town of Johnstown: the Peck's Park schoolhouse museum (finishes the LEADS.md row "Peck's Park schoolhouse"; delete it). Ephratah: Saltsman's Hotel (1813 ballroom; closed and for sale). Sources read: Wikipedia (raw text), the National Register records (forms for Fulton County are placeholders), the state's draft nomination for the Bleecker school (web fetch), HMdb and Pomeroy Foundation marker pages, 44lakes.com (county tourism), the Town of Caroga's draft history summary of July 2026, the Caroga Historical Museum, the Adirondack Explorer, carogalake.com, peckslake.com, saltsmans.com, the EPA's response pages and a 1920s Knox Gelatine booklet on Fulton County NYGenWeb. Not checked: anything on the ground; brick colour for every place (left '?' where no source or picture said; the Sacandaga station and the Bleecker school are frame); opening hours (none read from a page of whoever runs the place; the Peck's Park hours are the tourism page's and are left out of the hours field); who owns the Sacandaga station; where the Wheelerville troughs are; the Burk Inn's date (1765 on the tourism page, about 1796 in the 1920s booklet, both given). No date in any source was a cornerstone, groundbreaking or finish, so six places have "Looked" rows in built_klov.py.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Knox Gelatine factory | Johnstown, "on the city's west side" (Leader-Herald, 2016) | A 1920s company booklet: a reinforced-concrete plant with large windows, cream walls, in its own little park, built by Rose Knox to replace the first plant of 1891; the Leader-Herald calls it a major employer through much of the 1900s | Its address and whether it stands (the Carville building at 10 Knox Avenue may or may not be it) |
| Carville National Leather building | 10 Knox Avenue, Johnstown, beside the rail trail and Cayadutta Creek | EPA (2016): abandoned leather works, three fires 2009–2013, EPA cleanup finished December 2016, city to take it by tax foreclosure | Its age, whether it was the gelatine plant, present state |
| Karg Brothers tannery site | 20 East Fulton Street, Johnstown | EPA: tannery for over a century, closed 1996; four connected buildings and the boiler stack dismantled November–December 2001 | Whether anything is left; a reason to add it as gone |
| Gordon Finishing Company | 19 West State Street, Johnstown | EPA (2002): three-story wooden building, leather dyeing and polishing 1955–1999, broken tanning vats behind | Age of the building and whether it stands |
| Peck's tannery foundations and dam railroad | Peck's Lake, Town of Johnstown | peckslake.com: stone foundations of John Peck's tannery well preserved half a mile below the outlet; remains of the mule railroad used to build the 1910–11 earthen dam | Positions and owner (the lake shore is a private resort) |
| Canada Lake hotels | Canada Lake, Caroga | Town of Caroga summary (2026): Claflin's five-story Canada Lake House (1866 or 1868, burned 1884), the Fulton House (1888, burned 1914), the Auskerada (1892–93, later the Allen Inn, burned; the Lakeside Motel stands on the site) | Anything old left at the Lakeside Motel; positions |
| St. Patrick's Lodge No. 4 | Johnstown | Founded 1766 by Sir William Johnson; officers still wear the 1766 jewels (newyorkhistoryblog) | The lodge's present building and whether it can be visited |
| Johnstown Historical Society museum | 17 North William Street, Johnstown | 44lakes: Molly Brant's children's cradle, Nick Stoner's snowshoes, Stanton's piano | Which building it is in, hours |
| Rockwood mills | NY 29 at Valley Road, Ephratah (HMdb 131483) | Marker: E. Young's grist and saw mill, L. Stahl saw mill, Stahl and Benjamin paper mill on Caroga Creek | Anything left by the creek |
| Chase's Mills (Fox Hollow) | Mill and Maple Streets, Broadalbin (HMdb 57349) | Broadalbin Historical Society marker (2011): site of a grist mill of about 1808 | Anything left |

## Tips
- From this shell, 44lakes.com, fultoncountyny.gov, fulton.nygenweb.net, townofcaroga.com, adirondackscenicbyways.org, hmdb.org (403) and parks.ny.gov would not connect; the web fetch tool read all of them that were tried.
- The Town of Caroga's draft history summary (townofcaroga.com/comprehensive_plan/summary-history_draft_07-18-2026.pdf) is a dated 2026 source for every hotel, tannery and park in the town, with what is standing.
- The state's draft nominations for recent New York listings that have no Park Service record (the Bleecker school, 100012061) are at parks.ny.gov/documents/shpo/national-register/<NameTownCounty>.pdf; a web search for the listing's name in quotes finds them, and they give a coordinate.
- tools/geo.py found PointAddress matches for rural Fulton County addresses (Peck Lake Road, McKinley Avenue, Lily Lake Road) that nom.py did not.
