# stregis_vxwa: Saranac, St. Regis and Tupper lakes, New York
state: New York
region: adk
date: 2026-12-17
places: 12
file: data_stregis_vxwa.py

## What this batch is
Twelve places in the lakes country of southern Franklin County, New York (Paul Smiths, Saranac Inn, Lake Clear, Tupper Lake), eleven standing and one ruin, plus one site with surviving cottages. Great Camps on the National Register: White Pine Camp (Coolidge's 1926 Summer White House, open for summer tours), Northbrook Lodge, Camp Wild Air, Moss Ledge, Prospect Point Camp (Young Life's Saranac Village), Lady Tree Lodge (an 1896 Saranac Inn cottage) and The Moorings on Big Wolf Lake. Also the Paul Smith's Hotel grounds with five surviving hotel cottages at Paul Smith's College, the Lake Clear Junction station, and in Tupper Lake the Oval Wood Dish factory, the mill ruins and stack on the Crossroads of the Adirondacks Trail, and the Sunmount veterans' tuberculosis hospital (now Sunmount DDSO). Sources read: Wikipedia; the National Register records; the Register nominations for Northbrook Lodge and Lady Tree Lodge (NPGallery GetAsset PDFs) and The Moorings (state preservation office PDF, read with the web fetch tool); the Historic Saranac Lake and Tupper Lake local wikis (localwiki.org); the Adirondack Daily Enterprise; the Adirondack Explorer; the Center for Land Use Interpretation; Asylum Projects; the Historical Marker Database; White Pine Camp's own home page. Not checked: the Great Camp forms of 1986 (NPGallery holds only placeholders); building materials and brick at the Oval Wood Dish factory, Sunmount and the Paul Smith's cottages; the Lake Clear station's present owner and use, and which building on the aerial it is; whether The Moorings can be seen from the lake; White Pine Camp's tour times from its own page (only the 2024 newspaper notice gave them). Camp Intermission was written up by another helper at the same time (data_saranaccure_defw) and left out here.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hastings Farmstead | 12 Conservation Road, Dickinson Center, NY (Register 07000872) | Wikipedia: 1896 farmhouse on an 1820s wing, seven outbuildings 1820-1940 | A position (the Wikipedia point is in state forest); not attempted in this batch |
| Paul Smith's Hotel Store | Paul Smiths, NY (Register 80002612) | Historic Saranac Lake wiki (Paul Smith's Cottages, note 7): listed 1980, demolished 1982 | Nothing to see; drop, or mention under the hotel site (done) |
| Saranac Inn site and golf course | Upper Saranac Lake, Santa Clara (Wikipedia 44.34611, -74.31806) | Wikipedia: Prospect House 1864, Saranac Inn from 1886, rebuilt 1912, closed 1962, burned June 17, 1978; golf course and cottages sold separately and the cottages still stand | What can be seen of the inn site; the golf course's own page; the Saranac Inn station (its wiki page is behind a bot check) |
| Wawbeek Hotel site | Route 30, southwest shore of Upper Saranac Lake | Historic Saranac Lake wiki: opened 1889, torn down 1914, later lodge burned March 1980, last buildings torn down after 2008 | Nothing old left by the wiki's account; a vanished site only |
| Tupper Lake Junction station and the Big Mill monument | Depot Street and the Municipal Park, Tupper Lake | HMdb "Function of the Junction" marker shows the railroad station in a photo; the Big Mill (1890-1926, torn down 1930) has a small monument in the Municipal Park | Station's date, use and owner; the monument's words and position |
| Hotel Altamont and other Tupper Lake hotels | Tupper Lake | Named in the Tupper Lake wiki's hotel list | Each page answered a client error to the web fetch tool |

## Tips
- wiki.historicsaranaclake.org (the new home of the Historic Saranac Lake wiki) serves an Anubis bot check to the web fetch tool; the old localwiki.org/hsl/ pages still read with it. localwiki.org/tupperlake/ pages read for some titles (Sunmount, Santa_Clara_Lumber_Company_Mill, Oval_Wood_Dish_Corporation_Factory) and answer a client error for others (Hotel_Altamont, Wawbeek_Hotel, Tupper_Lake_Junction_Station).
- NPGallery's AssetDetail pages for 100xxxxxx listings and for 80002612 are drawn by script (66 characters); the 2014 and 2018 forms (Northbrook Lodge, Lady Tree Lodge) read in full with page.py --all from their GetAsset PDF ids, which the AssetDetail page of the listing prints. Allow two minutes each.
- The state preservation office's PDF for The Moorings (parks.ny.gov/documents/shpo/national-register/...) refused the shell but read with the web fetch tool.
- hmdb.org refuses page.py (403) but reads with the web fetch tool, which only summarises long inscriptions.
- whitepinecamp.com refuses the shell; its home page gives no tour times.
