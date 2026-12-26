# ms_cwrl: Mississippi: Carroll County (Carrollton and Vaiden)
state: Mississippi
region: ms
date: 2026-12-26
places: 14
file: data_ms_cwrl.py

## What this batch is
Fourteen places in Carroll County, Mississippi: the county seat of Carrollton and the rural Vaiden area. The county had one Atlas place before (the Carrollton Masonic Hall). Its National Register listings (13, read from Wikipedia's county list with tools/wiki_raw.py --rows) were checked against the Mississippi Historic Resources Inventory layer for the county (210 records, read as names and points, with the Register flags; no dates). Sources read in full: the 1978 Carrollton Historic District form, with its inventory of buildings, which gives dates and materials for the square and its houses and churches; the Register forms for Cotesworth, the James Z. George Law Office, Merrill's Store, Midway Methodist Church and Cemetery, and the Abiaca Creek Bridge; the Vaiden High School form (1951, Moderne, not wanted and left out). The Carrollton Water Tower and Carrollton Community House have no readable text here and are left as leads. Positions: the state inventory point for each building, checked on the Esri aerial at 300 m and 120 m; the Abiaca Creek Bridge point was taken from the Register's UTM reference and checked on the bare-ground LiDAR. Pins marked area are not on the building as seen from the air (Grace Episcopal, Stanhope, the jail, Merrill's, the George office, the Methodist church in Carrollton and Helm House): check them on the ground. Not checked: hours, church service times, owners of the private houses, whether the 1870s-era buildings and the Abiaca bridge still stand (the bridge is not visible as a structure on the leaves-on aerial), and any inside access. Star ratings: four for the Carrollton square, three for the courthouse, Grace Episcopal, Stanhope, the jail, the George office, Cotesworth and the bridge, two for the churches, the store, The Oaks, Helm House and Midway.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Carrollton Water Tower | 100 Lexington St Extended, Carrollton (33.50432, -89.91942) | Register listing 100007424; the inventory flags it National Register and Mississippi landmark | The form is a placeholder ("not yet digitized") and there is no record page; the state's copy was not tried. Year built |
| Carrollton Community House | 305 Lexington St, Carrollton (33.5039, -89.9203) | Register listing 100003951; the inventory flags it | No text in the Park Service file; the state's copy and the year |
| Carrollton Presbyterian Church | 604 Green St, Carrollton (33.50803, -89.91875) | District inventory 10: 1897, frame, lancet windows with stained glass, off-center steeple | Left out as a common church (2 stars); add if the owner wants more churches |
| Vaiden School (White) complex | 504 Mulberry St, Vaiden (33.33123, -89.74603) | The inventory has its older building parts; Vaiden High School (1951, Moderne) is not wanted | The dates of the older buildings, and whether any were put up by 1945 |
| Vance House, Oury House, Hart House and the Gee houses | Lexington, Washington and College streets, Carrollton | Each is an inventory entry in the district form (about 1870s to 1900) | Not written up one by one; the town entry names the district |
| Malmaison, Rowland, Teoc Creek and French sites | Carroll County (archaeological) | Register listings for archaeological sites, no standing building | Left out: nothing stands to see |
| Carroll County Confederate monument | Courthouse lawn, Carrollton (33.50806, -89.91936) | Inventory record only, no date seen | The date; a memorial is not wanted unless it is old |

The Dorough Round Barn in start.py's leads is in Carroll County, Georgia (33.685, -84.988), not Mississippi: it was left out.

## Tips
- The Mississippi inventory layer (MDAH) answers by county code in the inventory number: where inventoryno LIKE '015-%' is Carroll (the federal code; Hinds is 049). It gives names, addresses, the Register flags and points, but no dates; the Park Service form or the district form gives the dates.
- start.py found no Register list for Mississippi in the workspace, so gaps.py cannot count the county's listings: wiki_raw.py --rows on the county's Wikipedia list did.
- A district form's numbered inventory gives the date, materials and remodelling for each building in one place: read it with a short Python search on the cached text (tools/form.py writes it to research/forms/).
- pix.py pin on a pincheck picked sheet uses the pixel in the whole picture; the sheet's tile begins below the title strip.
- check.py refuses bcol='maybe' unless brick='no': a building whose brick is covered by stucco is brick='no' with bcol='maybe'.
