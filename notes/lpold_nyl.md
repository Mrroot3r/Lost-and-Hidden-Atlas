# lpold_nyl: Oldest buildings, Long Island
state: New York
region: nyc
date: 2026-12-23
places: 34
file: data_lpold_nyl.py

## What this batch is
34 of the oldest buildings of Long Island, New York (22 in Suffolk County, 12 in Nassau), from the Long Island rows of Wikipedia's "List of the oldest buildings in New York": 33 houses of about 1660 to 1800 and one Georgian mansion, Rock Hall. Seven are shown to visitors (Van Nostrand-Starkins, Elderfields, Earle-Wightman, Thomas Dodge, Sands-Willets, Rock Hall, Jesse and Ira Tuthill); the rest are looked at from the street, and one stands in a residents' park. Read: Wikipedia's article for each where there is one, the National Register record for nearly all, the Register nomination for the Ellis Squires Jr. House, and the pages of the Roslyn Landmark Society, Cow Neck Peninsula Historical Society, Rock Hall Museum, Oyster Bay Historical Society, Nassau County, The Art Guild, Glen Cove Heritage, Clio, the Historical Marker Database and local papers. Dates in the list that a better source does not bear out are given both ways (Cock-Cornelius, Coles, Terry-Mulford, Cornell-Van Nostrand, Mudge, Ellis Squires Jr.). Every pin was looked at on the state's bare-tree aerial. NOT checked: red brick for most houses (no source names the chimneys, so they say "not checked"); the full Register forms of the Huntington and other older listings (not online at the Park Service); that each house called private is private today (no page read shows a public owner or opening); present hours at the Mattituck museum; whether the Ellis Squires and William Arthur restorations have started; parking at the private houses.
## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Peter Crippen House | Huntington, NY | A grist mill of about 1658, moved and made a house, home of a free Black minister from 1864. Gone from its site: the town began taking it apart on October 16, 2025 (longisland.com, News 12); parts are promised to the Huntington African American Museum, where News 12 says it will be rebuilt | Whether and where it goes up again |
| David Tuthill Farmstead | Cutchogue, NY | On the Register (84000295): farmhouse of 1798 (the record says 1789) with an 1880 wing, wash house, shop, privy, barn with a water tower; "New Suffolk Lane" | Its position. The Register list's point (41.0069, -72.4942) is on another road, Alvah's Lane, and no big barn shows there |
| Jeremiah Conklin House | Amagansett, NY | The list says 1690, built by Jeremiah Conkling and Mary Gardiner; both claims are marked "citation needed" there and it has no article | Any source at all; an address. The Conklin House at 57 Accabonac Road, East Hampton (mid-1700s) is another house |
## Tips
- `geocode.arcgis.com/arcgis/rest/services/World/GeocodeServer/findAddressCandidates?SingleLine=<address>&f=json` answers the shell and gives rooftop address points: of about 30 street addresses here nearly all fell on the right roof. Wikipedia's points for the same houses were often 50 to 200 m off, and 700 m for the Cock-Cornelius House.
- Older New York Register forms are placeholders at the Park Service; `form.py` still gives the street address and the significant years, which is enough with the article.
- The Rock Hall Museum's own pages read at linda-barreira.squarespace.com (the same site as friendsofrockhall.org).
- The old newspaper address islandnow.net now redirects to a betting site; Wikipedia's Cornell-Van Nostrand article still cites its sister address, theislandnow.net. The articles read at archive.theisland360.com.
