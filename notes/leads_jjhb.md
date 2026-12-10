# leads_jjhb: Leads: a bus-line hotel in San Diego, a cast-iron hotel over the Shanghai tunnels
state: California, Oregon
region: ca, or
date: 2026-12-10
places: 2
file: data_leads_jjhb.py

## What this batch is
A scheduled leads run: 16 leads from `leadq.py next 16`. Outcomes: 2 added, 7 onmap, 3 gone, 0 dropped, 4 nosource, 0 later; none left untouched.
Added: the Sofia Hotel (built 1926-1927 as the Pickwick Terminal Hotel) in San Diego, and the Merchant Hotel (1880-1884) in Portland, Oregon, with the Shanghai tunnels under it, written as one place because the only lawful way to see the tunnels is the tour from Old Town Pizza in the hotel's old lobby. Sources: Wikipedia (read with wiki_raw.py), Historic Hotels of America, the Pacific Coast Architecture Database and the Gaslamp Quarter Historical Foundation (that page refused page.py with 403; read with the web fetch tool) for the Sofia; Wikipedia, Travel Portland and the tour's own site for Portland. Pins are the Wikipedia coordinates, looked at on the aerial. Brick from the Wikipedia photographs: the Sofia is red-brown brick; the Merchant Hotel's walls are painted or rendered, so no red brick and colour "maybe". Not checked: hours for either (no page read gave hotel or tour times, so hours='?'), interiors beyond the owners' own pages. The Sofia's architect is "Wilber Peugh" to Historic Hotels of America and "William Peugh" to the Gaslamp foundation, so the entry is conf='mixed' and says both.
Onmap: Doheny Library (doheny-memorial-library-usc), Mud Run disaster marker (lehigh-canal-lock-22-mud-run, whose text already names the markers at the lock), Fort Plain earthworks (fort-plain-museum, which already describes the blockhouse site, spring and trenches), Mobile and Ohio depot at Aberdeen, Okak (okak-mission-labrador), Cecil's Mill (cecils-mill-great-mills; owner and visiting still not checked there), Iron Hill ore pit (iron-hill-ore-pits; the exact pit is still unpinned).
Gone: Parkis Mills, Galway (burned by the fire department in 1980, per HMdb's quote of the Galway Preservation Society); the Bellvale iron forge (only the 1932 marker; no source describes remains); the Orpheum Theatre, Kansas City (the 1914 house was razed in 1961, Legends of America).
Nosource, where I hesitated: Chaddock Boys' School, Quincy (Wikipedia gives history but no address and nothing on which buildings stand; the school closed in 2023); First Baptist Dallas "Sunday school building" (sources cover only the 1890 sanctuary, burned in July 2024 and mostly demolished in 2025 with two walls kept for a rebuild; that sanctuary might be worth an entry as a ruin-and-rebuild later); Phi Kappa Psi, Ann Arbor (only that the chapter moved into Chauncey Millen's house in 1892); the Atlantic City post office "of about 1905" (the one source found is about the 1935-1937 post office, demolished in 2010).
No page failed except the Gaslamp foundation page under page.py (read with the web fetch tool instead) and the Illinois HABS PDF habs-il-1256, which timed out after two minutes (it may not be about Chaddock at all).

## Leads
Places you read about and could not finish. One row each. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| First Baptist Church sanctuary (1890), Dallas | Dallas, TX | THC marker: red-brick Victorian sanctuary of 1890; Dallas Morning News (January 5, 2025): burned July 19, 2024, mostly demolished, south and part of west walls kept for a rebuild due about Easter 2028 | A current look at what stands and the church's own visiting page |

## Tips
- dnrhistoric.illinois.gov recordation PDFs can run past page.py's two minutes; run it with a longer timeout or in the background.
