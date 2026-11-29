# hours_atdf: hours for the last 7 waiting churches and 19 museums, libraries and halls
state: several (Mississippi, Saskatchewan, Indiana, Missouri, Michigan, Wisconsin, Oregon, Iowa)
region: several
date: 2026-11-29
places: 0
file: hours_atdf.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. `tools/hours.py` showed only seven places of worship still waiting anywhere (four in Mississippi, three in Saskatchewan); all seven were looked up. After that the list without `--kind worship` was worked: Indiana Carnegie libraries, Missouri museums, then museums in Michigan, Wisconsin, Oregon and Iowa. Twenty-six places in all: seventeen got hours from the page of whoever runs them, read in the session, with the street or town on the page checked against the place; nine are recorded `?`.

Hours recorded:
- Sts. Donatien and Rogatien, Prud'homme: Diocese of Saskatoon page for the parish (84 Government Road). It gives no fixed time: Sunday Mass rotates with Vonda and St. Denis; the times are in the bulletin. Open.
- Notre Dame de la Nativité, Zenon Park: Diocese of Prince Albert parish locator (801 2 Ave W, Zenon Park), Mass times by two-month season for 2026. The Atlas text says "On Park Road"; the diocese gives 2nd Avenue West. It is the one Catholic parish in the village, but a person may want to check the street. Open.
- Libraries (each page shows the Carnegie building's street address): Winchester, Kirklin, Colfax, Hebron, Frankfort, North Judson, Scottsburg (main branch), Sullivan (main library), all Indiana. Colfax's page prints Tuesday and Thursday as "10:00 pm – 5:00 pm", plainly a typing slip, recorded as 10-5.
- Waupaca Carnegie Library (Holly History and Genealogy Center, 321 S. Main): Waupaca Historical Society.
- City Opera House, Traverse City: box office hours on its own site.
- Flavel House, Astoria: Clatsop County Historical Society.
- Reid School (Deschutes Historical Museum), Bend.
- Hangar B, Tillamook Air Museum: the page says winter hours are seven days 10-4, but the same page's hours box shows every day closed; both are said in the entry.
- Clarinda Carnegie Art Museum.

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Shubuta Methodist, Shubuta MS | searches | Only directories; no page of its own |
| Washington Methodist, Washington MS | searches | Only Visit Natchez and directories |
| Kingston Methodist, Natchez MS | kingstonmethodist.org | That site is Kingston United Methodist in Kingston, New Jersey, not this church; nothing else of its own |
| Pine Ridge Presbyterian, Natchez MS | searches | Only Visit Natchez and newspaper stories |
| St. John the Baptist Ukrainian Orthodox, Buchanan SK | uocc.ca parish pages | None of the St. John pages found is Buchanan; the Ukrainian Catholic eparchy has a different Buchanan church (Holy Ghost) |
| Central Police Station (National Military Heritage Museum), St. Joseph MO | searches | No site of its own found |
| Dillingham-Lewis Museum, Blue Springs MO | searches | No page of the historical society found |
| Pleasant Hill Historical Society Museum MO | searches | Only directories |
| Belton Historical Society Museum MO | searches | Only directories |
| Yaquina Bay Lighthouse OR | yaquinalights.org tours page | Gives no hours; says to call Oregon Parks' Beverly Beach office, 541-265-4560 |

No church was found to be closed or sold.

## Left for the next session
- Many Indiana library sites (warren.lib.in.us, vbpl.lib.in.us, clintonpl.lib.in.us, orleans.lib.in.us, pierceton.lib.in.us, unioncity.lib.in.us, westlebanon.lib.in.us, salemlib.lib.in.us, myjclibrary.org, princetonpl.lib.in.us) refuse the shell's network, and shoals.lib.in.us, roachdale.lib.in.us and the Owensville Evergreen page are drawn by script. They were not recorded `?`, so they stay in the list for a session whose web fetch tool can open them. The Indiana State Library's public-library directory (PL-Directory-2026.pdf) gives each library's own web address.
- Linton's Carnegie building is now the Carnegie Heritage and Arts Center; the Linton library's hours page is for its new building at 95 SE 1st St, so it was not used.
- Carroll County Historical Museum, Carroll, Iowa: the carrollcountymuseum.org site is the Carroll County museum in Delphi, Indiana. Do not use it.
- Brooklyn, Queens and New York Public Library branch pages, and the U-M Union pages, refused or came back empty to the shell.

## Tips
- Check the address on every page: two of the likeliest-looking pages this time (Kingston, Carroll) were for a namesake in another state.
