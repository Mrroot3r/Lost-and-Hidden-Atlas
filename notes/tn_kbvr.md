# tn_kbvr: Tennessee: Knox County
state: Tennessee
region: tn
date: 2026-12-01
places: 7
file: data_tn_kbvr.py

## What this batch is
Seven older buildings in and around Knoxville, from Knox County's National Register listings that the Atlas lacked: Ramsey House, Marble Springs, Bleak House, Candoro Marble Works, Old City Hall (the former school for the deaf), the Lamar House Hotel and Bijou Theatre, and the Knoxville Iron Company nail factory. Sources: the Park Service's Register records and forms (many forms are only photo sheets with no text), Wikipedia, and the managers' own sites where they opened. Pins were checked on the aerial; Candoro's is only a site-level point inside the works. Not checked: hours for every place that opens (ramseyhouse.org, the Bijou and Marble Springs gave none), parking, interiors, and the colour of the brick at Bleak House, Old City Hall, the Bijou and the nail factory. The batch stays in one county because the claim named only Knox, Hamilton and Hardin with enough Register listings left; it is not a spread across the state.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| L&N Freight Depot and Passenger Station | Western Ave, Knoxville (35.9643, -83.9250) | Register records, 1904 to 1922 | A text source for dates and use |
| Riverdale Mill | Wayland Rd, Knoxville (35.9589, -83.7768) | Register record, 1858 to 1937 | A readable form; the one fetched was mostly unreadable |
| Ebenezer Mill | Ebenezer Rd, Knoxville (35.9236, -84.0734) | Register record, 1870 to 1890 | Its form was unreadable; whether it stands |
| Westmoreland Water Wheel and Gatepost | Knoxville (35.9239, -83.9992) | Register listing 13000949 | Form read only by its first lines |

## Tips
- Most Knox forms are photo sheets: take dates from Wikipedia and say so. `page.py` has no flag `-h`; give it an address first.
- A second batch for another state area should start with a county with real text sources; Hamilton (Chattanooga) has 62 listings left.
