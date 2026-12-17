# buf_ind_yxtk: Buffalo factories and warehouses, New York
state: New York
region: wny
date: 2026-12-17
places: 17
file: data_buf_ind_yxtk.py

## What this batch is
Seventeen factories, warehouses and works in Buffalo that are on the National Register and were not on the Atlas, all standing and nearly all now apartments or offices: in Black Rock the Linde Air Products Factory (the first oxygen extraction plant in America), the three Chandler Street factories, the Houk wire-wheel works, the Taylor Signal and General Railway Signal factory and the New York Central Black Rock freight house; on the West Side the Buffalo General Electric Company's Terminal Station B, the Mentholatum factory and the Buffalo Milk Company; in the Medical Corridor Trico Plant No. 1 (with the Weyand brewery ice house inside it), the Ziegele-Phoenix brewery refrigeration house and the Buffalo Electric Vehicle Company; downtown and in the Hydraulics the Sibley and Holmwood candy factory, the Hager planing mill, the A&P warehouse and the Kamman Building; on Main Street the Buffalo Meter Company and Parkside Candy. Sources: the National Register records and forms (form.py read the Park Service form for thirteen of them), Wikipedia, and for present use Preservation magazine (Chandler Street, 2021), a July 2026 Buffalo Rising article kept on the state DEC's site (freight house), Kideney Architects (planing mill) and CJS Architects (Mentholatum). Pins are geocoder address points, checked on the aerial. Not checked: the present use of Terminal Station B itself, the A&P warehouse, the Kamman Building and the Buffalo Meter Company (Wikipedia only says each was being converted); the look of the Buffalo Electric Vehicle building (no form read); Parkside Candy's opening hours (the shop's own page was not found, so hours='?'); the red-brick answer where no source gave a colour.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| E. & B. Holmes Machinery Company Building (The Cooperage) | Buffalo, First Ward, Michigan Avenue area (Register 09000376) | Barrel-machinery works 1840-2002; Wikipedia: only the two-story south section survives, home of Resurgence Brewing since 2019, the rest torn down | Which section stands, and whether the brewery is still there (search results speak of Resurgence closing a location); no form read |
| Visco Meter Factory-Buerk Tool Factory | Buffalo, Black Rock, across Grote Street from the Houk works (100007689) | Wikipedia's Houk article: McGuire Group bought it about 2022 after Buerk Tool closed in 2019, planning 33 apartments | No form or record read (form.py read nothing) |
| Barcalo Manufacturing Company Factory | Buffalo, First Ward (100005457) | Listed; the Barcalounger maker's factory | form.py read nothing; no source opened |
| Wood and Brooks Company Factory Complex | Tonawanda (100009162) | Listed | form.py read nothing |
| Aldrich & Ray, Fedders, Continental Baking factories | Buffalo, Upper West Side, Black Rock, Genesee-Moselle (100008405, 100007439, 100007098) | Listed | form.py read nothing for any |
| F. N. Burt Company Factory (500 Seneca) | Buffalo, the Hydraulics (13000053) | Box maker's headquarters, 1901-1926 additions, Niederpruem & Co. engineers and Plumer & Mann; form read | Present use not read; left for want of time |
| Monarch Knitting, Niagara Machine and Tool Works | Buffalo, Genesee-Moselle and Delavan-Grider (100003432, 100002255) | Forms read by form.py (in research/forms) | Not written up for want of time |
| Buffalo Trunk Manufacturing Company Building | Buffalo, 125 Cherry Street (10000027) | Wikipedia: five-story red brick slow-burn factory, 1901-1902 and 1906-1907 | Present use, anything more than the one paragraph |

## Tips
- form.py reads the Park Service form for most Buffalo listings of 2009-2018 and keeps it in research/forms; the summary paragraph is after "Statement of Significance:" in newer forms, and older ones put it after "Section 8 Page 1".
- buffaloah.com, btpm.org, cjsarchitects.com, livingplaces.com and parks.ny.gov refuse the shell here; the web fetch tool read cjsarchitects.com, kideney.com, savingplaces.org and the state DEC's DecDocs PDFs. The DEC brownfield files (extapps.dec.ny.gov/data/DecDocs/<site>/) keep dated Buffalo Rising articles about redeveloped factories.
- For Buffalo factories the ArcGIS geocoder's address point landed on the building in each case tried; the Register record gives the address.
