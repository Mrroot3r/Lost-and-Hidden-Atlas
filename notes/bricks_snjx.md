# Brick run, December 1, 2026 (bricks_snjx)

Scheduled brick job (job 6). Places came from two `brick.py list --n 40` draws and were tried one at a time with `brick.py look`, with a one- to two-minute wait between fetches. Every answer comes from a photograph that was opened and looked at. For Rose Hill and Stewart Indian School, the Wikipedia article's words on the walls were used as well. No fire brick was recorded. Wikimedia refused several requests (HTTP 429), never three in a row. The session stopped at its 40-minute limit. About 45 minutes of work.

- Recorded: 16 places.
  - yes: 2. some: 5. no: 9.
  - Colour: red 6, mixed 1, dark 2, painted 4, none 3.
- Left unset: the places listed under "Where I hesitated", and the rest of the draws, which were not reached.

## Where I hesitated

- **danville-carnegie-library-war-museum, liberty-carnegie-library-in** (no, dark). Brick that looks dark brown to purple-brown in the photograph, not red. A person who has seen them may call it red-brown.
- **montevideo-carnegie-library-mn** (yes, red). The brick looks orange-red. It was called red, not buff.
- **cherokee-carnegie-library-ia** (some, mixed). Tan brick walls over what looks like a red-brown brick basement storey. Spruces hide much of the front.
- **castle-on-the-hill-sioux-city** (some, red). The main building is rough red sandstone. The annex at the right looks like red brick, from its finer coursing.
- **central-mine-keweenaw** (some, red). Frame houses; the only red brick is the small chimneys.
- **stewart-indian-school-carson-city-nv** (some, red). One building of a stone campus; the only red brick is a chimney.
- **avery-downer-house-granville** (some, red). Wooden house; a red brick chimney shows behind it.
- **fort-henry-kingston** (no, none). From the main gate and battlement only: grey limestone. Any brick in the casemates was not seen.
- **rose-hill-plantation-union** (no, painted). The house brick is stuccoed (Wikipedia). The 1850s brick kitchen was not seen.
- **pon-pon-chapel-ruins.** Black-and-white photograph: brick walls and a stuccoed end, but the colour cannot be told. Left unset.
- **rutger-park-mansions-utica.** The picture shows the Conkling House only, with painted or stuccoed walls; Munn's Castle was not seen. Left unset.
- **community-house-no-2-new-harmony.** The picture shows red brick Harmonist buildings, but it is not labelled as Community House No. 2. Left unset.
- **fairhaven-carnegie-library.** Smooth painted walls over a stone base. Whether brick is under the finish cannot be told. Left unset.
- **peoria-state-hospital-bartonville.** The picture is of the Bowen Building (stone) only, and the place is the whole hospital. Left unset.
- **joliet-iron-works.** Concrete ruins with a few red brick fragments in the rubble; too slight to call. Left unset.
- **texas-governors-mansion.** White-painted walls, and no source read says what is under the paint. Left unset.
- **janesville-carnegie-library-senior-center.** The list's picture is the "Janesville Public Library", maybe not the Carnegie building. Not fetched.
- **mount-moriah-presbyterian-port-henry, beth-shalom-synagogue-kc, sixteen-to-one-mine-alleghany, charter-street-cemetery-salem, robertsdale-pa, wompatuck-bunkers, kankakee-state-hospital-il, bitumount-oil-sands-plant, pueblo-city-park-zoo.** For each one, the article's pictures are of the town, a map, an engraving, an aerial view, a bird or a modern entrance, not the place. Left unset.
- **rogers-island, lainhart-farm-altamont, coochs-bridge-historic-site.** The article names no picture. Left unset.

## Not finished

- west-tampa-carnegie-library was refused (429) twice, so it was not seen.
- The second draw (texas-governors-mansion onward) was barely started.

## Tips for the next session

- For a place whose only Wikipedia link is a "List of Carnegie libraries in …" page, run `tools/wiki_raw.py` on the list. Then grep the cached text in research/wikiraw/ for the town's row and pass that row's File: name to `brick.py look <id> <Special:FilePath address>`. This saves a wasted fetch of the list's first picture.
- Waiting 90 to 150 seconds between fetches kept the 429 refusals from coming three in a row.
