# later_vfgw: the later pile, read through the owner's Chrome (December 22, 2026)

A scheduled run of job 13. Twelve places, one tab of its own, read only. No new places, no pins.

## Each page, whether it opened, and what was recorded

Build dates (`tools/built_vfgw.py`):

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| francesville-carnegie-library | pulaskionline.org/fstpl/ | the county site's own 404 page | later (second time) |
| hotel-symmes-aylmer | en.wikipedia.org/wiki/Symmes_Hotel | yes: Wikipedia has no article of that name | looked |
| hotel-symmes-aylmer | historicplaces.ca place 9202 | yes: built 1831, no closer date | looked; material stone |
| denver-warren-carnegie-library-co | history.denverlibrary.org/history-denver-public-library | yes: contracts 1912, "opened in the summer of 1913" | looked; material brick; limestone, style Italianate |
| first-baptist-church-jackson-mi | michiganstainedglass.org building 208-792-639 | yes: "Date Built: 1870" only | looked; and architect J. R. Lewis |
| prospect-place-trinway | en.wikipedia.org/wiki/Prospect_Place | yes: "built in 1856" only | |
| prospect-place-trinway | gwacenter.org/faqhistorical | no: did not finish loading in one try | later (second time) |
| title-building-birmingham | bhamwiki.com/w/Title_Building | no: robot check, left alone | later (second time) |
| title-building-birmingham | oldphotogallery.com/?p=175805 | yes: a photograph "circa 1906", no dates | |

Architects (`tools/archs_kqar.py`):

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| woodburn-carnegie-library-or | Newberg library's Carnegie passport PDF | no readable text | later (second time) |
| north-reformed-church-watervliet | troyirish.org/?p=486 and ?p=1456 | yes, both: nobody named for this church | looked; fires 1900 and 1924 |
| first-presbyterian-church-independence-mo | theclio.com/tour/855 and its entry /tour/855/15 | yes: "erected in 1888", nobody named | looked; material brick |
| west-tampa-carnegie-library | hcplc.org/hcplc/locations/wtp | the library system's own "Not Found" page | later (second time) |
| huyck-felt-mill | albanyhilltowns.com Rensselaerville - Then and Now | yes: nobody named | looked |
| saddlemire-homestead-knox | albanyhilltowns.com Saddlemire Homestead and Historic Homes (Knox) | yes, both: nobody named | looked |

Count: 15 pages tried, 11 opened and were read, 4 did not (two were the sites' own not-found pages, one robot check, one that did not load). One place got a name, seven were recorded as looked, five as later.

## Robot checks

- bhamwiki.com ("Performing security verification"). Left alone.

## What was not checked, and tips

- The Jackson church's architect rests on the Michigan Stained Glass Census page alone, which spells him "J.R. Lewis", of Jackson.
- The fires at the North Reformed Dutch Church are recorded as "damaged": the page says "two disastrous fires – in 1900 and 1924" and no more.
- The Francesville library's page and the West Tampa branch's page are gone from their addresses (the sites answer with their own not-found pages); a new address for each would be needed, which this job may not go looking for.
- theclio.com tour pages open in a browser, and each stop has its own page at /tour/<n>/<stop>.
- albanyhilltowns.com opens in a browser.
- No page told the session to do anything.
