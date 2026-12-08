# leads_dndy: Leads settled: Louisville, Los Angeles, Whitehall, Hornell, Round Top, Santa Clara
state: California, Kentucky, New York, Texas, Utah
region: ca, ky, tx, ut, wash, wny
date: 2026-12-08
places: 7
file: data_leads_dndy.py

## What this batch is
A scheduled leads session (the queue, `leadq.py next 16`). Sixteen leads were handed out: 6 ended as added (7 places), 0 onmap, 2 gone, 4 dropped, 3 nosource, 1 later; none left untouched. Added: the Schuster Building in Louisville with the surviving front and lobby of the Uptown Theatre (auditorium pulled down 1994); the Los Angeles Memorial Coliseum (open by guided tour, Mondays and Tuesdays, from the Coliseum's own tours page; build dates in `built_gmdm.py`); the brick smokestack left of the Champlain Silk Mills on Poultney Street, Whitehall (NYSDEC brownfield fact sheet plus a local writer's history; the two disagree on when silk work stopped and what the later firm made, so `conf='mixed'`); the Rockland Silk Mill in Hornell, now apartments (State Parks release and Review Board minutes of 2021; the Register form itself could not be found); Moore's Fort in Round Top (HMdb marker and Wikipedia, which disagree on 1828 or 1831, so `conf='mixed'`); and at Santa Clara, Utah, the Relief Society Hall and the stone tithing granary, from their Register forms. Sources were read with `wiki_raw.py`, `page.py` and `form.py`. Not checked: anything on the ground; who owns Moore's Fort now and whether it opens; how well the Whitehall smokestack shows from Route 4 through the trees; the restaurant's hours in the old Uptown lobby; parking at Hornell and Round Top. Pins: the smokestack pin was moved onto the stack's shadow on the New York leaf-off aerial (`prec='site'`); the Relief Society Hall pin is an address-range lookup that falls on the street, and its Commons pictures sit about 120 m away, so it is only `site`. Red brick: Rockland from a Commons photograph; the smokestack from the DEC sheet's words; Schuster, the Coliseum and Moore's Fort left `?`.

Closed without a place: the Ambassador Hotel (demolished 2005 to 2006) and the Mount Adams Incline (demolished from 1952) as gone; John Sealy Hospital (the 1890 building replaced in 1954; what stands is a modern medical centre), the oyster sloop Christeen (a working vessel with no fixed place to be seen), Frog Lake (on First Nation land, part of it held sacred, no page inviting visitors found) and 5 Lexington Avenue, Albany (an ordinary row house) as dropped; the Howard Savings Institution at 770 Broad Street, Newark (one news article, no date or architect), the Casino Theatre in Zanesville (only reader comments guess the building survives) and Torrance State Hospital (nothing read on its buildings) as nosource. The Bradford Apartments in Salt Lake City went back to the queue as later: the University of Utah photo pages a search linked to answered HTTP 418, and no other source named a Bradford.

Where I hesitated: the Santa Clara lead named seven Register listings; two were added (the hall and the granary) and the lead was closed on them. The Hafen, Graff, both Reber and the Leavitt houses are left as a lead below. The Coliseum was filed as `landmark` (a stadium has no kind of its own; other stadiums on the map are `landmark` or `civic`).

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hafen, Graff, Reber (two) and Leavitt houses | Santa Clara, UT (NR 98001462, 98001461, 98001448, 99000214, 99000215; Wikipedia's county list gives each a coordinate) | Register listings; Commons has pictures of the Reber, Hafen and Leavitt houses near the pins | Their forms not read; owners and what can be seen from the street |

## Tips
- `photo_find.py new` and `look` take four to five minutes with no Commons login: run them in the background with output to a file, as PROMPTS.md says; the two-minute shell limit cut the first try.
- The University of Utah digital library (`collections.lib.utah.edu`) answers HTTP 418 to `page.py`.
- `leadq.py done ... nosource` refuses a reason that mentions a page that would not open, even when other sources were read: use `later` then, as it says.
