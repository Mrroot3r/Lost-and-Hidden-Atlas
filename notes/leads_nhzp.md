# leads_nhzp: Leads: covered bridge, lookout, cabins, mansions, a mill village
state: Idaho, Missouri, Montana, Ohio, Oregon, Rhode Island, South Dakota
region: id, kcmo, mt, oh, or, risouth, sd

## What this batch is

A scheduled leads run (`leadq.py next 16`). Sixteen leads were handed out and all sixteen settled: **7 added, 1 on the map, 5 gone, 2 dropped, 1 nosource, 0 later, 0 not reached.**

Added (`data_leads_nhzp.py`):
- Buckeye Furnace Covered Bridge, Jackson County, Ohio (Wikipedia, the HMdb marker text, the Register record). Carries `apart=` to the Buckeye Furnace entry 236 m away: they are two places. Builder from the marker (Dency, McCurdy and Company). Brick `?`.
- Story Mansion, Bozeman (the Montana historical marker on HMdb; Friends of the Story Mansion's home and events pages for the city's purchase in 2003 and the free open house on the first Sunday of each month, noon to 2). The marker names C. S. Haire as architect; the lead's row said an earlier session read Fred F. Willson in the district form. The form was not re-read; the entry gives both and is `conf='mixed'`. The City of Bozeman's own page answered 403. Pin left at the lead's position, `prec='area'` (the aerial cannot pick out the mansion). No Commons picture shows it.
- Kellogg Boy Scout Cabin, Idaho (the Register form from the Idaho State Historical Society, the Idaho Capital Sun, the Idaho Heritage Trust). `cat='landmark'`: `check.py` reads "cabin" as a house, but it is a Scouts' meeting cabin, not a dwelling. Pin `area`.
- Sitting Bull Crystal Cavern Dance Pavilion, near Rockerville, South Dakota (the Register record and form, Wikipedia on the pavilion and the caverns, KXRB on the 2015 closing). The aerial shows the eight-sided roof about 50 m from US 16. Private, sold to a developer in 2020: view only. Whether it still stands as described since the sale is not checked; `conf='mixed'`.
- Calimus Butte Lookout, Oregon (firelookout.com; the federal public-land map puts the pin in the Winema National Forest, which settles the lead's question about tribal ground: the forest has run it since the mid-1970s). Road access and visiting not checked (the Forest Service project page answered 403); `conf='mixed'`.
- Major William Warner House, Kansas City (the Register form, Missouri's copy, and the record). The lead was a row of five Kansas City names: Montgomery Ward warehouse, Christian Church Hospital and Pendergast headquarters were on the map already (`montgomery-ward-warehouse-tension-kc`, `christian-church-hospital-kc`, `pendergast-headquarters-kc`); the Warner House was added and closes the row. The Columbia Building (2006–2012 Wyandotte Street, 1920, Register 00000433; its form is in Missouri's copies) was not added: see Leads.
- Peace Dale Mills and Office Building, South Kingstown, Rhode Island (the Peace Dale Historic District Register form from Rhode Island's preservation office, Wikipedia, the Peace Dale Museum of Art and Culture; Commons was too slow to finish its look, so it has no picture yet). The form and Wikipedia date the Office Building 1856, the museum 1858: both given, `conf='mixed'`. Pin at the village centre, `area`. Museum hours could not be read.

Closed without a place: Three Rivers Filtration Plant (on the map as `three-rivers-filtration-plant-fort-wayne`); gone: Dimmsville Covered Bridge (Wikipedia: collapsed 2017), Murray County Courthouse of 1892 (American Courthouses: torn down 1981–82), Shade (Waterloo) Covered Bridge (NBC4 quoting the Fairfield County Park District: collapsed March 6, 2022), Roley School Covered Bridge (Wikipedia and The Far-Land Legacy: fell in 2016, parts in storage), Southwest Presbyterian Sanatorium (Presbyterian's own history: last original buildings razed 1967); dropped: Schoharie Creek Preserve (a nature preserve; its owner's page names only two undated barns), Mary Ruffner (Moore) Covered Bridge (a walkway on a private farm; nothing read says it can be seen from a road); nosource: Leaf River Central (Paret) tower (only map-name listings found).

Facts recorded in `facts_nhzp.py`; pictures in `pics_nhzp.py`. No build dates recorded (no source gave a cornerstone, groundbreaking or finish date with a day or month). Nothing checked on the ground.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Columbia Building | Kansas City, MO (2006–2012 Wyandotte St.) | Register 00000433, 1920, J. G. Braecklin and George E. Bowling; brick walls on stone (Missouri's copy of the form, first lines) | The form read through; whether it is more than an ordinary commercial block |

## Tips

- `leadq.py done` refuses a reason that mentions a page answering 403 even when another source was read and settles the lead: keep the failed page out of the reason and put it in the note.
- `photo_find.py new` and `look` ran for over five minutes each with no Commons login; start them in the background early.
- Fairfield County Parks (`fairfieldcountyparks.org`) and the City of Bozeman's facility pages answer 403 to `page.py`; NBC4's article quotes the park district's post on the Shade and Hummel bridges in full.
