# mobal3_qjgk: Mobile County, Alabama, third batch: a movie palace, a mail-order mansion and Creole churches
state: Alabama
region: al
date: 2026-12-23
places: 20
file: data_mobal3_qjgk.py

## What this batch is
A third batch for Mobile County, Alabama, after mobile_tnlk and mobal2_hvxs: twenty old places, all standing. Downtown Mobile: the Saenger Theatre of 1927, the Schumacher Carriage Works, Bienville Square, the Bettie Hunter House, Big Zion A.M.E. Zion Church and the Convent of Mercy. Farther out in the city: the Kate Shepard House (a catalog house that came on thirteen railroad cars), St. Paul's Chapel at Spring Hill, Sha'arai Shomayim Cemetery, the Marx House on the university campus and Frisco Locomotive 1527. North side: the Little Church in the Pines, the old Satsuma and Chunchula schools, St. Peter the Apostle at Chastang and the Mount Vernon depot. Citronelle: the old town and St. Thomas Church. South: the Mose Hudson Tapia log library at Bayou La Batre and the old bank and store at Grand Bay.

How it was read: these were researched and written up on December 23, 2026 by the session that made the second batch, from National Register forms, the state's own Alabama Register files, historical markers, the federal building survey and the owners' own pages, and kept for this batch. This session did not read those sources again one by one. It checked each place against the map, looked at every pin on the aerial, read the pages for the Saenger, the Kate Shepard House, St. Paul's and the Satsuma library again, looked at the pictures and settled two brick colours.

Best first: A: the Saenger Theatre, the Kate Shepard House, the Mose Hudson Tapia Library.

Pictures: six were chosen by eye from Wikimedia Commons (the Saenger, the Kate Shepard House, Big Zion in an old print, Citronelle's library, St. Thomas Church and Grand Bay), and six more places show the picture of their Wikipedia article (Bettie Hunter House, Schumacher, Convent of Mercy, Bienville Square, St. Paul's Chapel, Sha'arai Shomayim Cemetery). Commons has nothing that shows the other eight.

One pin was moved: the Bettie Hunter House, 7 m onto its roof. The Tapia library is under big oaks, and only patches of its roof show. Not checked:
- anything on the ground, and parking at most places in the city
- whether the roof work of late 2025 at the Saenger is finished, and whether it gives tours (the county listed concerts there in spring 2026)
- current opening days at the Tapia library and the Mount Vernon depot museum, and whether a ranger still opens the Little Church in the Pines since the park reopened in February 2025
- Mass times at St. Peter the Apostle, and whether its church is the one dedicated in 1879 (no source says so outright)
- whether the gate of Sha'arai Shomayim Cemetery is kept locked, so it is marked ask first
- the present state of the Bettie Hunter House, the Chunchula School (last described in 2006) and each house in Citronelle
- when the Little Church in the Pines and the Mount Vernon depot were built: no document gives a year
- the brick colour at the Convent of Mercy (its front is stucco), Bienville Square, Sha'arai Shomayim and Citronelle

## Leads
Places read about while doing this ground and not finished.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| St. John's Church Home and Widows' Row | 208 South Warren Street, Mobile, AL (30.6850, -88.04768) | Brick orphanage of about 1869 beside British Park (HMdb 123443, Church Street East form); two of twelve widows' apartments at 604 Eslava Street | Whether Widows' Row stands; brick colour. Written up |
| St. Joseph's Parochial School | 800 St. Louis Street, Mobile, AL (30.69077, -88.05436) | Red brick Catholic school of 1925 to 1927, empty and for sale in 2025 (state register file) | What has happened to it since. Written up |
| Royal Oaks | 15360 Clark Road, Coden, AL (30.37199, -88.22519) | Columned wooden house dated to about 1896, survivor of the 1906 hurricane (state register file) | A firmer date; its state since 2021. Written up |
| Dawes-Theodore School | Theodore, AL (30.55252, -88.17675) | Wooden school of 1911, hauled from Dawes in 1927 (state register file) | Who has it now, whether it stands in 2026. Written up |
| New Hope Gardens (Wheelerville Cemetery) | Mobile, AL (30.69249, -88.1901) | Burying ground begun 1842 | Hours, the oldest stones. Written up |
| First Baptist Church, 806 Government Street | Mobile, AL (30.68692, -88.05275) | Church of 1908 to 1910 with fluted Doric columns, triglyphs and metopes (Church Street East form) | Its walls, architect and access. Written up |

## Tips
- Before using a saved write-up, search the map for its name in `tools/data_*.py`: one of the thirty saved for this county, Indian Shell Mound Park on Dauphin Island, was on the map already (`indian-mound-park-dauphin-island`).
- `tools/dupes.py <id>` takes about five seconds for each place. `python3 tools/check.py --workspace` compares the whole batch in one go.
- A link to a Wikipedia article about the town or the park makes the page show that article's picture. The links to Bayou La Batre, Chunchula and Langan Park were left out for that reason.
- `photo_find.py look` finds a district's pictures only when the place's name holds the district's own name: "Citronelle old town" found nothing, and with "(Central Core Historic District)" added it found one.
- `brick.py look` was refused by Wikimedia (429) for the Schumacher shops; `photo_find.py look`, which signs in, showed the same pictures.
- The parish of St. Paul's, Spring Hill, was read on its web company's preview address, because its live site did not open.
