# az_wkdp: Arizona: Cochise County
state: Arizona
region: az
date: 2026-11-29
places: 10
file: data_az_wkdp.py

## What this batch is
Ten standing places in Cochise County, spread from Bisbee and Douglas on the border to Willcox, Benson, Naco, Hereford and Apache Pass. Facts come from the National Register records and forms (tools/form.py), the HAER card for Hereford Bridge and Wikipedia raw text (Fort Naco, Bear Spring, Grand Theatre). The Stafford Cabin and Bear Spring forms are photograph sheets only, so Bear Spring rests on Wikipedia's quotation of the 1983 form. Not checked: hours, current owners and use for every place (no managing body's page was read; all are marked look-from-the-street with hours '?'), Camp Naco's present condition, Bear Spring's ownership and access. The Grand Theatre's tour status comes from a search summary and conflicts between sources. Pins moved off wrong Register coordinates: St. Patrick's (150 m, onto the church on the aerial; medium confidence), Grand Theatre and Oasis Court (to OpenStreetMap address points; site precision), Camp Naco (onto the barracks quadrangle). The pictures step ran: five chosen, one none (Willcox store). tools/app_smoke.js could not run here (the page failed to load in the browser), so the built site was not smoke-tested.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Stafford Cabin | Chiricahua National Monument (32.00897, -109.36923) | NRHP 75000171, 1879-1913 | Form is photographs only; needs NPS page |
| Bisbee Woman's Club Clubhouse | 74 Quality Hill, Bisbee | NRHP 85000145, 1902, F. C. Hurst | Form has photographs only |
| El Paso and Southwestern Railroad YMCA | 1000 Pan American Ave, Douglas | NRHP 84000647, 1905-1918, T. C. Link | Form has photographs only |
| Kinjockity Ranch | near Hereford (31.38683, -110.22131) | Pueblo Revival ranch 1939-40, Morgan and Sanderson | Private; no public viewpoint found |
| Barfoot Lookout Complex | Chiricahuas | CCC 1935 | No form text |

## Tips
- Register coordinates in Cochise were wrong for the Grand Theatre, Oasis Court, Camp Naco and St. Patrick's: always look at the pin on the aerial; nom.py with the street address found two of them.
- Several Cochise listings are photograph-only forms; Wikipedia raw text sometimes quotes the nomination.
