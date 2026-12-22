# lpnhl_wisc: National Historic Landmarks, Wisconsin
state: Wisconsin
region: wi
date: 2026-12-22
places: 22
file: data_lpnhl_wisc.py

## What this batch is

Twenty-two National Historic Landmarks in Wisconsin (one of them, the Thordarson boathouse, stands beside a Landmark rather than being one) that the Atlas did not have, from Wikipedia's state list. Read from Wikipedia, the Landmark and National Register forms, the Wisconsin Historical Society's building records, SAH Archipedia and the pages of whoever runs each place. Every pin was looked at on the satellite picture; two of Wikipedia's points were wrong by about 360 m (Ten Chimneys and the Hamlin Garland House), OpenStreetMap's museum point for the Astor warehouse by 90 m, and none of the three was used.

Not checked: opening hours of the bank at Columbus, the Dousman Hotel, the Greendale visitor center and the great hall on Rock Island; whether visitors may walk the Milwaukee Soldiers Home grounds; which days the Astor warehouse is staffed; Fort Crawford museum's own page. At Ripon the smaller, gabled one of two buildings at the schoolhouse's new address is taken to be the schoolhouse. The Lego blocks were looked for only in the words of the forms read, and none names them.

Left out: Schoonmaker Reef, Soldiers' Home Reef, Van Hise Rock and the University of Wisconsin Arboretum (nature or science, no old building); the First Unitarian Meetinghouse and the second Jacobs House (post-war modern); Fountain Lake Farm (no building of the Muir family's time stands); the Oconto Site at Copper Culture State Park (an ancient burial ground; the small museum there is in a farmhouse of 1924); the Rock Island II Site (archaeology only, named in the Thordarson entry).

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Robert M. La Follette House | Maple Bluff, Wisconsin | 733 Lakewood Boulevard; two-story brick farmhouse, home of Robert M. La Follette from 1905 to 1925; a private home, screened by trees (Landmark form 66000020) | Which roof it is. The form's grid reference and the address both fall near 43.1147, -89.3724, about 120 m south of Wikipedia's point, among several houses. It needs somebody on the street |

## Tips

- The Landmark forms open whole from the shell: `python3 tools/page.py --all -n 200000 https://npgallery.nps.gov/pdfhost/docs/NHLS/Text/<ref>.pdf`, and Register forms the same way under `/NRHP/Text/`. A 504 passes after a minute or two.
- St. Feriole Island at Prairie du Chien is under flood water on the Esri picture. The USGS National Map imagery shows it dry, and the two together settle a roof.
- Wisconsin street addresses in OpenStreetMap's own search were better than Wikipedia's points for houses in small towns.
