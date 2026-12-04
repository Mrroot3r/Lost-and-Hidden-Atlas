# leads_dsrp: Leads settled: Philadelphia, Buffalo, Springer, Johnson Mesa, Salem County, Rochester (Minn.), Bouckville
state: Minnesota, New Jersey, New Mexico, New York, Pennsylvania
region: cny, mn, njs, nm, pae, wny
date: 2026-12-04
places: 7
file: data_leads_dsrp.py

## What this batch is
A scheduled leads session (`leadq.py next 12`). Of the twelve leads: 6 added (7 places), 0 onmap, 4 gone, 1 dropped, 1 nosource, 0 later. Added: the Hale Building (Lucas Building, Keystone National Bank) at 1326-28 Chestnut Street, Philadelphia (Wikipedia's Willis G. Hale list of works, Philadelphia Architects and Buildings, WHYY, Philadelphia Magazine, GBCA); St. Michael's Church, 651 Washington Street, Buffalo (Buffalo Architecture and History, Preservation Ready, the parish's own page for Mass times); Immanuel Lutheran Church, Springer, and St. John's Methodist Episcopal Church on Johnson Mesa, both from one lead (their Register forms, read with `form.py`); Fenwick's Grove memorial in Mannington Township, NJ (HMdb 304140); the Toogood Barns in Rochester, Minnesota (Register record, Post-Bulletin, Stone Barn Dentistry); and the Chenango Canal aqueduct abutments and Lock 76 at Oriskany Creek (the Chenango Canal Association's trail page, HMdb 304137). Gone: the Knights of Pythias (Pythian) Building, Indianapolis (razed June 1967, Encyclopedia of Indianapolis); the Sedgwick Block, Wichita (razed 1953, Tihen notes from the Wichita Eagle); the Allegheny County poorhouse at Woodville (demolished 1971, Post-Gazette); the first Berkshire County court house, Great Barrington (only an HMdb marker). Dropped: Hanging Bog CCC pond (DEC plans name only the 45-acre impounded bog as CCC work). Nosource: St. Mary's in Quincy, Illinois (searches found nothing tying the video's name to a building). Pins are address points, the Register form's coordinate (Springer), Wikipedia's (moved 41 m onto the building on Johnson Mesa), HMdb's (Fenwick) and OpenStreetMap's Canal Road bridge (Chenango, `prec='area'`); all looked at on the aerial and LiDAR, none checked on the ground. Build dates recorded for St. Michael's, Immanuel and St. John's (`built_tjqj.py`). Not checked: service times at Immanuel (no page of the congregation's own), the present owner of the Johnson Mesa church (1978 form: private, restricted), who owns Fenwick's Grove (entry is look-from-the-road only), whether the second Toogood barn and the barnyard wall still stand, the Hale Building's brick colour.
Where I hesitated: Fenwick's Grove: the stone says Fenwick lies buried there, the HMdb contributor doubts it, and the 2020 aerial shows no grove at the pin, only the fork of the road (`conf='mixed'`). Chenango aqueduct: marked `public` because the association's own page sends walkers there and names the parking, but the landowner at the creek was not found; the abutments were not picked out on the aerial. The Springer/Johnson Mesa lead was one key for two places: it is recorded as added with the Springer id, and both places are in the batch. The Lucas Building lead from the Philadelphia video ("domes removed") is the Hale Building; the domes were not checked.

## Leads
Places you read about and could not finish. One row each.

| Place | Where | What is known | What is missing |
|---|---|---|---|

## Tips
- The Chenango Canal Association's front page (`chenangocanal.org`) answers 403 to `page.py`, but `www.chenangocanal.org/home/visit-the-towpath-trail` reads in full.
- `photo_find.py look` on five places took over five minutes without a Commons login: run it in the background and read its output file.
