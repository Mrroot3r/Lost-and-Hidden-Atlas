# Brick run, December 2, 2026 (bricks_jbha)

Scheduled brick job (job 6). Places came from one `brick.py list --n 40`; about 30 were tried one at a time with `brick.py look`, and every answer comes from a photograph opened and looked at. Wikimedia refused pictures (HTTP 429) on Whitney and then three times running on Laurens, so the session stopped after about 25 minutes, as the prompt asks.

- Recorded: 11 places.
  - yes: 2. some: 2. no: 7.
  - Colour: red 3, mixed 1, none 7.
- Left unset: the places below, and the rest of the list (not looked at).

## Where I hesitated

- **maison-olivier-st-martinville** (some, mixed). The ground storey and piers are brick painted yellow (not red brick); the one chimney seen is bare red brick.
- **sharlot-hall-museum-prescott** (some, red). Only the Governor's Mansion is seen: a log house whose red brick chimney shows through the leaves. The museum's other buildings were not looked at.
- **palace-theatre-calgary** (yes, red). Red-brown brick upper storeys with white terracotta trim over a stone ground floor; taken as "yes" because the brick is most of the front above the marquee.
- **clark-dearstyne-miller-inn** (no, none). The photograph shows a clapboard house and a weathered board building beside it; it is not certain which is the inn, but neither has brick.
- **hammonasset-paper-mill-madison** (no, none). One photograph of dry-laid stone foundations; other parts of the site were not seen.
- **moose-jaw-city-hall** (no, none). Stone front; the red brick at the picture's edge is the next building.

## Looked at and left unset

- **oakland-memorial-chapel.** Brick walls, but the only photograph is black and white (1972).
- **central-theater-ely-nv.** Front is buff brick; the long side walls are a pale salmon-pink that may be painted. Not settled.
- **old-central-high-school-tulsa.** The article and its picture are about the newer Central High School, not the old building.
- **orford-ridge-houses, big-valley-roundhouse, east-broad-top-rockhill, whitney-ghost-town-or, idaho-territorial-penitentiary-idaho-city, brouwer-house-schenectady, fort-ross-rotchev-house.** The article's pictures are of the town, trains, the street, an old postcard or another building, not this place.
- **hanton-city, spring-valley-carnegie-library-mn.** Commons answers 404 for the article's picture (the file is gone).
- **boght-road-dutch-houses-colonie.** The article names no picture.
- **Carnegie libraries whose only article is a state list** (Germantown OH, St. Charles IL, Latta SC, Aurora IL, Mount Sterling OH, Logan IA, Milford IN, Metropolis IL): the list's first picture is another town's library. They need a picture from their own links.
- **laurens-carnegie-library-museum-ia.** Refused three times (429); try again.

## Tips for the next session

- Check whether a place's Wikipedia link is a "List of Carnegie libraries" article before calling `look`: the picture fetched is the first in the list, and the fetch spends a Commons request for nothing.
