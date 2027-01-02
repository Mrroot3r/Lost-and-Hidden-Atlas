# Lost & Hidden Atlas: a shelf of old maps

This repository holds part of the old survey map pictures of the [Lost & Hidden Atlas](https://mrroot3r.github.io/Lost-and-Hidden-Atlas/)
([its repository](https://github.com/Mrroot3r/Lost-and-Hidden-Atlas)). It looks after itself: there is nothing to do here by hand.

## What it is

The Atlas cuts one small old survey map for each place, from the United States Geological Survey's Historical Topographic Map
Collection. Together they are most of the Atlas's size, and GitHub allows a published site 1 GB. So the pictures live on a few
shelves like this one, each a repository with a site of its own, and the Atlas's page fetches a place's old map from the shelf
that holds it. This shelf's number is the end of its name.

| Path | What it is |
|---|---|
| `topo/<place id>.webp` | The pictures |
| `index.json` | Which pictures this shelf holds, with a stamp of each one's content. The Atlas's build reads it |
| `shelve.py`, `.github/workflows/shelve.yml` | The shelf's whole work: on a schedule (about every hour; GitHub often starts a scheduled job hours late, and nothing depends on the hour) it looks at the Atlas's repository, takes the new pictures that belong here, and publishes itself. No password or key is involved |

Which shelf a picture belongs on is worked out from the place's id, so the shelves need no list and cannot disagree. A shelf
never throws a picture away.

## If something looks wrong

- **A failed run** (the Actions tab) loses nothing: the Atlas keeps its own copy of a picture until a shelf has shown it for a
  day. Open the run and press "Re-run all jobs".
- **The hourly job stopped.** GitHub switches a schedule off after 60 days in which the repository did not change, and sends an
  e-mail saying so. Press "Enable workflow" on the Actions tab.
- **Changing how a shelf works.** The script's home is `source/shelf/` in the Atlas's repository, with its test
  (`source/tools/shelf_test.py`). Change it there first, then copy it to every shelf.

## Moving the maps somewhere else

Copy the `topo` folders of all the shelves into one folder on the new host, then change the shelves' setting in the Atlas
(`source/src/topo_shelves.json`; the Atlas's `GUIDE.md` says how). Nothing about the places or their links changes.

## Whose they are

The maps are United States Geological Survey sheets, in the public domain. The Atlas's own work is offered under CC BY 4.0
(`LICENSE.md` in its repository).
