# Hours batch 1 (job 7, Dec 26, 2026)

## What this batch is

Hours look-up for churches already on the map (job 7). No new places and no pins. Six churches were checked and none was given hours: each is recorded as "?" in tools/hours_wkcp.py with the address tried. 812 places still wait for hours.

- Bethsaida Baptist, Furman: its own site's weekend page would not open (404). Only a Christmas service is mentioned in the sources read.
- First Methodist, Talladega: no page of its own found in search; only a marker page.
- First Presbyterian, Eufaula: no own page found; only a marker page. A search hit for a Fayetteville, NC church with a similar name was not used.
- Newbern Baptist: no own page found; only a directory listing.
- Northport Baptist (old sanctuary): church site not found; a Baptist newspaper item only.
- St. Paul's Methodist Episcopal, Anniston: only the Park Service record, no visiting information.

## Leads

- Not reached: the other churches waiting (the first 30 are listed by tools/hours.py list --kind worship). Search results mostly point to directories, so the next session should look for each church's own page first.

## Tips

- The search tool returns link lists only. Read each own-site page with tools/hours.py page before counting it.
- Check that the address on the page is the building's own: several share names with churches in other towns.
