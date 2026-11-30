# hours_rwqz: hours for 29 museums, house museums and historic sites in the US and Canada
state: several (DC, LA, VA, TN, AZ, NV, MT, DE, HI, NC, NH, ND, WV, AL, MS, OR; British Columbia, Ontario, New Brunswick, Nova Scotia, Saskatchewan)
region: several
date: 2026-11-30
places: 0
file: hours_rwqz.py

## What this batch is
An "hours" session (PROMPTS.md type 7): no new places and no pins. Only two churches were still waiting anywhere: Bethesda Presbyterian, McConnells SC, and Byrd's A.M.E., Clayton DE. Neither has a page of its own that a search turns up (the Bethesda Presbyterian site that comes up first is the church in Bethesda, Maryland, 7611 Clarendon Road), so they were left unrecorded for another try. The rest were museums, house museums and historic sites. Twenty-nine places were recorded: 21 with hours (or a closure) from the page of whoever runs them, read in the session, with the address or town checked; 8 as `?`.

Hours recorded, each from its own page: Planet Word (Franklin School), National Postal Museum (Smithsonian page, read through the web fetch tool), White House of the Confederacy (American Civil War Museum), Governor's Palace (Colonial Williamsburg, web fetch tool; tour times only, no days), Ryman Auditorium daytime tours (web fetch tool), Magnolia Mound (BREC), Emily Carr House, Chiefswood, Yarmouth County Museum, Balmoral Grist Mill (Nova Scotia Museum), Beaverbrook House (2026 summer dates), Prince Albert Historical Museum (Prince Albert Historical Society), McAdam Railway Station (only "daily tours closed for the season"), Paris Gibson Square, Greenwell Store (Kona Historical Society), Children's Museum Tucson (Carnegie library; web fetch tool), Cape Blanco Lighthouse (BLM: season only), Lydia B. Cannon Museum, Milton DE (hours given with an exhibit that runs to December 12, 2026: re-check in 2027), Ruby Valley Pony Express cabin and Glendale School (the hours of the museums on whose grounds they stand).

## Closed or changed (a person should look)
- **Dumbarton House, Washington DC**: its own page says it is "closed for the foreseeable future for an HVAC overhaul". Recorded as closed, without --open.
- **First White House of the Confederacy, Montgomery AL**: firstwhitehouse.org now serves an Indonesian gambling spam page; the domain has been taken over. Recorded `?`. If the place text links that address, take the link out.
- **Magnolia Hotel (Mardi Gras Museum), Biloxi MS** (not recorded): the Mississippi Gulf Coast heritage page gives the Coastal Mississippi Mardi Gras Museum's address as 792 A Howard Ave., not the Magnolia Hotel at 119 Rue Magnolia. The museum may have moved out of the hotel: check the place text.

## Pages that would not open, or gave no times (recorded `?`)
| Place | Page tried | What happened |
|---|---|---|
| First White House of the Confederacy | firstwhitehouse.org | Domain taken over (spam) |
| Helmcken House, Victoria | royalbcmuseum.bc.ca/visit/helmcken-house; node/13723 | First returned an image, second a 404 |
| Hubbell Trading Post, Winslow AZ | winslowaz.gov visitor center page | Drawn by script ("client challenge"). The nps.gov Hubbell page is the Ganado site, a different place |
| Hunter House, Marlinton WV | pocahontashistorical.org | No hours on the page |
| Orangedale Railway Station NS | novascotiarailwayheritage.com/orangedale | Only 2018 hours |
| Rosalie, Natchez | rosaliemansion.com, rosalie.net | "Schedule a tour", no times; rosalie.net nearly empty |
| Stone School, Newmarket NH | newmarketnhhistoricalsociety.org | "Hours of operation are in our program of events and on Facebook" |
| Wilton Soo Line Depot ND | wiltonnd.org | City office hours only |

## Leads not finished (not recorded, free for the next session)
- Auburn, Natchez: natchezpilgrimage.com says tours Wed-Sun 10-4 on the hour, but that is a tour company's page, not the garden club's that runs the house.
- Oakland B&O station MD: garrettcountymuseums.com/hours gives Wed-Sat 10-3 (May to Autumn Glory) but names the History and Transportation museums, not the station.
- Soldiers and Sailors Memorial Hall, Pittsburgh: its home page gives no regular hours; the visit pages tried were 404.
- Kirby's Mill, Medford NJ: medfordhistory.org/open-houses lists only the Cross Keys School and the Haines-Tomlinson House.
- Langlade County museum, Antigo WI: only a chamber directory found.

## Tips for the next session
- Many of the remaining "open" places in New York, Missouri and Michigan are post offices, hotels and haunted-house attractions; earlier sessions already found the USPS pages useless. Museums are scattered one or two per state: the quickest way to find them is to filter the waiting list for "museum" or "historical society" in the name or note.
- Smithsonian, Colonial Williamsburg, Ryman and Children's Museum Tucson refuse the shell (403/406) but open with the web fetch tool.
