# de_xhmv: Delaware: oldest houses, churches, a mill, a camp ground and an offshore light
state: Delaware
region: de
date: 2026-12-02
places: 13
file: data_de_xhmv.py

## What this batch is
Sixth pass over Delaware, taken with `choose.py --thinnest` (104 places before, 117 after). Thirteen places over all three counties: Kent (Town Point, Fourteen Foot Bank Light, Duck Creek Village, Short's Landing Hotel, the Thomas Sutton House), Sussex (Carey's Camp Meeting Ground, the Seaford station complex) and New Castle (Welsh Tract Baptist Church, White Clay Creek Presbyterian Church, Mermaid Tavern, Greenbank Mill, England House and Mill, Mill Creek Friends Meetinghouse). Sources: Register records and forms (`form.py`), Wikipedia raw text, the Public Archives' houses-of-worship pages, the Town of Smyrna's museum page, wccpc.org. Many Kent forms (Bethel, Saxton, Truitt, Watson, Short's Landing, Macomb, Walnut Farm) are only photograph sheets, so those places were left out or rest on Wikipedia's summary. Not checked: owners, parking, interiors, hours at Greenbank (a directory gave second Saturdays April to October, its own site would not open), the Welsh Tract and Mill Creek meeting times, whether the Lindens opens. Brick colour is unrecorded ('?') wherever no source gave it. The Fourteen Foot Bank pin was not seen on an aerial: the imagery server returned a failed tile over open water. Seaford's pin falls on the tracks, so it marks the station area. Carey's Camp pin was moved from Wikipedia's point (a farm crossroads) to the Register list point, where the aerial shows the cabin oval.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Truitt House, Watson Mansion, Macomb Farm, Walnut Farm, Bethel Methodist Protestant and Saxton Methodist churches | Kent County, DE | Register-listed; Wikipedia gives dates and style (Truitt c. 1796, Watson 1906, Bethel 1871, Saxton moved 1893) | Register forms are photo sheets only; no owner or access source read |
| Delaware Boundary Markers (Transpeninsular line, Twelve-Mile Circle) | DE, MD, PA | 94 sites, Register 75002101 | one pin per marker would be needed; a chosen few not researched |
| Old St. Anne's, Middletown | New Castle County | 1768 brick church (Wikipedia); Register 73000519 | Register form is a photo sheet; church site would not open |

## Tips
- Delaware's Register forms for the 1980s Kent County listings are often just photo sheets; the Wikipedia summary is the only description.
- `archives.delaware.gov/historic-houses-of-worship/<name>/` pages read well with `page.py --all`; the page name is not always the Register name (the St. Anne's guess gave 404).
- greenbankmill.org, welshtractbaptistchurch.org and delawarelighthouses.com were guesses that reset; a web search found the real names (greenbankmill.com).
- The pin check cannot draw open water: the lighthouse tile always came back red.
