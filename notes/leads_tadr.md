# leads_tadr: Leads settled: the Seaside Institute, a Geneva bank, a school cupola, two Kalamazoo fire houses, an Otisville cottage, the Mote-Morris House, the Myers Building, old St. Vincent, a Paducah courthouse and the Narcotic Farm
state: Connecticut, Florida, Illinois, Indiana, Kentucky, Michigan, New York
region: ctsw, fl, hud, il, in, ky, mi, midh, wny
date: 2026-12-22
places: 11
file: data_leads_tadr.py

## What this batch is
A scheduled leads run (`leadq.py next 16`). Of the 16 leads handed out: 10 added (11 places, since the Kalamazoo lead named two fire houses: Old Fire House No. 4 and Engine House No. 3), 0 onmap, 1 gone (the first Hotel Vancouver, 1888, demolished about 1913; the third hotel is already on the map), 1 dropped (Sand Creek Massacre National Historic Site: a memorial landscape, no building or remains), 3 nosource (East Side High School's old building in Saginaw; which Maryland Casualty building in Baltimore; the "Baptist church with a dome" in Oklahoma City), 1 later (Whalen Bottling Plant, Troy: the Park Service record answered HTTP 504 twice, no form or state copy, nothing else found). None left untouched. Sources were read with `wiki_raw.py`, `form.py` (the Seaside Institute's form text layer; records for the Geneva bank and Old Fire House No. 4) and `page.py` (SangamonLink and the Springfield Business Journal for the Myers Building; the Indiana Architecture Database, Ivy Tech and the IBJ for old St. Vincent; the Kentucky Historical Society marker page and HMdb for the McCracken courthouse; Kentucky Historic Institutions for the Narcotic Farm; the City of Leesburg's 2021 release for Mote-Morris; the Town of New Lebanon's May 2021 newsletter PDF for the school cupola in Shatford Park; fbcokc.org's history page). Every pin was looked at on the aerial: old St. Vincent moved onto the old front; Old Fire House No. 4 and the Dodge-Greenleaf House set to area (the building could not be picked out). Not checked: any interior; present use of the Geneva bank and Engine House No. 3 (empty in 2013); Mote-Morris tour days (hours='?'); exactly where in Shatford Park the cupola stands; how much of the Narcotic Farm (an active federal prison) shows from the road. Red brick was settled only for the Myers Building (tan brick, from its Commons picture: 'no'); the rest are '?'. Pictures: the Myers Building got one; none fitted old St. Vincent or the McCracken courthouse.

Hesitations, for a reviewer:
- McCracken County Courthouse (1940 to 1943, WPA): no source read and no picture seen names its style. Nothing says it is modernist, but a 1940s courthouse could be stripped classical or moderne: a look at a photograph would settle whether it belongs (GUIDE section 5, rule 8).
- The Lebanon Springs cupola entry carries the school's Wikipedia link, so its page may show a picture of the school, which is gone.
- Myers Brothers: the lead was "a store sign in a photograph"; it was settled as the Myers Building, the store's 1925 flagship, which SangamonLink and the Business Journal describe.
- Narcotic Farm: the pin is the street address of the federal medical center (area); Wikipedia says opened May 15, 1935, the Kentucky Historic Institutions page dedicated May 25, 1935: both kept.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| First Baptist Church (1912 sanctuary) | Oklahoma City, OK | The church's history page (fbcokc.org/history): a gothic sanctuary of 1912 with stained glass and a Casavant organ | Address, pin, a second source; it may not be the domed church the video meant |
| The Rotunda (Maryland Casualty Company headquarters, 1921) | Baltimore, MD (39.3362, -76.6305) | Wikipedia: the 1921 Maryland Casualty building by Otto Simonson, made a shopping centre in 1971 | A read of what survives of the 1921 building and a pin check |

## Tips
- `leadq.py done <key> added <id>` must be given as separate words; passing the key and id as one quoted string fails with "the outcome is one of", which reads as if the outcome word were wrong.
- facts.py refuses a bare "Wikipedia" as the how; give the source's words.
- The Park Service record service answered 504 for two newer listings (100000742, 100013038) while older ones read fine.
