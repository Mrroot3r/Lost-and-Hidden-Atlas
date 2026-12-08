# leads_xfvv: Leads finished: Newport, Kiel, Hillsboro, Fairbanks, Custer, South Bend, Birmingham and New Haven
state: Alabama, Alaska, Connecticut, Indiana, Rhode Island, South Dakota, Wisconsin
region: ak, al, ctsw, in, ribay, sd, wi
date: 2026-12-08
places: 8
file: data_leads_xfvv.py

## What this batch is
A scheduled leads run: sixteen leads from `leadq.py next 16`. Outcomes: 7 leads added (8 places, because one lead named both the Kiel Mill and the Hillsboro Condensed Milk Company), 2 onmap, 3 gone, 1 dropped, 2 nosource, 1 later, none left untried. Added: the White Horse Tavern in Newport, the Kiel Mill, the Hillsboro condensery (now Hillsboro Brewing), Fairbanks's Old City Hall (Fairbanks Distilling; Art Deco concrete of 1935, taken as wanted: it is not modernist or brutalist), the CCC-built Peter Norbeck Outdoor Education Center in Custer State Park, the Studebaker Electric Fountain in Leeper Park, East Lake United Methodist Church in Birmingham, and St. Joseph Church in New Haven. Sources: Wikipedia (`wiki_raw.py`), the Wisconsin Historical Society's register and property records, the Park Service record and form for Fairbanks (`form.py`), SAH Archipedia and Bhamwiki (web fetch tool), Indiana Landmarks, Chasing Churches, the parish's own page, and owners' own pages for hours (the tavern, the brewery, the distillery, SD Game, Fish and Parks). Gone: the Hartford County (Seyms Street) jail, torn down after 1977 (now Lozada Park); the old St. Joseph Hospital in Elgin, razed 1973 (now St. Francis Park); Kalamazoo's Central Fire Station, marked demolished by the Kalamazoo Public Library. Dropped: Hamot Hospital in Erie, a working modern hospital complex (the Hamot House is already on the map). Nosource: the Chapel of the Transfiguration at Camp Mitchell, Arkansas, and the Rising Hail Colony, South Dakota (photo-only form, near the Yankton Sioux agency). Onmap: Old Taylor Distillery; Greenwood Cemetery in Lancaster (closed against the crematorium entry in it). Later: Sampson Station, Grafton, NY.

Not checked: everyday hours for the White Horse Tavern (its site gives only holiday hours and a winter break; `hours='?'`); service times for both churches (`hours='?'`, `view`); Leeper Park's own hours; what the Kiel Mill restoration has done since 2020 (pin marks the site at the Fremont Street bridge; the mill was not picked out on the aerial); red brick for the tavern, the Kiel Mill and East Lake (`'?'`). Hillsboro's brick is painted (2023 Commons photograph), so `brick='no'`. The Fairbanks build dates (work began June 1935, finished by the end of 1935) come from the Register form. The Norbeck centre's parking point is the mapped Lovers' Leap lot about 300 m away; parking at the building itself was not checked. Nothing was seen on the ground.

Where I hesitated: Greenwood Cemetery (the video named the cemetery; I closed it as on the map through the crematorium entry rather than add the cemetery as a second pin 300 m away). Kalamazoo's "central fire station": the video does not say which building; the historic Central Fire Station is demolished, and no other building of that name was found. Hamot Hospital: it was not clear which building the video meant; the complex is modern. St. Joseph, New Haven: the parish page says the merger with St. Mary's was 2017 and Wikipedia 2018 (`conf='mixed'`).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Sampson Station | Grafton, NY (OpenStreetMap ruin, 42.79453, -73.44664, on Little Johnny's Trail in Grafton Lakes State Park) | Only the OpenStreetMap ruin point | The park master plan PDFs on parks.ny.gov answer 404; any source on what it was (kept in the queue with `leadq.py later`) |

## Tips
- The Wisconsin Historical Society's property records (`wisconsinhistory.org/Records/Property/HI<number>`) read in full with `page.py` and give wall material and current use; its "Article" pages (CS numbers) now answer 404.
- An address lookup in a small Wisconsin town (Hillsboro) fell 450 m from the building; `osmnear.py ... buildings -g` found the business's building by its OpenStreetMap tag.
- Bhamwiki answers 403 to `page.py` but the web fetch tool read it.
