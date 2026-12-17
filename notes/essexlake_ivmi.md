# essexlake_ivmi: Essex County lake shore, New York
state: New York
region: adk
date: 2026-12-17
places: 16
file: data_essexlake_ivmi.py

## What this batch is
Sixteen National Register places on the Lake Champlain side of Essex County, New York, that the Atlas did not have: in Port Henry, Henry's Garage (the 1911 livery and car garage built of mine-tailings concrete block, now the fire station), the 1883 firehouse on Broad Street and the Lee House and Van Ornam & Murdock Block; the Essex County Home and Farm (the county poorhouse) at Whallonsburg; the Clark quarries and quarry village on Ligonier Point (stone for the Brooklyn Bridge piers and the State Capitol), the 1834 stone Congregational church, the 1927 school, the Abraham Aiken House and Edgewater Farm in Willsboro; the Upjohn-design Boquet Chapel; Barber's Point Light and the Essex County Fairgrounds in Westport; Keeseville village and Rembrandt Hall; and Ticonderoga High School and the Lake George Steamboat Company's Crandall Marine Railway. Sources: Wikipedia (wiki_raw.py), the Park Service's Register records (architect, address, years), the Register forms for Henry's Garage (NPGallery text) and Ligonier Point (National Archives copy, read with the web fetch tool), Lakes to Locks Passage's Port Henry page, Abandoned Online's two 2020 pages on the county home, the Essex County Fair's history page, Essex County's fairgrounds page and lakegeorge.com's marine railway page. Not checked: any interior; church service times; the present use of the 1883 firehouse; whether the Ligonier Point quarries or the Crandall railway can be seen from a public way; the fair's dates and hours; which building is the firehouse, Boquet Chapel and Rembrandt Hall on the aerial (pins kept at site or area); the Edgewater farm buildings, which the aerial did not show at the Wikipedia point. Every other Register form read in this batch came back as NPGallery's placeholder.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Kessel Park Inn (Kamp Kessel, Kessel's Douglass Park) | 33 and 39 Kessel Park Road and 113 Corlear Bay Road, Port Douglas, NY | Register 2023 (100009190), three buildings and two structures (historypointer.com) | Any description, date or owner; the Register record page is drawn by script |
| Talichito (Camp Tali Chito) | Nesa Road, Schroon Lake, NY (Wikipedia 43.835, -73.74278) | 1917-1920 log and frame Adirondack camp on The Watch Rock for Paulding F. Sellers of Buffalo General Electric, with boathouse and icehouse shed (Wikipedia) | Private camp; whether it can be seen from the lake or a road |
| Flat Rock Camp | 7 Willsboro Point Road, Willsboro, NY (Wikipedia 44.3769, -73.3643) | Augustus G. Paine's great camp on a Potsdam sandstone shelf, built from 1890; stone chimneys by Peter Lacey of Keeseville; Paine family land under Nature Conservancy stewardship since 1978 (Wikipedia) | Whether anyone may visit or see it |
| Sheldon-Owens Farm | Lake Shore Road, Willsboro, NY (Wikipedia 44.34556, -73.37444) | Farm assembled 1784-1945, barn of the late 1700s, brick smokehouse, sugar house, 1853 farmhouse; adapted as a bird sanctuary (Wikipedia) | Who runs the sanctuary and whether it is open |
| Camp Dudley Road Historic District | Westport, NY | 131 buildings, including an 1816 stone schoolhouse, Skenewood, the Stable Inn and Camp Dudley (1885, oldest continuing boys' camp); the Register record names Stanford White as an architect (Wikipedia, NPGallery record) | Which building Stanford White designed; a public view of the stone schoolhouse |
| Port Henry: Ledgeside, Walter C. Witherbee mansion, Glens Falls National Bank (First National Bank of Port Henry, 1908), Lewald Opera House (1874) | Port Henry, NY | Named on Lakes to Locks Passage's Port Henry page | Addresses and whether each stands as described |
| Champlain II shipwreck | Lake Champlain off Westport, NY | 1868 railroad car ferry Oakes Ames, renamed 1874, wrecked July 16, 1875; Register archaeological site (Wikipedia) | Whether it is a public dive site; left out as underwater |

## Tips
- NPGallery's record pages (https://npgallery.nps.gov/AssetDetail/NRIS/<ref>) read with page.py --all give the architect, address and years in about two seconds; a "File Size (bytes): 22151" line means the form is only the placeholder, so do not ask for the _text copy. Newer New York listings (2012 on) are also at https://s3.amazonaws.com/NARAprodstorage/lz/electronic-records/rg-079/NPS_NY/<ref>.pdf, which the web fetch tool read (Ligonier Point, 12001129) but the shell could not; older numbers there failed.
- Records for 88002196 (St. Mary's, Ticonderoga), 92000454 (State Theater), 100006513 (Westport district) and the 2019-2024 listings came back "drawn by script" with no text.
- The shell here could not connect to passageport.org, essexcountyfair.org, essexcountyny.gov or historypointer.com; the web fetch tool read all four.
- The Moriah Town Office Building (95000594) is the Witherbees, Sherman office already on the Atlas as iron-center-museum-port-henry; the Register gives its address as Cedar Street.
