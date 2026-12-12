# Architects run, December 12, 2026 (archs_hqnn)

Scheduled architects job (job 11). `archs.py next 30` handed out 30 places, every one marked "tried before" (a page had failed last time). 19 were recorded, each after trying another road (the Park Service's records and nominations through form.py, Parks Canada, museum and historical-society pages found by a web search and read with page.py). The other 11 were not finished in the time and are left in the queue with no row: battery-bienvenue, francesville-carnegie-library, quabbin-gate-52-range, colonial-inn-courthouse-hill-ballston, leland-house-mechanicville, denmar-sanitarium-wv, damm-garrison-dover, louis-miller-museum-hoosick-falls, forbes-textile-mill-hespeler, mountain-iron-carnegie-library-mn, ligonier-carnegie-library. (For Ligonier, the Ligonier Historic District nomination 87001798 that form.py read holds only the photo list, which shows the library but names nobody.)

- Got a name: 4.
  - kingston-penitentiary: William Powers; Edward Horsey (architects), John Mills; William Coverdale (builders), from Parks Canada's national historic site and Main Cellblock pages.
  - carnegie-institute-library: Longfellow, Alden & Harlow, from Carnegie Museum of Art's building page and Carnegie Museums' 125th-anniversary article.
  - myles-standish-monument: Alden Frink, from the Duxbury Rural and Historical Society, backed by Back Bay Houses' biography of Frink.
  - old-stone-house-brownington: builder only, Alexander Twilight, from the Brownington Village Historic District nomination ("decided to build one himself").
- Recorded as looked, nobody named: 8 (canal-town-museum-canastota, banneker-school-parkville-mo, catoctin-furnace-isabella, fort-independence-castle-island, old-town-hall-wilmington, first-presbyterian-church-oklahoma-city, world-museum-of-mining-butte, gulfport-carnegie-library-ms).
- Recorded as later (a page failed again; the tool says this was the second time, so these now rest): 7 (moose-lake-state-hospital-mn: Living New Deal 403; first-congregational-church-janesville: janesvilleucc.org 403; st-roch-chapel-cemetery-new-orleans: Clarion Herald 403; southwick-hall-lowell-textile-school: theclio.com unreachable, Wikipedia 429; brexton-st-josephs-sanitarium-asheville-nc: nps.gov travel pages 404; dowagiac-carnegie-library: leaderpub.com 429; murphy-carnegie-library-nc: townofmurphync.com 403).

Facts recorded (tools/facts_xhmw.py): catoctin-furnace-isabella built_as "iron furnace"; first-presbyterian-church-oklahoma-city style "modified Gothic" (the church's own words); kingston-penitentiary style "Classic Revival" (Parks Canada's words for the Main Cellblock).

Places where I hesitated:
- old-stone-house-brownington: Twilight was the headmaster who built the dormitory when the trustees would not pay; he could be read as the man who had it built rather than its builder. The nomination says he built it himself, so he is recorded as builder, with no architect.
- kingston-penitentiary: Powers furnished the designs and Horsey was architect 1846-69 (later buildings inside the walls); Mills and Coverdale are called master builders. Parks Canada's NHS page lists Coverdale as an architect, the cellblock page as a builder; recorded as builder.
- catoctin-furnace-isabella: the nomination and Wikipedia say stack no. 2 was "built by Jacob Kunkel", but the form calls him "the next owner": recorded as looked, nobody named.
- fort-independence-castle-island: John Foncin designed the 1801-1809 fort; the form names nobody for the 1835-1851 rebuilding that stands. Wikipedia says only that Sylvanus Thayer supervised; not recorded.
- canal-town-museum-canastota: the village page still did not connect, but the Register record gives the architect as Unknown, so recorded as looked.
- st-roch-chapel-cemetery-new-orleans: Father Thevis "built the chapel", but as the pastor who vowed it; not recorded as a builder.

Tips: for Carnegie libraries, search results sometimes point at archipediavm.upress.virginia.edu, a mirror of SAH Archipedia; it reset the connection here too. Parks Canada's dfhd pages open with page.py and list architects and builders by name.
