# hours_dqjn: hours for the last two churches and a few of the leftover places that take visitors
state: several (Newfoundland and Labrador, Oklahoma, Mississippi, Alberta, Prince Edward Island)
region: several
date: 2026-12-02
places: 0
file: hours_dqjn.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only two places of worship were still waiting anywhere (Oklahoma one, Newfoundland and Labrador one); both were done. The rest of the waiting list (about 65 places) is almost all working hotels, shops and commercial buildings rather than museums, and few of them run a page of their own that gives visiting hours. Nine places were looked up: one got hours, eight are recorded `?`.

Hours recorded (address on the page checked against the place):
- Our Lady of Mercy Church, Port au Port (Aguathuna): its own site, ourladyofmercynl.com (101 Main Street, Aguathuna on the page). Heritage church and museum, weekdays 10 to 4:30 until June 28, daily 10 to 4:30 June 29 to August 30. Open. The page does not say when the season begins, so the row says only "until June 28".

Not checked: nothing was seen on the ground and no telephone call was made.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| Beth Israel Temple, Muskogee | search; the Register record | No page of its own; the place note already says it is not an active synagogue |
| Union Agency (Five Civilized Tribes Museum), Muskogee | fivetribes.org (home, contact, tours, shows) | The museum's own site (dated 2014) gives address and telephone but no hours; https:// does not connect, http:// does. Only travel listings give times |
| Round Island Lighthouse, Pascagoula | roundislandlighthouse.org; the state Gulf Coast heritage page | Own site would not connect from here and the web fetch tool needs an approval an unattended run cannot give; the heritage page gives no times |
| Lord Nelson Orange Lodge (Heritage Theatre), Woody Point | writersatwoodypoint.com/heritage-theatre | Page reads but gives no opening times (an events venue) |
| Strathcona Hotel, Edmonton | strathconahotel.com | Reads; lists only event dates and times, no regular hours |
| Fairholm, Charlottetown | fairholminn.com | Reads; an inn's booking page, no visiting hours |
| L&N Depot, Ocean Springs | oceanspringschamber.com | 403 |
| L&N Depot, Pascagoula | searches; the Gulf Coast heritage page for the Scranton museum | No operator page found |

No church was found closed or sold.

## Tips for the next session
- No place of worship waits anywhere now; the job is down to museums and, mostly, working hotels and shops. For a hotel, "the hotel takes guests at all hours" is not a visiting hour, and its own page rarely gives one: the owner may want to decide whether the hours job should skip hotels (they could be left `open` with no hours row, or recorded `?` in bulk).
- The shell's network reaches few sites; the web fetch tool opens only addresses that came back in a search, so put the operator's domain in the search to get its page among the results.
- Elora Drill Shed: a Wellington Advertiser story says the LCBO leased the front in 1972 and calls it the village's liquor store, but its title ("prior to LCBO store") leaves open whether the LCBO is still there. The LCBO store page that came up in search was an Ottawa store. Not recorded.
