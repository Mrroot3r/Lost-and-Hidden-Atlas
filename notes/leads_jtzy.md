# leads_jtzy: Leads: an iron foundry, a log blockhouse, a crossroads house and a fur-trade fort
state: Alberta, Louisiana, New York, Oregon
region: ab, la, midh, or
date: 2026-12-09
places: 4
file: data_leads_jtzy.py

## What this batch is
A scheduled leads session: sixteen leads from `leadq.py next 16`. Outcomes: 4 added, 2 onmap, 5 gone, 0 dropped, 4 nosource, 1 later, 0 not reached. Added: the Leeds Iron Foundry building in New Orleans (SAH Archipedia and New Orleans Historical, both read with the web fetch tool because `page.py` got connection resets; they differ on the foundry's founding year, 1824 or 1825, so `conf='mixed'`); the Fort Yamhill blockhouse in Dayton's Courthouse Square Park (Oregon Encyclopedia, the City of Dayton's park history page, HMdb 114311, Wikipedia); the Jug Tavern in Ossining (Wikipedia, which draws on the Register nomination, and the owners' site jugtavern.org); and Fort Assiniboine National Historic Site and its museum in Alberta (Parks Canada, Woodlands County's museum page for hours, the Canadian Register picture page, Wikipedia). Onmap: Vernon School, Kansas City, Kansas (`vernon-school-kck`; its area pin is still not on the school, which this session did not fix since it lives in another batch) and the Arcade Hotel, New Orleans (Wikipedia's Banks' Arcade: the "new Arcade Hotel" of 1859 was part of the arcade, whose surviving third is the St. James Hotel, `banks-arcade-new-orleans`). Gone: Wonderland Park on Ackerman Island, Wichita; the Colonial Theatre, Wichita; the Western Saving Fund Society headquarters, Philadelphia (1967); the old Federal Building at Fifth and Court, Des Moines (razed 1968, Federal Judicial Center); the East Lake Atheneum, Birmingham. Nosource: Corporation Hall, Green Island; the N.Y.O.&W. depot, New Berlin; the Wright and Callender Building, Los Angeles; the 1868 "Memorial Hospital", Portland, Maine. Later: CFB Cornwallis (historicplaces.ca id 11236 answered HTTP 500). Not checked: hours for the Leeds building (the Preservation Resource Center's site answered 403) and for Courthouse Square Park; interiors of all four; red brick for the Jug Tavern and Fort Assiniboine. The Leeds building's brick answer ('no', colour 'maybe') is from Commons pictures of its painted cream front.

Hesitations. Fort Yamhill blockhouse: every source read (the city's current park page, the Oregon Encyclopedia, HMdb photographed 2017, Wikipedia) puts it in Dayton; a person who knows the park could confirm it is still there. East Lake Atheneum: closed as gone because Bhamwiki says the site was bought in 2001 for a middle school that opened in 2006, though it does not say in words that the old building was pulled down. Western Saving Fund Society: the video does not say which building; the headquarters at Tenth and Walnut is gone, and no standing building of the society was found. Fort Assiniboine: the museum is a building in the Hudson's Bay style on the site, not the post; the entry is marked `st='marker'`, with the cairn and plaque.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The web fetch tool asks for approval on a historicplaces.ca address typed from a lead row, and in a scheduled run the wait costs five minutes: fetch only addresses a web search returned.
- `photo_find.py new` runs past the two-minute limit even for four places when Wikipedia is slow; start it in the background from the first try.
