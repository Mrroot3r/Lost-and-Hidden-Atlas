# chq_zabg: Jamestown and Chautauqua County, New York
state: New York
region: wny
date: 2026-12-17
places: 15
file: data_chq_zabg.py

## What this batch is
Fifteen places in Chautauqua County, New York, the second pass there after `wny_rdxr` (which took the lighthouses, stations, mills, Lily Dale and Chautauqua). Jamestown: the Palace Theater (Reg Lenna Center), the Wellman Building, Allen's Opera House (Lucille Ball Little Theatre), the Broadhead Worsted Mills complex, the Empire Worsted Mills (Gateway Center), St. Luke's Episcopal Church, the James Prendergast Library, First Presbyterian Church (Cram & Ferguson, 1925-27), the Porter Avenue armory and Lake View Cemetery (Lucille Ball's grave); Lakewood's village hall (the 1915 hose house); Fredonia's village hall and opera house and its WPA post office; the Chautauqua County Courthouse at Mayville; the McClurg Mansion in Westfield. All standing. Sources: Wikipedia, the National Register records, the 2014 Jamestown Downtown Historic District nomination (NPGallery, full text layer, read in the shell), the 2025 First Presbyterian nomination (New York SHPO PDF, read with the web fetch tool), the State Military Museum's armory page, HMdb (Lakewood), WRFA and the Post-Journal (Empire Worsted), and the pages of the Reg Lenna Center, the Fredonia Opera House, Lake View Cemetery, the Prendergast Library and the McClurg Museum. NOT checked: red brick for most places (no pictures were opened; only Wellman's and First Presbyterian's buff brick and St. Luke's sandstone come from sources); service times for St. Luke's and First Presbyterian (only an archived 2019 diocese listing was found for St. Luke's); the McClurg Museum's opening hours (its pages give none); the present state of the Broadhead buildings since the 2014 nomination; the courthouse interior; whether Euclid Avenue School is now apartments.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hotel Jamestown | 100-112 West Third Street, Jamestown, NY | Ten-story Renaissance Revival brick hotel of 1924 by W. L. Stoddart for furniture-mart buyers; lobby keeps columns, terrazzo, beamed ceiling (2014 downtown nomination) | Present use and owner |
| Euclid Avenue School | 28 Euclid Avenue, Jamestown, NY (42.1083, -79.24) | 1911 and 1920 brick school by C. C. Pedersen, Register 1985 (Wikipedia, Register record) | Present use (an apartment listing names it), access |
| Brooks Locomotive Works / ALCO Dunkirk plant | Dunkirk, NY | Brooks leased the Erie shops in 1869; ALCO built locomotives there to 1934 and closed it in 1962 (Wikipedia) | Any source on what buildings of the works survive, and where |
| US Post Office, Dunkirk | 410 Central Avenue, Dunkirk, NY | 1928-29 Colonial Revival post office by James A. Wetmore, Register 1988 (Wikipedia, Register record) | Left out for room only; a short entry is ready from those two |
| Chautauqua County Courthouse (fuller) | Mayville, NY | Beardsley design, built 1907-09 by Shellberg, Lindquist and Bailey; 1968 annex | Cornerstone date, materials, whether the 1834 courthouse left anything |
| Jamestown Armory (South Main Street) | Jamestown, NY | The earlier armory the Guard left in 1932 (State Military Museum page names it) | Whether it stands; not read |

## Tips
- The shell here could not connect to post-journal.com, wrfalp.com, reglenna.com, cinematreasures.org, historypointer.com, dmna.ny.gov, uscountycourthouses.org, history.nycourts.gov, orleanshub.com or parks.ny.gov; hmdb.org answered 403. The web fetch tool read all of those it was tried on (including the parks.ny.gov nomination PDF).
- The 2014 Jamestown Downtown Historic District nomination (NPGallery asset 0202c196-a430-4199-99e2-e4edc152a4c3, register 14000935) has a full text layer that form.py keeps in research/forms/14000935.txt: building-by-building descriptions with dates, architects and plaque wordings for the theatres, St. Luke's, the Wellman Building, the Hotel Jamestown and the Broadhead mills. Flatten it and search with Python; grep -o with long context fails on its odd characters.
- Wikipedia's point for Lake View Cemetery (Jamestown) is on a street of houses south of the grounds.
