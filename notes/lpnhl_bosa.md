# lpnhl_bosa: National Historic Landmarks, Boston, A to M
state: Massachusetts
region: bos
date: 2026-12-22
places: 21
file: data_lpnhl_bosa.py

## What this batch is

Twenty-one National Historic Landmarks in Boston, Massachusetts, from the first half of the list (A to M): 22 rows, with the Ether Dome and the Bulfinch Building of Massachusetts General Hospital written as one entry because they are one building. Read for each: the Wikipedia article and the Landmark or National Register form where its text could be had, with the operator's own page for hours (African Meeting House, Arnold Arboretum, Athenaeum, Church of the Covenant, Ether Dome, Gibson House, King's Chapel, Historical Society), the city's study report and 2026 filing for the Ayer Mansion, and the state's brochure and 2026 plan for Brook Farm. Every pin was matched to a mapped building outline, the row houses also to the state's parcel map by street number, and looked at on the aerial. Not checked: climbing hours at the Bunker Hill Monument and visitor center and ship hours at the Navy Yard (the Park Service pages show only "Loading..."); whether anyone may walk into Harvard Stadium between games; the color of the brick at the Hunnewell Building, Fenway Studios, the Harding and Howe houses and Beacon Hill; the Landmark form of the Church of the Covenant (server error).

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Bunker Hill Monument and Navy Yard hours | Boston, MA | Both on the map; the park's hours page is https://www.nps.gov/bost/planyourvisit/hours.htm | The hours themselves: the page fills in by script and needs a browser |

## Tips

- `tools/osmnear.py` prints a point on a building's outline, not its middle: in a row of 22-foot houses that is the next lot or the sidewalk. Take the middle of the outline.
- The state's parcel layer answers the shell and gives the street address at a point: services1.arcgis.com/hGdibHYSPO59RG1h, service Massachusetts_Property_Tax_Parcels, layer 0, field SITE_ADDR. It settled every row house here. Ask only for the address, never the owner fields.
- Brook Farm's Print Shop is the gabled building north of the cemetery road; the state brochure's map has northwest at the top.
