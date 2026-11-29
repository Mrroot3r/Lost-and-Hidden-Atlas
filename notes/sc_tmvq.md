# sc_tmvq: South Carolina: Spartanburg County taverns, mills and a monument
state: South Carolina
region: sc
date: 2026-11-29
places: 11
file: data_sc_tmvq.py

## What this batch is
Eleven places in Spartanburg County, drawn from the National Register listings the Atlas lacked: three backcountry taverns and farmhouses (Foster's, Smith's, Camp Hill), a Federal plantation house (Mountain Shoals), a water-powered gristmill (Anderson's), a Revolutionary monument, a depot, and four textile and office buildings of the Pacolet and Tyger valleys. Sources: the Park Service record and nomination form for each (tools/form.py), Wikipedia as raw text, and a web search summary of the Tyger River Foundation's pages. Not checked: whether any house is lived in or shown to visitors (all the houses are marked view-only), interiors, parking, and hours for the Cowpens depot and the Drayton Mill shops (hours '?'). Pins are the Register's or Wikipedia's points looked at on the aerial; the Morgan monument and Cleveland Law Range pins are only near the right block. Smith's Tavern has almost no text in its Register record. Only 11 places in a single county, so the spread across the state the task asked for was not reached.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| McMakin's Tavern (Morgan-Stewart House) | Lyman, SC (34.97328, -82.15171) | Clapboard stagecoach stop of c.1790 with Adam-style carved parlours; Register listing 74001876 | The Register point now falls inside a housing development on the aerial: find whether the house stands or was moved or demolished |
| Walter Scott Montgomery House, Bon Haven site | Spartanburg, SC | Bon Haven (Cleveland House, c.1884 brick Second Empire) is described by Wikipedia in the past tense, "was" | Whether it is gone |
| Arcadia Mill No. 2, Pacolet Mills Cloth Room, Marysville School | Spartanburg County | Register listings, mills of 1923 and later | Not read beyond the form's first page |
| Hotel Oregon, Church of the Advent, Palmetto Theater | Spartanburg, SC | Downtown Register listings (Hotel Oregon is 1909 brick) | Not researched |
| Chester County | SC | 18 Register listings left, not touched | Everything |

## Tips
- choose.py --thinnest picks a region; South Carolina had 78 places. A Register point can be badly off for suburban houses (McMakin's): look at the aerial before writing the entry.
- Wikipedia's infobox reference number for Drayton Mill (12000373) belongs to Frank Evans High School in the Park Service list; the mill is 12000882.
- check.py wants archw longer than one word when arch is given.
