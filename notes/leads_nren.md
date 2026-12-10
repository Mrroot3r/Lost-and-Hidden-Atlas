# leads_nren: Leads settled: New Haven, the Sand Hills, Bruneau, Estell Manor, the Côte-de-Beaupré and Kansas City
state: Connecticut, Idaho, Missouri, Nebraska, New Jersey, Quebec
region: ctsw, id, kcmo, ne, njs, qc
date: 2026-12-10
places: 6
file: data_leads_nren.py

## What this batch is
A scheduled leads run (PROMPTS.md job 3), handed 16 leads by `leadq.py next 16`. Outcomes, in `tools/lead_nren.py`: **6 added, 0 onmap, 3 gone, 0 dropped, 5 nosource, 2 later, 0 not reached.**

Added: Wolf's Head Old Hall at Yale (Wikipedia's Wolf's Head Society article; architect McKim, Mead and White; completed 1884, recorded in `built_hhpv.py`); the Spade Ranch Store at Ellsworth, Nebraska (Wikipedia and the 2010 Register form, read in full); the Bruneau Episcopal Church (Register inventory sheet, Tourtellotte and Hummel); the Estellville Glassworks ruins in Estell Manor Park (New Jersey Historic Trust, two HMdb marker texts, the Noyes Museum's tour); Maison Racine at Sainte-Anne-de-Beaupré (Canadian Register statement); the Phillis Wheatley School and Willis Chapel AME Church in Kansas City (African American Heritage Trail page, Missouri DNR notice). Facts in `facts_mjsz.py`, pictures in `pics_cvsn.py` (Wolf's Head has none: Commons showed only the neighbouring Yale buildings).

Gone: St. Anthony Hospital, Columbus (old building torn down 1970, Wikipedia); Frye's Opera House, Seattle (Great Fire 1889, PCAD and Seattle Theatre History); the 1913 American National Insurance building, Galveston (demolished 1972; Waymarking's Medical Arts Building page). Nosource: the Minnehaha Building, Sioux Falls; the Fresno fairgrounds buildings and Tacoma's gas company (the video names no building); the 1805 grist mill at Philadelphia, NY (history read, nothing on what is left or who owns it); Kiser Station, Kentucky (form read in full, but the house could not be found on the aerial and nothing says it can be seen from a public road). Later: the Appleton Block, Lowell (UMass Lowell's inventory PDF answered 503) and the Szypenitz church, Alberta (the University of Alberta Sanctuary page would not connect; the position is still missing).

Not checked: hours for the Spade Ranch Store (no page gave any; `hours='?'`) and for Estell Manor Park (atlanticcountynj.gov answered 403 to every page); present use and owner of the Bruneau church (an antique store in 1982); Maison Racine's owner; the Willis Chapel service times. Bruneau's pin is OpenStreetMap's church building and is marked as the area only: the aerial could not pick the church out. Red brick: Estellville `some` (a Commons photograph shows a red-brick chimney), Wheatley/Willis Chapel `no` (Commons photograph shows siding), Wolf's Head `?`.

Where I hesitated: the Kansas City lead was six places in one row. Linwood Presbyterian, Christian Church Hospital and the Vaccaro building were already on the map; St. Stephen Baptist Church was left out because the heritage trail calls it "buff brick, modern in style" (1945–47, rule 8); the Marks and Garvey district was not found in Wikipedia's list or any page read. The lead is closed as added with the Wheatley school; the district is in the table below. The Wheatley/Willis Chapel entry is thin (one heritage-trail page and the state's notice; no form online yet) and carries `conf='mixed'`.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Marks and Garvey district | Kansas City, MO (east of Troost) | Named in an older lead row among 2004–2026 Register listings | Not in Wikipedia's Kansas City list; its real name, number and a source |
| Medical Arts Building (1929 ANICO annex) | 21st and Mechanic, Galveston, TX | Andrew Fraser's Art Deco annex of the demolished 1913 ANICO building; in the Strand district (Waymarking page) | A first-hand source and a pin |
| Kiser Station | off Peacock Road, near Paris, KY | 1785 stone house, Register 77000601, form read in full | Where the house is, and whether any public road gives a view of it |

## Tips
- Kiser Station's Register form is at `https://npgallery.nps.gov/GetAsset/decf4003-a990-4c4d-9da4-bc70b7364a82`; the asset `form.py` reads (07f3e53e…) is only the photo sheet.
- atlanticcountynj.gov (Atlantic County parks pages and their PDFs) answered 403 to `page.py`; the New Jersey Historic Trust and HMdb carried the glassworks.
- `photo_find.py look` on four places ran past two minutes; start it in the background as PROMPTS.md says.
