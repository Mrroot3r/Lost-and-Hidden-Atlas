# roc_ind_fnjc: Rochester industry and river, New York
state: New York
region: wny
date: 2026-12-17
places: 17
file: data_roc_ind_fnjc.py

## What this batch is
Seventeen National Register listings in the city of Rochester that the Atlas did not have, on the theme of industry, commerce, river and canal: the Old Stone Warehouse (1822, Medina sandstone, on the old canal junction), the Andrews Street stone-arch bridge (1893), the Charlotte-Genesee Lighthouse (1822, a museum with hours), the Lehigh Valley Railroad station (1905, Dinosaur Bar-B-Que, with hours), the Naval Armory-Convention Hall (1868, Geva Theatre), the Rochester Savings Bank (1927, McKim, Mead & White), Sibley's (1904-1924), and the factories of the casket (Court-Exchange), clothing (Michaels-Stern, Hickey-Freeman), furniture (Michelsen), button (Shantz), check-protector and sterilizer (Todd-Wilmot Castle) and optical (Wollensak, Kirstein) trades, with the 1936 fire headquarters and the O'Kane Market. Sources read: Wikipedia (wiki_raw.py), the Park Service records for every listing, the Register forms of Shantz, Todd-Wilmot Castle, Wollensak and Sibley's (the others are not digitized), the Park Service weekly list for Hickey-Freeman's address, rocwiki (Old Stone Warehouse, Button Lofts), the Rochester library's adaptive-reuse page (Stein/National Casket), and the pages of the Lighthouse society, Dinosaur Bar-B-Que, Geva, Buckingham Properties, the New York Housing Conference, Park Grove Realty and Catenary Construction. NOT checked: red brick for most factories (sources say "brick" without a colour, so brick='?'); the present use of the Kirstein Building, the O'Kane buildings and the Rochester Savings Bank after 2016; parking at the lighthouse; which building at 185 North Street is the 1936 fire headquarters (OpenStreetMap's point is 130 m from the Register's); no built dates were recorded, because no source gives a cornerstone, groundbreaking or opening date.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| J. Hungerford Smith Company Factory | Rochester, NY (Register 100007141, no position in the list) | Listed on the Register | Address, any source beyond the list row; form.py found no record |
| Vacuum Oil warehouse ruin | Rochester, NY, west bank of the Genesee (OpenStreetMap ruin 43.13688, -77.62043) | The City of Rochester runs a Vacuum Oil brownfield cleanup and a South Genesee River Corridor Brownfield Opportunity Area; ExxonMobil bought former Vacuum Oil properties in 2023 (Rochester Business Journal headline) | What the mapped ruin is, its date, and whether anyone may see it; contaminated land under cleanup |
| Greece Dry Dock | Greece, NY (OpenStreetMap ruin 43.18654, -77.70716) | A mapped ruin with that name | Any source on what it was |
| New York State Barge Canal at Rochester | Genesee River crossing, Genesee Valley Park | Part of the 2014 Barge Canal listing (14000860; the form is 2.8 million characters) | Which structures at Rochester are visitable; not read |
| Cohen-Andrews Building | Downtown Rochester (85002853) | Register records only | Left for a later batch |

## Tips
- From this session's shell, rocwiki.org, geneseelighthouse.org, libraryweb.org, thenyhc.org, nps.gov, governor.ny.gov, parks.ny.gov and livingplaces.com all refused to connect (proxy 403); the web fetch tool read every one of them. npgallery.nps.gov (form.py) worked from the shell.
- form.py ny "<name>" for the 2022 Hickey-Freeman listing and for J. Hungerford Smith printed nothing; the Park Service weekly list (nps.gov, via the web fetch tool) gave Hickey-Freeman's address.
- The ArcGIS geocoder (geo.py) puts 142 Exchange Street at the wrong end of the city; the street is now Exchange Boulevard.
