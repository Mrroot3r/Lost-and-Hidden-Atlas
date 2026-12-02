# ms_hjzp: Mississippi: Vicksburg, Winona and Madison County
state: Mississippi
region: ms
date: 2026-11-30
places: 12
file: data_ms_hjzp.py

## What this batch is
Twelve National Register places the Atlas lacked, spread over three counties (claimed with `choose.py --thinnest`; Mississippi had 92 places): five in Vicksburg and its edge (Cedar Grove, Anchuca, Duff Green Mansion, Bethel AME Church, the 1935 Confederate Avenue brick arch bridge), Yokena Presbyterian Church south of Vicksburg, four in Montgomery County (Wisteria Hotel, Immanuel Episcopal Church, Stafford's Wells Hotel at Winona), and Chapel of the Cross, the Old Madison County Jail at Canton and the Flora depot in Madison County. Sources: Park Service records and forms (`form.py`), Wikipedia as raw text, the Cedar Grove and Duff Green pages, and web search results that quote the Anchuca, Chapel of the Cross, Winona church and Madison jail pages. Not checked: any interior, who owns Stafford's Wells, Wisteria, Yokena and the Flora depot today, their present condition, and parking. Hours for the Winona church, the Madison jail and Anchuca come from a newspaper item, an aggregator and a visitor-bureau listing, and say so. Brick is `?` where the source does not give the colour. The Madison jail's address lookup was 500 m off the Register point; a Commons photograph's position agreed with the Register point, which is used.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Vicksburg Siege Cave (73001029) | Vicksburg, near the city cemetery | Register form 1973: a two-room Y-shaped cave dug in 1863 by Robert S. Hough | where it is now and whether anything is left; the form gives no coordinate |
| Battery #4 Powder Magazine (100007427) | Vicksburg | listed on the Register, no form digitised | what and where it is; a search found nothing |
| Fonsylvania (84002355) | Fisher Ferry Road, south of Vicksburg | Register record: house of 1825; form is photographs only | a readable description, owner and access |
| Long Moss Plantation House (96000180) | Canton, 305 Quail Road | 1844 Greek Revival planter's cottage, hewn sills, a 24-inch cypress wainscot | access (private), pin check |
| Madison County Courthouse, Canton (82004895) | Canton | Register district of the courthouse square | a description of the courthouse itself |

## Tips
- Register forms for Vicksburg houses are often only photograph captions; the operators' own pages and Wikipedia gave more.
- The ArcGIS address lookup can sit 500 m from the building (Canton jail): check against a Commons photograph's position.
- Statement of significance text in a form is found with `grep -o 'STATEMENT OF SIGNIFICANCE.\{0,1500\}'` on the one-line text.
