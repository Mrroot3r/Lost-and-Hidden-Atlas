# leads_wmbh: Leads settled: Los Angeles, New Haven, Lafayette and Yanceyville
state: California, Connecticut, Indiana, North Carolina
region: ca, ctsw, in, nc
date: 2026-12-05
places: 4
file: data_leads_wmbh.py

## What this batch is
A leads session (job 3, from the queue, `leadq.py next 12`). Ten of the twelve leads handed out were settled: 4 added, 1 onmap, 2 gone, 1 dropped, 1 nosource, 1 later; two were not reached (the Pocahontas County, WV bundle of four Register listings, and Reid's General Store, NL) and stay in the queue. Added: Elks Lodge No. 99 / Park Plaza Hotel in Los Angeles (Wikipedia), St. Francis Church in Fair Haven, New Haven (the parish's own page and a New Haven Free Public Library postcard record), the 1927 Wells Memorial Library in Lafayette, Indiana, now the Arts Federation's centre (the county library's history page and the Arts Federation's own pages, hours from its site), and the Bartlett Yancey House in Yanceyville, NC (Wikipedia, the Register record, a 2003 auction notice). Read with `wiki_raw.py`, `page.py`, `form.py` and `hours.py page`. Red brick was settled from the Wikipedia pictures for the Park Plaza (pale cast stone, no brick) and the Yancey house (weatherboard, red-brick chimneys); St. Francis and the Wells library stay `?`. Not checked: any interior, parking at three of the four, St. Francis's Mass times (the parish's Mass page is drawn by script), and whether the Park Plaza can be entered outside events. Pins are address points except the Yancey house (Wikipedia point, on a house set back about 150 m from US 158; marked `site`). The St. Francis pin falls on a small building beside what may be the church.

Outcomes and hesitations:
- Elks Lodge No. 99: added. Mid-1920s with Art Deco detail but classical and Beaux-Arts in form, so not a modernist building.
- St. Francis, Fair Haven: added with `conf='mixed'`: the parish gives the basement church as dedicated in 1868 and the upper church in 1869; Wikipedia's Fair Haven article says the first service was in 1867. No source read says the present building is the 1869 one in so many words; the parish's page presents it as "Dedicated 1869".
- Lafayette's old public library: the video's "old library" is not named in the record; the 1927 Wells Memorial Library is the town's old library building that stands. If the video meant the library's earlier home (the old high school at Sixth and Columbia), that one was not looked for.
- Bartlett Yancey House: added as view-only; the Register keeps the address restricted, so no street number is given, and the house stands back from the road.
- Barfoot Lookout Complex: gone (Horseshoe 2 Fire, 2011, Wikipedia). The cistern and stone wall may survive; no source says.
- Tower Hall, Philadelphia: gone, torn down in 1959 for Independence Mall; the only source read is a humorous blog (Philaphilia), so the year rests on it.
- Thorn-Stingley House, Homer: dropped, a private 1945 frame bungalow (Register form read).
- Ohio Club, Columbus: nosource, the building the video meant could not be named.
- Hyde Park and Hanover Place, Kansas City: onmap as the Hyde Park district; Janssen Place has its own entry. Westminster Congregational Church and the Bellerive were not looked at separately.
- Quincy YMCA (Labor Temple): later; the city's landmarks page answered 403.

Pages that failed: quincyil.gov landmarks page (403); presnc.org property page for the Yancey house (404); ncccha.org Yanceyville walking-tour PDF (no connection); Library Company of Philadelphia item pages (403); newhavencatholic.org Mass times (drawn by script).

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- `leadq.py done` names its outcome file after the workspace's own letters (here `lead_wmbh.py`), not after the data file: write the data file after the first `done`, or rename it to match, as this session did.
