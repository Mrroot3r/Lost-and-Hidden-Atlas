# clinton_ahcp: Clinton County, New York
state: New York
region: adk
date: 2026-12-17
places: 16
file: data_clinton_ahcp.py

## What this batch is
Sixteen National Register places in Clinton County, New York, that the Atlas did not have. In Plattsburgh: The Point, Brinkerhoff Street and Court Street historic districts, the Charles C. Platt Homestead (British headquarters in 1814), the William Bailey stone house, the Hartwell house and its outbuildings, D'Youville Academy and the S. F. Vilas Home. Elsewhere: the Turner Grist Mill and the hamlet of Schuyler Falls, the Peru Community Church (sandstone, 1833), the Lyon Street School, the Mooers Junction station and freight house, the Mooers Riverside Cemetery, the Mooers border inspection station, and the Delaware and Hudson and Carpenter's Flats truss bridges over the Ausable. Sources read: Wikipedia (wiki_raw.py), the National Register records (form.py), the 1982 Plattsburgh City Multiple Resource Area nomination (NPGallery 64000582_text, which has the district building lists), the 2018 Mooers Riverside Cemetery form (NPGallery), the state's copies of the 2025 Schuyler Falls and 2026 Mooers Junction nominations (parks.ny.gov, read with the web fetch tool), the Schuyler Falls grist mill marker (HMdb, web fetch), the Peru Gazette, the Clinton County Historical Association, the Town of Mooers, WAMC and the Governor's office. Not checked: interiors; service times for the Peru church (its own site gave none); which building at the Mooers crossing is the station (pin is 'area'); the second D&H truss and whether trains still use the line; who owns the Platt, Bailey and Hartwell houses now. Most brick answers are '?' because the sources say brick without a colour. No cornerstone, groundbreaking or opening dates were given, so no built rows.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Werrenrath Camp | 55 Island Drive, Dannemora (44.7557, -73.8024) | 1928 limestone-sheathed summer house of the baritone Reinald Werrenrath, by Lionel Moses, with boathouse, ice house and stone gate posts (Wikipedia; Register 10000943) | Whether anything can be seen from a public road; it is a private camp |
| St. Peter's (St. Pierre) Church and rectory | Cornelia Street, Plattsburgh, beside D'Youville Academy | 1865 French Canadian Catholic church and rectory, named in the 1982 Plattsburgh nomination | Not in Wikipedia's Register list; no description or parish page read (rcdony.org refused the shell) |
| W. G. Wilcox House | 45-51 Lorraine Street, Plattsburgh (44.7023, -73.4477) | 1888 Eastlake multiple residence, called "superb" in the 1982 nomination (Register 83001667) | No description beyond that line; not looked at |
| Keeseville Historic District | Keeseville (Clinton and Essex counties) | Register 83001666; listed in both counties' lists | Left for the Essex County batch to avoid two entries |
| Winslow-Turner Carriage House | 210 Cornelia Street, Plattsburgh | 1876 carriage house; the house went in 1977 and Wikipedia says the owner tore the carriage house down in 2020 | Gone: nothing to see |
| Plattsburgh United Methodist Church | 127 Beekman Street, Plattsburgh | Listed 2026; built 1957-1958 by Howell Lewis Shay & Associates, Midcentury Modern | Not wanted (modernist) |

## Tips
- The 1982 Plattsburgh City Multiple Resource Area cover nomination (https://npgallery.nps.gov/NRHP/GetAsset/NRHP/64000582_text) reads with page.py and lists every building in the Brinkerhoff Street, Court Street and The Point districts with dates and materials; the individual Plattsburgh forms are only placeholders.
- Recent New York nominations sit at parks.ny.gov/sites/default/files/<year-month>/SRB_<month><year>_<Name>.pdf; the shell cannot reach parks.ny.gov, but the web fetch tool reads them. A web search for "parks.ny.gov SRB <name>" finds them.
- At the Mooers crossing the Wikipedia coordinate sits on the border; a pin moved north lands on the Canadian station, and the pin check switches to Esri imagery when that happens.
- perugazette.com, rcdony.org and hmdb.org refuse the shell; the web fetch tool read the Peru Gazette and HMdb.
