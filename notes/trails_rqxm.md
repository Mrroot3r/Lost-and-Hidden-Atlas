# trails_rqxm: trail lengths for ten hikes (scheduled run, December 22, 2026)

What this is: job 15, "trails". Ten hikes handed out by `facts.py hikes 10`. The managers' web pages were read in a
browser, read only, in one tab opened for the job and closed afterwards; the PDF sheets among the places' links, which
the browser's text reader cannot read, were read with `tools/page.py` where it could open them. No place, pin or place
text was changed. The pull request holds `tools/facts_rqxm.py` and this note.

## Each page tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| north-madison-iron-works | madisonlandtrust.org/ironwoods-preserve (Madison Land Conservation Trust) | yes, browser | Ironwoods Preserve Trail, 1.7 mi round trip ("Round trip, including the loop, about 1.7 miles") |
| blue-mountain-fire-tower | dec.ny.gov/places/blue-mountain-wild-forest | yes, browser, but the Hiking section (it unfolds on a tap) was not in the text | Later |
| new-england-cement-kiln-woodbridge | woodbridgect.org Bishop West sheet (PDF) | browser: no text from a PDF; page.py: yes | Looked: it gives only "Total trails length is approx. 1.67 miles", all trails together |
| new-england-cement-kiln-woodbridge | woodbridgect.org Trails Handbook, March 2020 (PDF) | page.py: yes | no length in it |
| merry-christmas-mine-hill | pendarvis.wisconsinhistory.org Mine Hill map (PDF) | no: robot check in the browser ("Performing security verification"), left alone; 403 to page.py | Later |
| old-stone-fort-manchester | tnstateparks.com/parks/old-stone-fort | yes, browser; no lengths on it | |
| old-stone-fort-manchester | tnstateparks.com/parks/old-stone-fort/hiking (the park page's Hiking page) | yes, browser | Enclosure Trail, 1.4 mi loop |
| knollwood-ruins-muttontown | nassaucountyny.gov/2839/Muttontown-Preserve | yes, browser | Looked: "miles of marked nature trails", no trail named, no length |
| blue-job-fire-tower | strafford.nh.gov ConservationLands.pdf (the town's sheet) | page.py: yes | Later: no length in it, and the place has no link to a page of the state's, whose forest it is |
| lille-ab | crowsnest.albertacf.com Take a Hike sheet, 2023 (PDF) | page.py: yes | Lille, 6.3 km one way |
| koko-crater-tramway | honolulu.gov/dpr news page | opened in the browser, but only a link to another news item came back as text | Later |
| mormon-flat-breastworks | nps.gov article on the breastworks | yes, browser | Looked: "a steep path to the ridgetop", no length (its "four miles" is the wagon trail to Big Mountain) |
| mormon-flat-breastworks | stateparks.utah.gov East Canyon fees page | yes, browser | names the Mormon Flat Group Campground, no trail |

Not tried: the Wikipedia links, firelookout.org, roslynlandmarks.org, historicplaces.ca, the uleth.ca paper, the scrcog.org
copy of the Ironwoods sheet and the Park Service's auto-tour guide: none is the land manager's page for the trail, or the
answer was already in hand.

Robot check: pendarvis.wisconsinhistory.org. No page told the reader to do anything.

## For a person to look at

- **lille-ab**: the length comes from the "Take a Hike in Crowsnest Pass" sheet, whose makers are Discover Crowsnest
  Heritage, the Frank Slide Interpretive Centre and Community Futures Crowsnest Pass. It is the sheet the place's parking
  point already cites, and the Frank Slide centre is the province's, but it is not a page of the province's own. If that
  is not near enough to "whoever manages the land", take the three trail facts out and record a look.
- **old-stone-fort-manchester**: the Enclosure Trail is the loop round the earthwork itself; the pin is on that loop, so
  the 1.4 mi is the walk round it, not a distance to reach it.
- **blue-mountain-fire-tower**: the DEC page opens in a browser. Its Hiking section needs a tap to unfold, which this job
  did not make; a session with a person present can read it.
- **koko-crater-tramway**: the same: the page opens, the article did not come back as text.
- **blue-job-fire-tower**: needs a link to New Hampshire's own page for Blue Job State Forest before it can be read.

## Two ruins on one trail with different parking points

None seen among these ten.

## Tips

- The browser's text reader returns nothing for a PDF. A PDF link is worth one try with `tools/page.py --all`: four of
  the five here opened that way.
- Tennessee State Parks: `/parks/<park>/hiking` lists every trail with distance and route (loop, one-way).
