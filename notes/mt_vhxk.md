# mt_vhxk: Montana: Gallatin County
state: Montana
region: mt
date: 2026-12-03
places: 13
file: data_mt_vhxk.py

## What this batch is
Thirteen standing buildings in Gallatin County, Montana, spread over Three Forks, Gallatin Gateway, Bozeman, Big Sky, West Yellowstone and Willow Creek, from the Park Service's Register records and forms, Wikipedia (read with wiki_raw.py), the Big Sky Community Organization and Museum of the Yellowstone pages, and Clio. Not checked on the ground: interiors, present owners and use, and opening hours for the Sacajawea Hotel, Hotel Baxter and Eagle's Store (their own sites would not open or gave no times; web-search directory listings were not used, so hours are "?"). The Register and Wikipedia points for Hotel Baxter (2 miles off), the Bozeman fish hatchery (open meadow) and Crail Ranch (1.5 miles off) were wrong and were replaced after looking at the aerial; the Baxter pin comes from the street address and marks the block. Brick is "?" where no source was read. Pictures: Baxter, the Union Pacific dining hall and Stateler church chosen from Commons by name and position; the others have none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Madison Hotel and Cafe; Kennedy Building; Union Pacific water tower | West Yellowstone (44.6582, -111.1007) | Listed in the Register (83001067, 83001065); Commons has photographs | A source for dates and use |
| Hamill, Bohart, Kolble and other Bozeman house listings (87001814 etc.) | Bozeman | Register records exist | Their forms were not read; the 1987 districts could be written as one place each |
| One-room country schools (Rea, Pass Creek, Sedan, Springhill, Pine Butte and others, 81000341 to 81000364) | Gallatin County | Register records exist | Forms not read |
| Story Mansion (South Willson Historic District) | Bozeman (45.67291, -111.03946) | Form read in part: architect Fred F. Willson et al. | Present use and a readable description |
| Three Valleys State Bank, Methodist Episcopal Church | Three Forks | Register listings 05000256, 00001566 | Forms not read |

## Tips
- The Register points given by tools/gaps.py and Wikipedia were far off for three places in this county: look at every pin on the aerial and geocode the street address when the pin is in open ground.
- The Museum of the Yellowstone's own page says it is closed for 2026; most West Yellowstone businesses' sites refuse tools/page.py.
- W() already returns a link pair: write links=[W('Title'), ...] and do not wrap it.
