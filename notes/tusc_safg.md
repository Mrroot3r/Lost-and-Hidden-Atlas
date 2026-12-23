# tusc_safg: Tuscaloosa County, Alabama: the old capital, its jail, its campus and its first road
state: Alabama
region: al
date: 2026-12-23
places: 22
file: data_tusc_safg.py

## What this batch is

22 places in Tuscaloosa County, Alabama, taken mainly from the National Register list for the county: the burned campus and what survived it, the old capital's inn, jail, houses, churches and cemetery, the 1898 railroad trestle, the wall of an 1896 river lock, the surviving half mile of the Byler Road, old Northport, and a dogtrot house at Buhl.

S: Old Byler Road, Old Tuscaloosa County Jail, Drish House. A: Wall of Old Lock No. 3, Little Round House and Woods Quad, Mobile & Ohio trestle, Old Observatory, Samuel Johnson House, First African Baptist Church, Murphy-Collins House, Old Tavern, Marr's Spring, Greenwood Cemetery. B: the rest.

Checked: every Register listing here against the Alabama Historical Commission's list of November 25, 2024 (none marked demolished), and every pin on the aerial; the Byler Road on LiDAR as well.

Not checked: interiors, parking, and rules for visitors on the university campus. Visiting hours for the Old Tavern, Battle-Friedman House and Murphy-Collins House are from the Encyclopedia of Alabama and tour notes, not from a dated page of the owner's. Service times for St. John the Baptist and First African Baptist were not found. What became of the old jail after the 2022 museum plan, and how far the repairs at Winsborough Hall have gone, were not found. The present state of the Samuel Johnson House was not found; the roof shows on the aerial. Whether the owners still let people through to the Prewitt cemetery was not confirmed.

Pictures: 9 chosen by eye from Wikimedia Commons and 8 more come from Wikipedia articles. None fits the Old Tavern, St. John the Baptist, the Lock No. 3 wall, Winsborough Hall or the Samuel Johnson House. The brick answer is still open for the Bama Theatre (Wikimedia refused the picture) and St. John the Baptist (tour notes say handmade brick, but no picture was seen).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Guild-Verner House | 1904 University Blvd, Tuscaloosa, 33.21186,-87.56206 | 1822, called the first brick house in town; offices; Register 73000374, form read | Write-up |
| Collier-Overby House | 905 21st Ave, about 33.2070,-87.5622 | 1820s, home of Governor Collier; offices; Register 71000107, form read | Write-up |
| Dr. James T. Searcy House | 2606 8th St, 33.2063,-87.5704 | Register 75000328; a law office | Write-up |
| Wheeler House | 2703 7th St | 1890; Register 80000737, form read | Write-up |
| City National Bank | downtown, 33.2100,-87.5670 | 1922, white marble, W. L. Welton; Register 85000449, form read | Write-up |
| Dearing-Swaim House | Tuscaloosa | 1835, 13 Ionic columns; private | Source for its present state |
| Ormond-Little House | 325 Queen City Ave | 1836 | Write-up |
| Caples House | 815 17th Ave | 1838 | Write-up |
| Chabannes-Sealy House | 33.20222,-87.56528 | 1847 Creole cottage; hmdb.org 35323 | Write-up |
| Christ Episcopal Church | 33.20852,-87.56914 | 1829-30, remodeled in the 1880s; hmdb.org 40419 | Service times |
| Hunter's Chapel A.M.E. Zion | 1105 22nd Ave | 1881, brick 1910; hmdb.org 203547 | Service times, pin check |
| Tuscaloosa station | 2105 Greensboro Ave, 33.1934,-87.5601 | 1911, Amtrak; greatamericanstations.com | Station hours |
| Kennedy-Foster House | 1842 25th Ave, 33.1959,-87.5632 | 1887; Register 100002717, form read | Write-up |
| Wilson-Clements House | Northport, 33.22828,-87.57758 | About 1835; Register 85000737, form read; hmdb.org 217158 | Write-up |
| Foster Home (Sylvan) | Fosters | 1820s plantation house; Register 85000451, form read; private, gated drive | A public view of it |
| Northport depot | Northport | 1911; theclio.com/entry/4854, whose text confuses it with the Amtrak station | Its exact spot and state |
| Evergreen Cemetery | Tuscaloosa | hmdb.org 203536 | Write-up |
| Fitch House, Carson Place | Tuscaloosa | Register 87001027 and 85000448 | Forms not read |
| Tuscaloosa VA Hospital district | Tuscaloosa | Register 12000142 | Visitor rules |

Greene County was not started: 16 listings left.

## Tips

- Left out on purpose: George A. Searcy House (84000748, demolished in 2014), Queen City Pool House (1943, Moderne), the Alabama Book Store and the Lustron House (modern).
- `gaps.py` hides listings within 300 m of a place on the map, and with this batch downtown Tuscaloosa is even more hidden. Use the leads above or `wiki_raw.py --rows`.
- Historic Tuscaloosa's own write-ups of about 25 buildings open at stqry.app/projects/1674/tour/8328/preview, 8329 and 8332. The Tuscaloosa Area Virtual Museum (tavm.omeka.net) opens too.
- The old parish address stjohnscatholic.org now shows a gambling page. Do not link it.
- Would not open: visittuscaloosa.com (403); universityclub.ua.edu/history.html (404).
- The National Register's point for the Stillman College district is off; the building outline on OpenStreetMap is right.
