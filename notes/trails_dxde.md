# trails_dxde: trail facts for hikes, read through the owner's Chrome (December 23, 2026)

A scheduled "trails" run (job 15). No new places, no pins, no place text: only `tools/facts_dxde.py`.
22 hikes were taken from `facts.py hikes`. Only five of them had a link to a page of whoever manages the land;
the other 17 are recorded "Later: no link to a page of the land's manager" and nothing of theirs was opened.

## Pages tried

| Place | Page | Opened? | Recorded |
|---|---|---|---|
| otter-brook-preserve-cellar-holes | nature.org, Otter Brook Preserve (The Nature Conservancy) | yes | trail, trail_len 2.4 mi (Wilder Hill Trail, to the cellar hole). The page does not say one way, round trip or loop, so no trail_way. The 1818 mill is on another trail, Ellis Reservoir Trail, 1.5 miles: named in the trail fact. |
| otter-brook-preserve-cellar-holes | nature.org, otterbkmap.pdf (trail map) | opened, but a PDF gives the browser no text | nothing |
| lidar-lutheranville-church-corner-pit | dec.ny.gov, Lutheranville State Forest | yes | Looked: hiking listed, no trail named, no length |
| punta-gorda-light-petrolia | blm.gov press release, December 20, 2023 | yes | trail (Lost Coast Trail, from the Mattole Trailhead); Looked: no length |
| switchback-gravity-railroad | carboncountypa.gov, Mauch Chunk Lake Park trails | yes | trail (Switchback Trail); Looked: no length for it |
| cottage-furnace-estill | fs.usda.gov, Cottage Furnace Interpretive Site | yes | trail, trail_len 1 mi, trail_way one way ("approximately 1 mile past the gate") |

No site showed a robot check, a sign-in or a permission request. No page told the reader to do anything.

## Not checked, and things for a person

- **Otter Brook, 2.4 mi**: that is the whole Wilder Hill Trail as the preserve's page gives it, not a measured distance to the cellar hole, and the page does not say whether it is one way.
- **Cottage Furnace, 1 mi**: the Forest Service's word is "approximately", along a gated forest road.
- **The 17 "Later" hikes** have no manager's page among their links (Wikipedia, the National Register, the USGS map viewer, lighthouse and history sites). Each needs a link to the park's, forest's or agency's own page before this job can read a length: Port Hudson State Historic Site, Doodletown (Bear Mountain State Park), Van Slyke Castle (Ramapo Mountain State Forest), Hampton Furnace (Wharton State Forest), Tripoli mill (White Mountain National Forest), Partridge Run (DEC), Cheat Summit Fort (Monongahela National Forest) are the likeliest to have one. `facts.py hikes --looked` lists them.
- **Tip for the next run**: the browser's plain page text returns only the main article on some sites. On nature.org the trail lengths sit in a "Visit" section outside it and were found only by reading the page's full outline.
- **Parking points**: none of these 22 hikes has a parking point yet, so no two ruins on one trail were found with different ones. DEC's page gives Lutheranville's parking area: Mud Lake Road, 0.8 miles southwest of Moot Road (42.599140 N, 74.619752 W).
