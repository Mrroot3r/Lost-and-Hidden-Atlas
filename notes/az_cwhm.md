# az_cwhm: Arizona: Cochise County
state: Arizona
region: az
date: 2026-12-01
places: 12
file: data_az_cwhm.py

## What this batch is
Twelve places in Cochise County, chosen from the National Register listings the Atlas lacked there (tools/gaps.py): two Forest Service guard stations and a ranger station in the Chiricahua Mountains, the Stafford pioneer log cabin, the Pueblo Revival Kinjockity Ranch, the J. H. Smith store at Dragoon, three old shops in Benson (one is now the town museum), the Douglas railroad YMCA, the Bisbee Woman's Club and the Walter Douglas House. Facts come from the Register records and forms (tools/form.py), Wikipedia articles read as raw text, and the Park Service's 1994 study of the Stafford Cabin. Nothing was checked on the ground. Not checked: current condition and use of every building (the forms are from 1980 to 2004), hours (the Benson museum has `hours='?'` because only third-party listings give times, and they disagree), fees, road and trail conditions to the two guard stations, and whether the Dragoon and Benson shops are open. Pins: the two guard stations and the Portal station fall in dense pine on the aerial with no building visible, so they are `area`; the Walter Douglas House pin falls in a walled yard beside a large house and a larger house stands about 120 m west, so it is also `area`; the Stafford Cabin pin was moved 26 m to a small roofed building by the trail. Pictures: four places got a Commons photograph; the two guard stations have none. Brick is `?` where a source does not give the colour.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Silver Peak Lookout Complex | Coronado National Forest near Portal (31.90569, -109.19940) | Register 87002469, CCC, 1938 | no description beyond the Register record; a hike |
| Barfoot Lookout Complex | near Portal (31.91646, -109.27374) | Register 87002463, CCC, 1935 | same |
| Monte Vista Lookout Cabin | near Elfrida (31.82520, -109.31533) | Register 87002468, CCC, 1933 | same |
| U.S. Inspection Station, Douglas | Douglas (31.33455, -109.55983) | Register 14000242; 1933, Louis A. Simon and James A. Wetmore, Spanish Colonial Revival; a working border port | access and what is visible from a public way |
| Willcox houses and Women's Club | Willcox (32.2547, -109.8346) | Register 87000736 to 87000750; the Women's Club is Pueblo style, 1936, city-owned | forms barely read; need a source for each |
| Mountain View Officers' Club | Fort Huachuca (31.54568, -110.33671) | Register 100000549 | an active Army post; access |

## Tips
- `tools/choose.py --claim --thinnest` gave Arizona at 97 places, a state-level count; several regions in the Northeast have far fewer.
- form.py has no Arizona state copy; most 1990s forms read fine from the Park Service, but 1970s and 1980s ones are mostly photographs.
- The nps.gov/parkhistory online_books pages redirect to a generic History Program page in page.py; the same study as a PDF on npshistory.com reads well.
- photo_find.py gave only unrelated pictures for the two guard stations; Commons has nothing for them.
