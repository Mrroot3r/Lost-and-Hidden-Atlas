# Brick run, December 1, 2026 (bricks_wdfw)

Scheduled brick job (job 6). Places came from `brick.py list` (one draw of 40, then one of 80 narrowed to places with their own Wikipedia article). Each was looked at one at a time with `brick.py look`, and every answer comes from a photograph that was opened and looked at. Wikimedia refused a picture (HTTP 429) once early on, then three times in a row on the McDowell House in Danville even with waits of one and two and a half minutes between tries. The session stopped there, after about 20 minutes.

- Recorded: 22 places.
  - yes: 4. some: 3. no: 15.
  - Colour: red 7, none 12, dark 1, glazed 1, painted 1.
- Left unset: the places below, and the rest of the two lists (not looked at).

## Where I hesitated

- **pabst-theater-milwaukee** (yes, red). The brick is a pinkish red with terracotta trim to match. Counted as red.
- **onawa-carnegie-library-ia** (no, dark). Dark purplish-brown brick, checked on a close crop. Either "dark" or "red" could be argued; I chose dark.
- **ohio-building-toledo** (no, glazed). White glazed facing all over. I could not tell from the picture whether it is glazed brick or terracotta.
- **willard-hotel-dc** (no, none). Pale grey-white facing that looks like stone. It could be pale brick, but it is not red either way.
- **chapel-of-the-cross-mannsdale** (no, painted). The walls are coated pale yellow, with brick coursing faintly visible under the coat. A small red brick chimney.
- **fort-warren** (some, red). The fort is granite. The red brick is the chimney stacks on the rampart.
- **hanford-mills** (some, red). Wooden mill. The red brick is two chimneys.
- **windsor-ruins** (some, red). An earlier run left this unset because the brick's colour could not be seen. A close crop of the 2007 photograph shows red brick where the plaster has fallen from the pedestal bases.
- **grafton-state-hospital** (yes, red). The photograph shows one building of the campus (the former Administration Building).
- **wupatki-pueblo** (no, none). Red sandstone slabs that look like brick from afar. It is stone.

## Looked at and left unset

- **st-alphonsus-church-new-orleans.** The brick is tan-brown with a reddish cast. It falls between red and buff, so I did not settle it.
- **saragossa-natchez.** The only picture is a black-and-white HABS photograph.
- **logansport-state-hospital-in, south-pass-city-wy.** The only pictures are early postcards or 1870 photographs.
- **old-white-meeting-house-summerville.** The picture shows the cemetery, not the ruins.
- **ridgeton-farm-taylors-island.** The picture is blurred and taken from far off. It shows a white house, and its material cannot be seen.
- **judge-louis-gates-house-kck, terrace-hill-des-moines, crow-creek (picture 1).** The article's picture file answered 404.
- **old-courthouse-columns-columbia-mo, concord-point-light.** `brick.py` found no picture in the article. The infobox probably uses a field name the tool does not read.
- **mcdowell-house-danville.** Refused three times by Wikimedia (429).
- Places whose only Wikipedia link is a "List of Carnegie libraries" article get that list's first picture, which shows another library. These were skipped. They need the picture's address from the list row or another source.

## Tips for the next session

- Wikimedia was refusing quickly today. Pausing about 8 seconds between looks was not enough after some twenty pictures.
