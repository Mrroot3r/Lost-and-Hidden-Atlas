# nc_bmrt: North Carolina: Chatham and Surry counties
state: North Carolina
region: nc
date: 2026-12-02
places: 14
file: data_nc_bmrt.py

## What this batch is
Fourteen places in North Carolina (104 before, the thinnest state): Chatham County (Pittsboro Masonic Lodge, Pittsboro Presbyterian Church, the courthouse, Lockville dam and powerhouse, Aspen Hall, the Deep River camelback truss bridge, Ebenezer Methodist Church, Hotel Hadley) and Surry County (the Mount Airy granite quarry, Trinity Episcopal Church, Edwards-Franklin House, Bank of Pilot Mountain, Rockford, Renfro Mill). Sources: the State Historic Preservation Office copies of Register forms (files.nc.gov/ncdcr/nr/CH00nn.pdf and SR00nn.pdf, read with page.py; the form number is not the listing number, so scan the codes), Wikipedia through wiki_raw.py, the Park Service record, and web search results that quote operators' pages. Not checked: interiors, whether anything is open beyond the hours quoted, owners, parking. Pins were looked at on the aerial; three Register or Wikipedia points were moved (Masonic Lodge and Presbyterian Church were on the road, Edwards-Franklin was in a field, Rockford in woods). Lockville and Rockford are `area` pins. The state of the Lockville dam after its 2023 breach and the quarry's current owner and overlook were not confirmed. One build date was recorded (Masonic Lodge cornerstone).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hadley House and Grist Mill | Pittsboro, Chatham County, NC | Register listing 80002807 | No form read; mill may be gone |
| Baldwin's Mill | Pittsboro, Chatham County, NC (35.82639, -79.23444) | Register listing 86000007, a mill district | No source read |
| Pilot Hosiery Mill | Pilot Mountain, Surry County, NC | Register listing 100006855 | No source read |
| Surry County Courthouse | Dobson, NC (36.39608, -80.72335) | Register listing 79001751; form SR0002 is the courthouse theme form | Not read |

## Tips
- Surry County is code SR and Chatham CH on files.nc.gov/ncdcr/nr/; a missing code answers 403, which means no such file, not a block. Only about a dozen CH codes exist.
- form.py has no North Carolina state copy yet; add the files.nc.gov route.
- The Register list and Wikipedia points for Pittsboro's lodge and church fall on U.S. 64; look at a 200 m wide view before trusting them.
