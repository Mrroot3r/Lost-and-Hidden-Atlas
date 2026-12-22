# leads_dqjm

## What this batch is

A scheduled leads run on December 22, 2026: 16 leads handed out by `leadq.py next 16`. 15 settled, 1 not reached.

- **Added (5 leads, 6 places):** the old Kansas City Public Library at Ninth and Locust (1895–1897, the Register record, the Missouri copy of the nomination, the city's marker on HMdb, the library's own history); the Denver Municipal Auditorium, now the Ellie Caulkins Opera House (Wikipedia, Denver Architecture Foundation, History Colorado's sketch of Robert Willison); the Thompson Block, Portland, Maine (Wikipedia from the Register form); the Aaron Haines Family Cemetery, Haines Falls (the Register nomination, read in full); and the two Dock Hill Road stone arch bridges, Cornwall-on-Hudson (one lead, two places: Wikipedia stubs and the Register records only).
- **On the map already (2):** Eastern State Hospital administration building, Lexington (eastern-state-hospital-lexington-ky); Topeka State Hospital Center Building footprint (topeka-state-hospital-ks, which covers the hospital site).
- **Gone (3):** the 1850 Masonic Hall, Indianapolis (demolished 1873); the 1899 Baroness Erlanger Hospital (its oldest wings razed 1957); Knox Presbyterian's 1886 stone church, Calgary (torn down 1913).
- **Dropped (1):** Talichito, Schroon Lake: a private summer camp with no public view on record.
- **No source (4):** the National City Bank in Akron (which building is meant cannot be told); the Van Buren School, Davenport (not found in any source read); the Bridgeport Protestant Orphan Asylum (only a postcard caption and an Ellsworth Street address); the Harder Mill, Rensselaer (no record page, placeholder form, New York's file not found).
- **Later (0). Not reached (1):** the Lewis and Clark County, Montana bundle (Summit Lodge, Silver King Ranch, Sheep Creek Bridge, Gehring, Hilger and Wetzstein/Tipton ranches). Its forms were fetched (`form.py`) and two glanced at: the Silver King Ranch is privately owned and vacant, a log ranch 15 miles north-east of Lincoln within the Helena National Forest; Summit Lodge is federally owned, a 1920 rustic cabin 30 miles north-west of Helena. Six listings in one row is a session's worth of work; it was left in the queue rather than hurried.

What was not checked: the Denver auditorium's performance times and whether its walls show red brick; the Thompson Block's brick colour; whether the old Kansas City library still houses an insurance company (that is HMdb's 2019 photograph caption) or lets anyone in; who owns the Haines cemetery and whether it can be seen from the historical society's grounds (the form puts a pond east of the cemetery; the aerial shows one west of the pin); the bridges' spans and what they cross, and the exact spot of the lower bridge (its pin marks the area only).

Where I hesitated:
- Dock Hill Road bridges: thin entries from the Register record and a one-line Wikipedia stub, added because the record and a look at the pin are what `form.py` says is enough; a reviewer may prefer them back in the leads.
- Haines cemetery: the form says privately owned and names no owner; marked look-only, with "ask the historical society next door".
- Erlanger: the 1957 razing names the west and central wings; nothing read says any of the 1899 building survives, so it was closed as gone.
- Knox 1886 church: its demolition in 1913 rests on Waymarking's page quoting the congregation's history.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips

- avenuecalgary.com answered 403 to `page.py`; kxcalgary.com 404 (history page) and 429 (about page). Waymarking carried the congregation's own history.
- New York's Register files for the Harder Mill were not at any of three guessed names under parks.ny.gov/documents/shpo/national-register/; a session with a person present could search parks.ny.gov.
- `photo_find.py new` and `look` run past the shell's two-minute limit: start them with nohup from the first.
