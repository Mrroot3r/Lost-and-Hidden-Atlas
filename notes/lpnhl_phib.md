# lpnhl_phib: National Historic Landmarks, Philadelphia (second half)
state: Pennsylvania
region: pae
date: 2026-12-22
places: 23
file: data_lpnhl_phib.py

## What this batch is

Twenty-three National Historic Landmarks in Philadelphia, the second half of Wikipedia's list: churches, a theatre, a bank, a hospital, small museums, and row houses kept for the people who lived in them. None was on the Atlas under any name. Each was written from its Wikipedia article and the Landmark or National Register form, with the operator's own page where one could be read. Every pin was looked at on Pennsylvania's leaf-off aerial, and the row houses were checked house number by house number. Not checked: the Walnut Street Theatre's tour and box office hours; St. James the Less's services and churchyard hours; whether visitors may walk up to Belfield on the La Salle campus; how to arrange a visit to the Contributionship (its own page was not read); whether Freedom Theatre is in regular use at the Forrest house; how the front of the Tanner house looks today. The Pine Building's opening days come from the city's visitor bureau; the museum's ticket page confirms only that it is closed Mondays and Tuesdays. The Landmark form for the Sully house would not open. OpenStreetMap gives the number 530 to two neighboring houses on Spruce Street; the pin is on the one beside number 532. The PSFS Building, on the same list, was left out: it is an International Style tower of 1932.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|

## Tips

- When `form.py` returns only photographs for a Landmark, the text is often at `https://npgallery.nps.gov/NRHP/GetAsset/NHLS/<reference number>_text`; check that it describes the right building. For the Naval Asylum (72001173), `form.py` gave the form of a different, wooden house.
- On tight city blocks, draw OpenStreetMap's building outlines and house numbers over a `look.py` tile: the middle of an outline can fall in a courtyard (the Forrest house) or on a service wing (Stenton).
