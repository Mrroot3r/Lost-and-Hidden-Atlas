# on_cjwt: Ontario: more National Historic Sites
state: Ontario
region: on
date: 2026-11-29
places: 10
file: data_on_cjwt.py

## What this batch is
Ten National Historic Sites across Ontario that earlier Ontario batches lacked: Chiefswood (Six Nations), the Ermatinger Old Stone House (Sault Ste. Marie), Buxton settlement museum (North Buxton), Fort St. Pierre site (Fort Frances), Fulford Place (Brockville), Inverarden House (Cornwall), Glanmore (Belleville), Old Woodstock Town Hall, Banting House (London) and Point Abino Lighthouse (Fort Erie). Written from HistoricPlaces.ca (read with page.py) and Wikipedia (wiki_raw.py); the coordinates are those in Wikipedia's list of National Historic Sites in Ontario, checked on the aerial. Not checked: the operators' own pages (most would not open from the shell), so every museum has hours='?'; parking; interiors; who owns Inverarden House. The Chiefswood pin marks the property (the house is hidden under trees), and the Fort St. Pierre pin is a coordinate from Wikipedia's list on grass at Pither's Point, with the fort gone. Ontario's lists give no county gap count (gaps.py cannot count Canada).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Fairfield on the Thames (Old Fairfield) | Longwoods Road between Thamesville and Bothwell, Ontario | National Historic Site 1945: Moravian mission village founded 1792, burned after the Battle of the Thames, 1813; no remains above ground, with Hat Hill Cemetery, a museum and a 1948 cairn (HistoricPlaces.ca id 15726) | A real coordinate: Wikipedia's list gives one that falls in Bothwell village, and Nominatim has nothing; also the museum's hours |
| Forbes Textile Mill | Cambridge, Ontario (43.42751, -80.32016, from Wikipedia's list) | National Historic Site, in Wikipedia's Ontario list | Its description and whether it is open |
| Whitehern, Duff Baby House, Museum of Northern History (Kirkland Lake) | Hamilton, Windsor, Kirkland Lake | Each has a Wikipedia article (house museums; Duff Baby House 1792–98, Whitehern built about 1850, Oakes's chateau 1929) | Pins checked on the aerial, hours, a Register page |
| Goldie Mill ruins; Merritton Tunnel and flight locks | Guelph; St. Catharines, Ontario | Remembered, not read | Everything: no Wikipedia article under the titles tried |

## Tips
- page.py reads historicplaces.ca place pages (id from the {{CRHP|id}} in Wikipedia's list of National Historic Sites); the text is buried in page chrome, so cut after "Share | -->" and before "Character-Defining".
- Many Ontario museums' own sites (ermatingerclergue.ca, fulfordplace.ca, bantinghousenhsc.ca, fairfieldmuseum.ca) fail from the shell; chiefswood.ca and buxtonmuseum.com come back drawn by script, so hours need the web fetch tool or a search result.
- Wikipedia's list coordinates can be a village centre (Fairfield on the Thames) or a spot beside the building (Point Abino fell 65 m from the tower); check each on the aerial.
- choose.py --thinnest gave Ontario at 81 places, which was not thinner than the New England regions in the list; it counts whole states.
