# leads_ridg: Leads: Louisville and Talladega
state: Alabama, Kentucky
region: al, ky
date: 2026-12-26
places: 2
file: data_leads_ridg.py

## What this batch is
Six leads from the queue. Two became places: St. James and Belgravia Courts in Louisville, and the Alexander White
house at Bemiston. The Plymouth courthouse of 1774 was on the map already. Sources: Wikipedia, the 1972 National
Register form, and the Alabama Historical Commission's application file for the Bemiston district (a 52-page scan,
read as page pictures). Not checked: nothing on the ground; parking; how either place looks today; pictures and red
brick (Wikimedia Commons answered 429, so neither new place has a checked picture); the LiDAR sheets (504).

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The Alabama state register's application files are attachments of the record (FeatureServer .../<id>/attachments). They are often scans: render with pdftoppm and look at the pages; this one gave the house's street number on page 50.
- Run tools/nearby.py on a lead's spot before researching it: two of these six were on the map already (the Plymouth courthouse, and the Weimar sanatorium's cemetery).
