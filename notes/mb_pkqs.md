# mb_pkqs: Manitoba, second scatter
state: Manitoba
region: mb
date: 2026-12-02
places: 9
file: data_mb_pkqs.py

## What this batch is
Nine places across Manitoba: three Exchange District buildings in Winnipeg (Confederation Life, Union Bank, Pantages Playhouse), the Gabrielle Roy House in St. Boniface, and, outside the city, the Fort la Reine Museum (Portage la Prairie), the Marine Museum of Manitoba (Selkirk), the Churchill Rocket Range, and the Brockinton site and house near Melita. Each comes from its Manitoba Historical Society page (read with page.py --all, which also gave the coordinates), with Wikipedia (wiki_raw.py) for the Playhouse, Gabrielle Roy and the rocket range. Not checked: hours for every open place (no operator page could be read except a 2015 one for Fort la Reine), ownership and parking, who owns the Brockinton land, interiors, and whether the Churchill Northern Studies Centre lets visitors onto the range. Brick colour is "?" everywhere except the two Brockinton entries (stone house, no brick). Fort la Reine's pin was moved about 60 m south onto the village buildings. The Brockinton photo candidates were a sign for a different site, the Brockington Pound, so those two have no picture.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Union Bank Annex | 500 Main Street, Winnipeg (49.89856, -97.13888 is the Confederation Life, not this) | Has its own MHS page (unionbankannex) and a national plaque beside it | Not read; a separate entry may be wanted |
| Winnipeg Law Courts | Kennedy Street, Winnipeg | National Historic Site, 1916, in the Wikipedia list | No MHS page found under the guessed addresses; no source read |
| Canadian Pacific Railway Station (Higgins Avenue) | Winnipeg | National Historic Site, 1906, in the Wikipedia list | Not read |
| Fort La Reine national historic site | Portage la Prairie (about 49.951, -98.328 per Wikipedia) | Fort of 1738 by La Verendrye on the Assiniboine | Where the site is marked and how to see it |
| Sea Horse Gully Remains | Churchill area | In the Wikipedia list of national historic sites | Not read |
| Brookside Cemetery | Winnipeg (49.9205, -97.2224) | National Historic Site per the Wikipedia list | Not read |

## Tips
- The Manitoba Historical Society's pages (mhs.mb.ca/docs/sites/<slug>.shtml) read well with page.py --all and give a coordinate; slugs are guessable (curl for 200 versus 302).
- tools/wiki_raw.py --rows does not work on Canadian lists; the national historic sites list had to be fetched raw with curl and read by hand.
- choose.py --thinnest worked but gave Manitoba, which already had 106 places across eight earlier batches; the list of unfinished national historic sites above is what is left of the easy ones.
