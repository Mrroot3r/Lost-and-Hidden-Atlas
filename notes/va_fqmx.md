# va_fqmx: Virginia: Fauquier County, Warrenton to Upperville
state: Virginia
region: va
date: 2026-11-29
places: 12
file: data_va_fqmx.py

## What this batch is
Twelve standing places in Fauquier County, Virginia (74 places in the state before, 86 after), taken from the county's National Register listings: the 1808 jail (now a museum), Paradise (about 1758), Brentmoor, the Number 18 one-room school, the Mill House (Chinn's Mill), Melrose Castle, Oakley, the Upperville show grounds, Yew Hill tavern (1760), the Vint Hill Farms Station and Cold War Museum, and the villages of Casanova and Upperville. Facts come from the Park Service Register records (`form.py`), the Virginia Department of Historic Resources register pages (`page.py`), Wikipedia (`wiki_raw.py`) and the pages of the Fauquier History Museum and the Cold War Museum, where hours were read. Not checked: anything on the ground; the interiors; who owns the school, and whether it opens; admission prices; the dates of the June horse show; parking at most places. The pins of Oakley, Yew Hill and Melrose were moved from Wikipedia's coordinates (empty field or woods) to OpenStreetMap buildings, and which building is the 1760 tavern, and that the Melrose building is the castle, were judged from the aerial only. The brick answer is "?" wherever no source gave the brick's colour. Melrose's architect differs by source (DHR: Edmund George Lind; Wikipedia: George Washington Holtzclaw); the entry gives DHR's and says so. Yorkshire House and Dakota were left out as modernist/Colonial Revival estates not worth a trip; the search result for the Vint Hill page on one mirror site carried an instruction to an AI that was ignored.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Heflin's Store (Stover's Store) | 5310 Blantyre Rd, Little Georgetown, VA (about 38.8243, -77.7319, unchecked) | Stone store of 1845 by mason John M. Fry, a general store into the 1970s (Register record, DHR) | Wikipedia's coordinate is in an empty field; the building was not found on the aerial |
| Silver Hill Baptist Church and School | Silver Hill Rd (Route 615), Bealeton, VA | African American enclave founded by Thomas Hannibal Coles in Reconstruction (DHR page 030-5180) | No coordinate or description of the buildings read |
| St. James Baptist Church and Cemetery | Bealeton, VA (38.5900, -77.8105) | Register listing 100007186 | No form or page read |
| Waveland, Morven, Galemont, Old Denton, Weston, Waverly | Marshall, Markham, Broad Run, The Plains, Casanova, Middleburg | Private houses and farms with Wikipedia and DHR summaries | Nothing public to see; not written up |
| Marshall, Rectortown, The Plains, Delaplane, Atoka, Catlett historic districts | Fauquier County | Register districts (65 listings were open on gaps.py) | Not read |

## Tips
- Virginia's Register forms are not on npgallery as text; the DHR page at `dhr.virginia.gov/historic-registers/<VLR id>/` has a good paragraph and works with `page.py --all`. Find the VLR id from Wikipedia's infobox ("designated_other1_number") or a web search.
- Wikipedia and Park Service coordinates for Fauquier houses are often 100 to 800 m off (Heflin's, Oakley, Yew Hill, Melrose); OpenStreetMap address points via `nom.py` and `osmnear.py` fixed three. Wikipedia's coordinate for Casanova Historic District is 17 km wrong.
- `choose.py --thinnest` named Virginia while Vermont had fewer places by region count; it ranks regions the tool says are not taken.
