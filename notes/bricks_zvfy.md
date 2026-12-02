# Brick run, November 30, 2026 (bricks_zvfy)

Scheduled brick job (job 6). Places came from `brick.py list` (one draw of 40, then one of 60 filtered to places with their own Wikipedia article); about 50 were looked at one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. Wikimedia refused pictures (HTTP 429) four times, never three in a row; the Tomhannock church's one picture was refused every time and was given up. The session stopped at about 45 minutes.

- Recorded: 33 places.
  - yes: 7. some: 4. no: 22.
  - Colour: red 10, mixed 1, none 12, painted 5, buff 3, dark 2.
- Left unset: the places below, and the rest of the two lists (not looked at).

## Where I hesitated

- **cobblestone-inn-oak-orchard, avery-depot-id, orchard-house-concord** (some, red). Cobblestone, wooden and clapboard buildings; the only red brick is the chimneys, recorded as "some" because the guide counts a chimney.
- **strand-theatre-plattsburgh** (some, mixed). Front of white stucco with dark red-brown brick piers; the side wall is a browner, paler brick.
- **newberg-carnegie-library-or** (yes, red). Red brick walls, but the pilasters are buff brick.
- **maple-grove-davis-house-stjo-mo** (yes, red). The only picture is of the rear, from a distance through trees; the red brick is plain all the same.
- **emmanuel-episcopal-norwich** (no, none). The church is stone; the parish house beside it (same complex) has one red brick chimney.
- **pollock-krasner-house-springs** (no, none). Shingled house; only the porch steps are brick.
- **holy-family-cathedral-tulsa, buffalo-central-terminal** (no, dark). Brown and greyish-brown brick; "dark" or "buff" was a close call, red it is not.
- **irma-hotel-cody** (no, buff). The hotel is stone; the buff brick is a section at the right edge that may be a later part.
- **old-fort-house-columbus, chinsegut-hill-manor** (no, painted). Frame houses whose chimneys are painted white; that the chimneys are brick is assumed from their look.
- **aloha-tower-honolulu** (no, none). Smooth painted walls, no brick seen; what lies under the paint was not read in a source.

## Looked at and left unset

- **st-pauls-episcopal-church-richmond.** White rendered or painted walls; brick or stone underneath not settled.
- **windsor-ruins.** The article says the columns were "constructed of bricks that were covered with stucco", but the photograph does not show the brick's colour.
- **st-johns-episcopal-highgate-falls, dickinson-house-alloway, hopsewee-plantation.** Only black-and-white photographs (1936 to 1971).
- **capitol-theatre-port-hope.** Stucco front with reddish arches over the windows that may be brick or tile.
- **skirvin-hotel-okc.** Night photograph under coloured floodlights.
- **port-gibson-oil-works.** The photograph shows the steel bins; the mill building is hidden.
- **fort-tompkins-staten-island.** The picture may be Battery Weed from above, not the fort.
- **bitumount-oil-sands-plant.** Aerial view only.
- **brookhaven-union-station.** The article's photograph is the new transportation centre; the old station is only a postcard.
- **harriet-tubman-home-auburn.** Several buildings; which one the place is was not settled.
- No picture or no useful picture in the article: st-joseph-state-hospital-mo (museum exhibits), lancaster-county-prison-pa, bertrand-rockwell-house-kc-mo, westinghouse-jones-house-niskayuna, sleeping-giant-tower, st-charles-hall-carroll-college (404), beth-shalom-synagogue-kc and the Carnegie libraries pointing at list articles (leadville, caldwell).

## Tips for the next session

- A `sleep 30` between looks kept refusals rare; after a 429 a full minute's wait worked.
- Places whose only link is a "List of …" article give the list's first picture, never the place: skip them or give `look` a picture address.
