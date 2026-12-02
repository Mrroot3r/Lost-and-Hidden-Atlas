# nb_pvlc: Saint John, Fredericton, Hampton, Gagetown, St. Stephen, St. George, Cardigan, Perth-Andover and Caraquet, New Brunswick
state: New Brunswick
region: nb
date: 2026-12-02
places: 11
file: data_nb_pvlc.py

## What this batch is
Eleven places in New Brunswick (106 on the map before, 117 after), spread from Saint John and the Fundy shore to Caraquet and the upper Saint John River: the Cathedral of the Immaculate Conception and the Barrack Green Armoury in Saint John, the Hartt shoe factory in Fredericton, the Hampton gaol, the Queens County and Victoria County court houses, the St. Croix cotton mill site and the Ganong candy factory in St. Stephen, the Letete Passage (Green's Point) light tower, the Welsh Chapel at Cardigan and Hotel Paulin in Caraquet. Region nb was claimed with `choose.py --thinnest`. Each entry was written from the Canadian Register of Historic Places page, read with `page.py --all` (description, heritage value, character-defining elements, architect, builder); the first pins came from Wikipedia's lists of National Historic Sites and of historic places by county, then ArcGIS address points where the list point was off, each looked at on the aerial. Pictures came from `photo_find.py`; the Armoury and the Ganong factory are recorded as red brick from a picture and the Register's words. Not checked: opening hours (no managing body's page was read, so every `hours` is `?`), parking, what is inside any building, and owners beyond what the Register says. Three more churches I wrote up first (St. Anne's Chapel of Ease and St. Paul's United Church in Fredericton, St. Luke's at Gondola Point) turned out to be on the map already under the same ids (`nb_hrvk`) and were dropped.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Fort Nashwaak (Naxoat) | Fredericton, NB (45.9618, -66.6254 on Wikipedia) | National Historic Site, 1691 French fort; Register id 13272 | The Register page would not load from here and no remains were confirmed |
| Fort Nerepis | Woodmans Point, Grand Bay-Westfield, NB | Register id 13166: the fort's remains and exact place have never been found; a cairn and plaque mark it | Nothing to see; only worth adding with a source for the cairn's spot |
| Tonge's Island | Sackville, NB (45.85311, -64.27777) | Register id 14586: capital of Acadia 1678-84; a low hill on the Tantramar marsh, no structures | An accessible viewpoint and parking from a source |
| Meductic Indian Village / Fort Meductic | Lakeland Ridges, NB | Register id 14831, National Historic Site | Whether the Wolastoqiyik community invites visitors, and a page for it (Native-managed ground) |
| St. Andrews Historic District | St. Andrews, NB (45.07316, -67.04738) | Register id 7785; the page reset the connection | The page; a better use is its separate buildings |
| Sussex Ginger Ale Factory, Depot Hotel, Church Avenue Fountain | Sussex, NB | Register ids 8696, 8714, 8697 | The pages and pins |
| Marshlands Inn, Powell Block and the Sackville main street blocks | Sackville, NB | Register ids 4099, 6851 and others in the Westmorland County list | The pages |
| Grand Manan: Marathon Inn, North Head Show Hall, Church of Ascension, Gannet Rock and Long Eddy Point lighthouses | Grand Manan, NB | Register ids 16393, 15925, 15785, 7874, 21093 | The pages and pins |
| Opera House, Governor's Mansion, Bremner Hotel | Miramichi, NB | Register ids 4866, 8866, 5628 | The pages and pins |
| Caraquet Convent, Saint-Isidore and Sainte-Rose-de-Lima churches | Gloucester County, NB | Register ids 7946, 2494, 2322 | The pages and pins |
| Bank of New Brunswick Building (Prince William Street) and the Saint John uptown blocks | Saint John, NB | Register ids 12142, 10799 (Old City Hall) and others | The pages; they are parts of the streetscape already on the map |

## Tips
- Wikipedia's "List of historic places in <County>, New Brunswick" pages (`wiki_raw.py "<title>"`, then read `research/wikiraw/<title>.txt`) carry each Register id, name and a coordinate in `{{HPC row}}` templates; reading the ids out with a few lines of Python gives the whole province's list at once, and the Register page for an id loads with `page.py --all https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=<id>`. About one page in five resets the connection.
- My own check of which places were already on the map missed some in an earlier batch file, because I searched for `N('id'` and some files format the call differently. Run `build_sites.py` early (it stops on a duplicate id) or `dupes.py` before writing text, not after.
- `photo_find.py new <file>` does not list a place that has a Wikipedia article with a picture, but `look` will still run on it if you name it, and `set ... none` then records a "none" that hides that article's picture; delete such a row from the pics file.
- Commons photographs of a lighthouse are tagged where the photographer stood (500 m from the Green's Point tower); do not move a pin to a photo's position without looking at the aerial.
