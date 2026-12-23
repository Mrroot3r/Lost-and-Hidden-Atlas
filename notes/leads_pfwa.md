# leads_pfwa: Leads settled: Peacefield, the Cobb House, Kaese Mill and The Cedars
state: Georgia, Maryland, Massachusetts, Mississippi
region: bos, ga, md, ms
date: 2026-12-23
places: 4
file: data_leads_pfwa.py

## What this batch is
A scheduled leads run: 16 leads handed out by `leadq.py next 16`. Outcomes: 4 added, 2 on the map already, 1 gone, 3 dropped, 4 nosource, 1 later, 1 not reached. Added: Peacefield (the Old House) at Quincy, from Wikipedia and the Park Service's hours, fees and directions pages; the T. R. R. Cobb House at Athens, Georgia, from Wikipedia and the museum's own visit page (tours by appointment for now); Kaese Mill at Accident, Maryland, from the 1984 Register form and record; The Cedars (Montgomery House) at Starkville, from the 1985 Register form, whose text layer now reads (an earlier note said the form online was photographs only), and a 2017 Preservation in Mississippi article. Not checked: whether Kaese Mill still stands and still grinds (nothing newer than 1984 was read; the mill could not be made out under the trees on the aerial, so the pin marks the area), and the Cedars pin (the Register list's point, in trees beside the road; a house 50 m west may be it). The Cedars carries conf='mixed': the form says David Montgomery built it and his nephew W. B. Montgomery inherited it; the 2017 article says W. B. Montgomery built it. Red brick is '?' for Peacefield and the Cobb House (no source or picture looked at for it) and 'no' for the frame mill and for The Cedars (its brick ground floor is stuccoed).

Closed: Canadian Pacific Railway Station, Winnipeg, and the Basilica of the National Shrine (on the map). Bodkin Island Light (gone; tower fell 1914, island washed away). Smith Mountain Lookout in California (dropped: firelookout.org lists it standing, but PAD-US has no public land at the point and nothing names an owner or a public way). Rockburn at Elkridge (dropped: private house on a conservation easement; its forge-office origin is only "believed" in the Lawyers Hill form, and nothing says it can be seen from a public way). Howard Neighborhood Historic District, Lee's Summit (dropped: a residential district of ordinary houses; Missouri's copy of the form was read). Hickory Hill and the Old Parsonage at Clermont, New York (nosource: stub only, forms not digitized). The Shoemaker octagonal barn (nosource: one line in Dale Travis's list, a private farm barn with no date). St. Mary's School, Concord, and Highland School, Lowell (nosource: video names; no such building could be identified; the Register's Highland School is in Reading).

Later: Union Furnace site, Hunterdon County (the Trail Conference page that would say the furnace is under Spruce Run Reservoir answered 404; the two HMdb markers read say nothing of what is left).

Not reached: "Rest of St. Joseph" (about 20 Register entries in St. Joseph, Missouri, to read one by one; it is a job of its own, not one lead).

Hesitations: Peacefield carries apart= for the Adams birthplaces, 1.9 km away, though the duplicate rule would not have flagged it; harmless. Rockburn and Smith Mountain were dropped for want of a lawful view on record, not because anything says there is none.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- Older Register forms that an earlier note called "photographs only" can have a readable text layer now: The Cedars (85003003) read in full through `form.py`.
- `facts.py set ... floors` takes whole numbers only: a "two and one half story" building needs 2 or 3 with the words in the how, or the fact left out.
