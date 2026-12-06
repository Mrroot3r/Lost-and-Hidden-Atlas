# leads_esqk

## What this batch is

A scheduled leads session (December 6, 2026) that took twelve leads from `tools/leadq.py next 12`. Outcomes are in `tools/lead_aexs.py`: 3 added, 0 on the map, 3 gone, 0 dropped, 4 nosource, 0 later; 2 left in the queue with no record.

Added (three places):
- **Wyandotte Building**, Columbus, Ohio: Wikipedia and the National Register record (72001013; the Park Service form is not digitized). Present use after Huntington's 2023 sale announcement not checked; brick left `?`.
- **Henry Ford Hospital, the original buildings**, Detroit: Wikipedia and the National Register form (13000671, a district listed 2013). Dates recorded in `built_rghx.py` (work begun 1912, opened October 1, 1915; main hospital finished December 1921 in the note). The 1950s clinic tower is in the listing but is not the subject of the entry.
- **Stone chimney in Willowbrook Park**, Staten Island: NYC Parks' highlights page (read through the web fetch tool, which served a stored copy; `page.py` got HTTP 401) and Forgotten New York. `conf='mixed'`: Parks says only that it is "likely" a mill remnant, and no source dates it. The chimney was not picked out on the leaf-off aerial; the pin is the OpenStreetMap point. Park parking and hours not checked (the lots `parking.py` lists nearby are the College of Staten Island's).

Facts in `facts_nvjk.py`. No picture on Commons for the chimney (recorded as none by the tool); the other two show their Wikipedia pictures.

Where I hesitated:
- **Elks Building, Salt Lake City** closed as nosource: the only text found was a blog (it reads like a plaque: 1923, Scott and Welch, Elks Lodge 85, now LDS Church offices). The building plainly stands; a second source (a Utah Heritage Foundation or South Temple district record) would carry it.
- **Peter Smith School, Fort Worth** closed as gone on the strength of the city's historic schools survey and Historic Fort Worth, which name only the 1910 John Peter Smith school and call it demolished. If the video meant a later school of that name, this is wrong.
- **Old stone church, Shenango Road** closed as gone: the marker implies the 1800 church was replaced after an 1848 fire, but does not say outright that it burned. The Old Stone Methodist Cemetery may survive on Shenango Road.
- **Conway County, Arkansas (Plumerville School, Menifee gym, Cleveland School cafeteria)**: forms read, but the UTM points on both forms fall on an empty field (Menifee) and woods (Plumerville) on the aerial, and I could not pick out either building, so nothing was added and the lead was left open.
- **Snowflake and Taylor pioneer houses**: not reached; left open.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Menifee High School Gymnasium (NR 02000601) | NW corner of N Park St and E Mustang St, Menifee, Conway County, AR | WPA 1938, uncoursed fieldstone, gable roof, two stone-columned porches (form) | Which building it is on the aerial; the form's UTM (15 541291 3889253) falls on an empty field; whether it stands |
| Plumerville School Building (NR 92001193) | Arnold Street, Plumerville, AR | 1925 Methodist church for the Black community, WPA stone veneer 1939, a church again in 1992 (form) | Which building it is; the form's UTM (15 533320 3890450) falls in woods south of Arnold Street |
| Cafeteria Building, Cleveland School (NR 92001194) | Co. Rd. 511, Cleveland, Conway County, AR | Craftsman, weatherboard walls on stone foundation (form) | Position and whether it stands |

## Tips

- The NAD27 UTM references on 1990s Arkansas Register forms can land a few hundred metres from the building (or the building is gone): geocode the address too and compare before trusting either.
- NYC Parks' highlight pages answer HTTP 401 to `page.py`; the web fetch tool read one (as a stored copy).
