# leads_kmah: Leads settled: a Setauket AME church and the Plattsburgh post cemetery
state: New York
region: adk, nyc
date: 2026-12-23
places: 2
file: data_leads_kmah.py

## What this batch is
A scheduled leads run: sixteen leads from `leadq.py next 16`, all settled or put back. 2 added, 2 onmap, 6 gone, 0 dropped, 3 nosource, 3 later, 0 not reached.

- Added: **Bethel AME Church, Christian Avenue, Setauket** (from the Bethel Christian Avenue Historic District nomination, 100001808, read through `form.py`; the earlier lead had mixed it up with the Huntington church of the same name, which is a different place). **Old Post Cemetery, Plattsburgh Barracks** (two Go Adirondack history articles and a Peru Gazette piece; the two Go Adirondack articles disagree on how the unknown soldiers were found and how many, so `conf='mixed'`). Who owns and keeps the cemetery today was not confirmed, so it is view only and its pin is the marker's position with `prec='area'`.
- Onmap: Villa Lewaro (villa-lewaro-irvington); Rialto Building, Kansas City (rialto-building-kansas-city).
- Gone: Immaculate Conception Church, Sparks NV (Nevada Independent, August 2023: "recently demolished"); the Buffalo jackknife bridge (taken to be the Michigan Avenue jack-knife bascule bridge of 1897-1929, buffaloah.com); Hotel Majestic, Philadelphia (torn down 1971); Sacred Heart Sanitarium, Milwaukee (original building razed 1977, South Layton Boulevard HD form); Carman Covered Bridge (burned 1996, no source says an abutment survives); Lyric Theater, Chattanooga (stood where the Power Building now stands, Karl Hawk's memoir).
- Nosource: Lynn Home for Aged Women (nothing found that names the building); Arnot Ogden Medical Center (no source says what of the 1888 hospital survives); Hay Creek Ranch round barn (Oregon Encyclopedia has the ranch's history but nothing on the barn).
- Later: North Presbyterian Church, Geneva (History of Ontario Co. page 403; district form not digitised); Godfrey Farmhouse, Cohoes (individual form 403; the MRA cover form gives Elm Tree Farm, 1313 Loudon Road; an older house about 85 m north-west of the geocoded address was seen on the aerial but not tied to the name); Elmira College "Alumni Hall" (taken to be Alumnae Hall, 1917; Old Campus form not digitised, archive copy 403).

**For a person to look at:** the map entry `immaculate-conception-church-sparks-nv` (batch nv_ptwk) still says the church stands; the Nevada Independent (August 2023) says it was demolished. It should be changed to gone. This run did not edit another batch's file.

Hesitations: the jackknife bridge and the Lyric are named from a video, so which one was meant is a reading of the name; Alumnae Hall the same. The Setauket church is marked view only, though a 2019 Commons photograph shows a sign with Sunday times: a sign in a photo is not the church's own page.

Not checked: interiors, parking at the cemetery, the cemetery's owner.

## Leads

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Hay Creek Ranch | Jefferson County, OR, about ten miles east of Madras | Oregon Encyclopedia: founded 1873, stage stop to about 1912, sheep-breeding ranch, private | What buildings stand and what is seen from a public road |

## Tips
- `leadq.py done` refuses any reason that mentions a 403, even when the 403 was a secondary source and others were read; word the record as `later` then, as the rule intends.
