# lpold_mac: Oldest buildings, Massachusetts, part 3
state: Massachusetts
region: bos, nshore, south, worc
date: 2026-12-23
places: 25
file: data_lpold_mac.py

## What this batch is

Twenty-five of the oldest houses, taverns and jails in Massachusetts, from the third quarter of Wikipedia's list of the state's oldest buildings; every row was added. Read for them: the Wikipedia articles, the National Register forms where there is one, the state historical inventory (names, dates and addresses, from the state's map service), Historic Ipswich, the Old North Church, the Park Service and the societies that run the open houses. Where the sources disagree on a date, both are given; tree-ring dates are named as such. Pins sit on the building shown at the inventory's point and were looked at on the spring 2023 aerial. Not checked: interiors; open hours of the Cornet John Farnum House (no page gives any) and whether visitors can go inside the Old Jail in Barnstable; Parker Tavern's hours after 2024; whether the houses marked "look from the street" are hidden by leaves in summer. Three private homes are marked "ask first" because they probably do not show from a public road: the Old Garrison House in Rockport, the Hoar Tavern in Lincoln and the Hawes-Hunt House in Duxbury. The town's own survey forms for the John Ellis House (Sandwich) and the Caleb Moody House (West Newbury) would not open, nor would the news stories on the Churchill and Stephen Bryant houses.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|

## Tips

- Massachusetts' historical inventory answers the shell as a map layer, with name, date, address, style and designation for each building: https://services1.arcgis.com/hGdibHYSPO59RG1h/arcgis/rest/services/MHC_Inventory_GDB/FeatureServer/0 (ask by TOWN_NAME and ADDRESS in the exact case; UPPER() times out). Building outlines are beside it in Building_Structures/FeatureServer/0. The two together settle a pin in one look.
- The Park Service record page for several Massachusetts numbers shows architects, years and names that belong to other listings (71000078, 74000917, 75000286, 80001682, 79000358). Use the form's words, not the record's, for these.
- When form.py fails on a form, `python3 tools/page.py https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/<number>.pdf -n 200000 --all` often opens its text.
