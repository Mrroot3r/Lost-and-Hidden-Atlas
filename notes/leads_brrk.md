# leads_brrk: Leads finished: Saginaw, Seattle, Portland (Maine), Beaver Meadow, Custer State Park, Jackson
state: Maine, Michigan, New York, South Dakota, Washington
region: cny, mes, mi, sd, wa, wash
date: 2026-12-08
places: 6
file: data_leads_brrk.py

## What this batch is
A scheduled leads run: sixteen leads handed out by `leadq.py next 16`. Fourteen were settled and two were not reached. **Added (6):** First Presbyterian Church, Saginaw (state marker of 2012 on HMdb and the Tiffany census); Plymouth Pillars Park, Seattle, the four columns of the demolished 1912 Plymouth Congregational Church (Wikipedia, the Pacific Coast Architecture Database, Seattle Parks' page); the Baxter Library Building, Portland, Maine (Wikipedia, Greater Portland Landmarks, Maine Memory Network); the former Beaver Meadow Hotel, Otselic, New York (Pomeroy marker on HMdb and its 2019 and 2023 photographs, which show the house standing); the State Game Lodge in Custer State Park (National Register form 83003007 with text, the CCC Museum of South Dakota, the resort's page); Maxwell Farm, Jackson, New York (Wikipedia and the Register record only; the form is not online). **On the map already (2):** the Fort Wayne Carnegie library (`fort-wayne-carnegie-library-site`) and the Moose Factory Staff House and blacksmith shop (both described in `moose-factory-centennial-park`). **Gone (1):** the Branchport trolley depot (only a marker beside a modern building). **Nosource (3):** Parkersburg's Community Bank and Old National Bank (video names that no source tied to a building), the Seaside Hotel in Atlantic City (a postcard page gives 1873 to 1930; nothing on its fate). **Later (2):** Louis Miller Museum hours (the society's site reset the connection; the town's pages answer 404) and Pioneer Methodist in Walla Walla (learnofchrist.com 429, the pipe-organ database 400, nothing else found). **Not reached (2):** the LiDAR leads at Beaver Meadow State Forest (pit near bemsf31) and Monroe State Forest (msf4); both need the LiDAR job's sheets and an ownership check.
Not checked: hours for any of the six (the Game Lodge's resort page gives none; all are `hours='?'`); red brick for five of the six (`'?'`: only the Saginaw church, buff stone on its Commons photograph, and the Beaver Meadow house, sided frame with a red brick chimney on the HMdb photograph, were seen); service times for the Saginaw church; how much of the Maxwell Farm barns shows from County Route 61 (the aerial shows the farm group about 150 m off the road). The Game Lodge pin was moved about 80 m onto the large lodge building on the satellite picture; which roof is the 1922 lodge and which the later wings was not told apart. The Custer State Park Museum (Peter Norbeck Visitor Center, 83003008), named in the same lead, was not added: its form is photographs only and the CCC Museum page says it is to become an outdoor education center.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Custer State Park Museum (Peter Norbeck Visitor Center) | Custer State Park, SD (Register list 43.765556, -103.383889; 83003008) | Register record: Harold Spitznagel, 1934 and 1936; CCC Museum of South Dakota: built by the CCC in 1934, stone and log, to be repurposed as an outdoor education center | What it is used for now and whether visitors may go in; the form is photographs only |

## Tips
- `leadq.py done ... nosource` refuses a reason that mentions a page answering 404 or a reset, even when other pages were read: say only what was read, or use `later`.
- `photo_find.py look` on four places took about eight minutes without a Commons login: start it in the background with nohup and read the log.
- For a Michigan marker, the HMdb nearby list holds the full inscription in a hidden `inscription<number>` block of the cached page: search `research/pages/` for it to get the marker number.
