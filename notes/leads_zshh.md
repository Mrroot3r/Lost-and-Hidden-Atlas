# leads_zshh: Leads finished: Brooklyn, Baltimore, Plymouth, Moscow, New Orleans, Lexington, Newark
state: Idaho, Louisiana, Maryland, Massachusetts, Missouri, New York, Ohio
region: id, la, md, mo, nyc, oh, south
date: 2026-12-07
places: 8
file: data_leads_zshh.py

## What this batch is
A scheduled leads run: sixteen leads from `tools/leadq.py next 16`. Outcomes (in `tools/lead_zshh.py`): 7 added (8 places,
because the Moscow lead named three listings and two were added), 1 on the map already, 3 gone, 4 nosource, 1 later, none
left untouched. Added: the Jenkins Trust Company building (Brooklyn), Western Female High School / Booker T. Washington
Middle School (Baltimore), Duxbury Pier Light (Plymouth Harbor), Hotel Moscow and the University of Idaho Administration
Building (Moscow), Banks' Arcade / St. James Hotel (New Orleans), the Masonic College site and its 1934 replica in College
Park (Lexington, Missouri), and the Licking County TB Sanatorium (Newark, Ohio). Sources were read with `wiki_raw.py`,
`page.py`, `form.py` (Register records and forms for the Moscow listings), and the web fetch tool for three pages the shell
could not open (nyc-architecture.com, SAH Archipedia, Phoenix Magazine). Every pin was looked at on the aerial and sits on
its building. Brick: red from the Register forms for the two Moscow buildings, from the chosen Commons photographs for the
Baltimore school and the Lexington replica; the rest are '?' (Bug Light is cast iron, so 'no'). Not checked: any visit on
the ground, parking anywhere, the hours of the Licking County Health Department, the Kenworthy show times, Banks' Arcade
as a hotel (the operator's page answered 403; search results only list it as the voco St. James), and who uses the
Jenkins Trust and Hotel Moscow buildings now.

Outcomes, lead by lead:
- added: Western High School (old building); Jenkins Trust Company; Duxbury Pier Light; Hotel Moscow / Kenworthy / UI
  Administration Building (Hotel Moscow and the Administration Building added); City Bank, part of the Banks' Arcade;
  Central Female College (as the Masonic College site, which it occupied); Licking County TB Sanatorium.
- onmap: Pecos River Bridge at Terrero and Variadero Bridge (both already in `data_nm_wrcv.py`).
- gone: Jayne Building, Philadelphia (demolished 1958); Merchants' Exchange, New Orleans (burned 1960, cleared 1961);
  Clarissa C. Cook Library, Davenport (torn down, delisted 2014).
- nosource: Arizona State Hospital cemetery (one magazine column, no position or access); old Austin city hospital (which
  building is not known, and the Brackenridge site was demolished 2017-21); Odd Fellows Home, Erie (the sources found
  name only the Meadville home); Louisville trolley car barn (several barns, no street given).
- later: Handrahan's Cutting, PEI (islandarchives.ca and kensington.ca pages answered 403; the cross's spot is still unknown).

Where I hesitated:
- Banks' Arcade: the lead was the video's "City Bank", which the video record tied to Banks' Arcade. The surviving arcade
  is a good place in its own right, but whether the narrator meant it is a guess, and no source links a "City Bank" to it.
- Western Female High School: Baltimore Heritage names Alfred Mason as architect; its Upton tour says the City Building
  Inspector. Both are in the text and the entry is `conf='mixed'`.
- Masonic College replica: Wikipedia says one-quarter scale, One Minute Mason 40 percent; both given, `conf='mixed'`.
- Duxbury Pier Light: Lighthouse Friends says ownership passed to Project Gurnet and Bug Light in 2019 but its visitor notes
  still say the Coast Guard owns it; the entry says both.
- Kenworthy Theatre (Moscow) was left out: the Register record files its style as "Modern Movement", and no picture or
  page settled whether the front is modernist, so it was not added under rule 8. It is a lead below.
- University of Idaho Administration Building: three architects (Tourtellotte for the main body, Preusse and Zittle for the
  north wing, Curtis Richardson for the south wing), all from the Register form.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Kenworthy Theatre (Kenworthy Performing Arts Centre) | Moscow, ID (46.73075, -117.00107) | Register 01001305: architect John Thomas, 1926-29; Latah County Historical Society: a 1908 brick opera house bought by Milburn Kenworthy in 1926 and opened as a theatre, now a nonprofit arts centre | A look at the front to settle whether it is modernist (the record says "Modern Movement"); show times from the centre's own page |

## Tips
- `form.py` gave Register records and forms for all three Moscow listings at once; the Kenworthy form is a scan whose OCR read only photo captions.
- HMdb marker pages opened with `page.py` this time (Licking County, Meadville), but the inscription is buried in script text: `page.py -n 6000 -g '<words>'` reads it, grepping the kept copy does not.
- `photo_find.py look` on five places took about nine minutes without a Commons login; run it in one command with a ten-minute limit.
- The built, facts and pics files each got their own four letters (built_ycyy, facts_myjp, pics_yyrg), not the lead file's; that is the tools' doing and seems harmless.
