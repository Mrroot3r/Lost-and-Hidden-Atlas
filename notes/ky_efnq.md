# ky_efnq: Kentucky: Madison County
state: Kentucky
region: ky
date: 2027-01-02
places: 21
file: data_ky_efnq.py

## What this batch is

The first full batch for Madison County: 21 places in Richmond, Berea, Bybee, Kirksville, Speedwell and along U.S. 421, all National Register listings or buildings inside a listed district. Facts come from the Park Service's records and forms (`tools/form.py`), Wikipedia (`wiki_raw.py`) and the pages linked in each entry. Every pin was looked at on a 2025 aerial. Not checked: anything on the ground, interiors, most hours and parking, who owns most private houses now, and the present use of Irvinton, the Union Bus Station, the Kellogg warehouse and Bybee Pottery. The Kellogg warehouse, Viney Fork and Kirksville churches have no picture; the University Building's picture was chosen by its title because the preview would not load. About 45 listings in the county are still not on the map: enough for a second batch.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Merritt Jones Tavern | U.S. 421 south of Big Hill; Register point 37.53477, -84.21113 | Log tavern under clapboard on the Wilderness Road (Register 73000817) | No building seen at the point on the 2025 aerial; Commons has a marker and a photograph titled "tavern site" |
| Little Bethel Primitive Baptist Church | Richmond, about 100 m from 302 North Second Street | A handsome brick Gothic church on Commons ("Little Bethel Primitive Baptist Church.jpg") | A source that gives its date and history |
| Glyndon Hotel and downtown buildings | Downtown Richmond district (Register 76000922, 84001815) | District forms read as text by `form.py` | One entry per building, from the district forms |
| Duncannon | John Parrish Lane, Richmond; 37.67742, -84.29590 | Brick house of the 1820s enlarged 1857-58, round icehouse (Register 80001650) | Private and set far back; not written up |
| Farmers Bank of Kirksville, Shearer Store | Kirksville 37.66551, -84.40857; 37.79783, -84.19740 | Small brick bank; antebellum brick store (Register 88003324, 88003314) | Which building on the aerial is the bank or the store |
| Blythewood, Homelands, Rolling Meadows, Dozier-Guess, Simmons, Elk Garden | Rural Madison County | County survey forms of 1985 read as text; roofs seen on the 2025 aerial | Private farmhouses with no picture; look for a view from the road |
| Newby Country Store | Newby, 37.76183, -84.41568 | Register 100011680 (recent) | The form is not online yet |
| Tate Building, Churchill Weavers, Lincoln-area Berea districts | Berea | Forms read or listed (06000814, 13001054, 100005899, 100005909) | Not written up |
| Chenault House | 37.77466, -84.30279 | Already in LEADS.md | Hidden from public roads |

## Tips
- `digitalcollections.eku.edu` (the "Rediscovered" exhibit on Richmond's old houses) resets the connection from the cloud; the Richmond survey forms of 1982 carry much the same facts and read through `form.py` (Multiple Resources of Richmond).
- Commons has a photograph of most Richmond listings (Nyttend, Christopher L. Riley). The Register map's points there are sometimes 200 m to 1 km off (Arlington, Clay House, Union Bus Station, Kellogg warehouse).
- `source/tools/setup.sh` still stops at the topo copy ("Argument list too long"); a temporary copy that uses `find` for that line works.
