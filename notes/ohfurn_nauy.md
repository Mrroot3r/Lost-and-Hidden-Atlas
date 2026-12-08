# ohfurn_nauy: Ohio iron furnaces
state: Ohio
region: oh
date: 2026-12-08
places: 11
file: data_ohfurn_nauy.py

## What this batch is
Eleven Ohio iron furnaces of the charcoal and cold blast era, added for the owner's furnace pass: nine in the Hanging Rock Iron Region (Vesuvius, Olive, Buckhorn and Etna in Lawrence County; Keystone, Jefferson and Madison in Jackson County; Vinton Furnace with its Belgian coke ovens, and Richland, in Vinton County) and the two earliest Mahoning Valley furnaces (Hopewell at Struthers, 1802, and Mill Creek in Youngstown's Mill Creek Park). Hope and Buckeye furnaces were already on the map and were skipped. Every page was read with the web fetch tool, since the shell here reaches only GitHub: Wikipedia, the National Register records on npgallery (records only; the Vesuvius form is "not yet digitized"), HMdb marker pages, Clio, SAH Archipedia, the Lawrence Register furnace pages (lawrencecountyohio.com), irontonfurnaces.com, ODNR's forest and wildlife-area map PDFs, the Forest Service's Wayne pages, Trek Ohio, Hiking Project, abandonedonline.net furnace pages and Waymarking. Many furnace facts rest on abandonedonline.net and Waymarking, which cite county histories (Willard 1916, Lower Scioto Valley 1884, Rowe 1938) and Markiel's Old Industry: where they disagree with each other or with a marker, both versions are in the text and conf is mixed.
Not checked: the aerial pin check (pincheck.py could not reach the image servers from this machine: every tile request refused), so no pin was looked at and several are visitors' GPS readings from Waymarking (each pin note says which). Nothing was checked on the ground. Hours for Mill Creek MetroParks (Hopewell, Mill Creek), Cooper Hollow and the Lake Vesuvius recreation area were not found; Vinton Furnace forest hours come from Wikipedia only. Ownership of Buckhorn, Etna and Jefferson is not confirmed by any official page (Buckhorn and Etna rest on old Waymarking visitor notes). Which Etna stack the County Road 4 point marks is not confirmed. The Keystone Register listing keeps its location private; the pin is Wikipedia's area coordinate and the entry says view from the road only. The phone-size smoke test ran without page errors but its tile check failed for want of map tiles here.

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Oak Ridge Furnace | Elkins Creek Road (Lawrence County 5), about 2 miles west of OH 141, near Aid, Lawrence County, OH | SAH Archipedia: 1856 by W. H. Allison for W. W. Mather and O. M. Mitchell, cut sandstone ashlar laid dry, nearly 40 ft, fire brick lining; one of the most intact stacks in Ohio. abandonedonline.net: on private property | A coordinate |
| Limestone Furnace | Junction of Jackson County Roads 2 and 135 (Rempel Road), on Grassy Fork of Symmes Creek, Jackson County, OH | abandonedonline.net: built 1854-55 by Evans, Walterhouse & Co., cold by 1860; remains stand | A coordinate and the owner |
| LaGrange Furnace | Near the junction of Lawrence County Roads 21 and 180, OH | abandonedonline.net: 1836 by Hurd, Gould & Co., 32 ft stack, out 1856; private, visible from the road | A coordinate |
| Washington Furnace | Irish Hollow Road at Blackfork, Lawrence County, OH | abandonedonline.net: 1853 by John Campbell, 34 ft | What remains, a coordinate, the owner |
| Pioneer Furnace | Brady Creek Road, northern Lawrence County, OH | abandonedonline.net: 1856-57, 45 ft, said to be Ohio's first stone-coal furnace | A coordinate; coal-fired, so marginal for a charcoal pass |
| Rebecca Furnace | Furnace Road, Lisbon, Columbiana County, OH (marker 40.77972, -80.78917) | HMdb 166278: built by Gideon Hughes, waterwheel blast, shut by the flood of 1832 | Whether anything stands and where |
| Center Furnace | Center Station, Lawrence County, OH | abandonedonline.net: 1836; Nannie Kelly Wright ran it from 1898; mostly demolished | What is left, a coordinate |
| Mount Vernon Furnace | Lawrence County, OH | Lawrence Register: 1833 by R. Hamilton, John Campbell and William Ellison, 32 ft | Whether anything stands, a coordinate |

## Tips
- From this machine every Ohio furnace page had to be read with the web fetch tool; form.py, pincheck.py and page.py all fail. The Lawrence Register pages (lawrencecountyohio.com/furnaces/...) quote the Ironton Register and are the best owner-by-owner history for Lawrence County furnaces.
- abandonedonline.net has a table of Ohio furnaces with first and last blast and condition (location/pig-iron-furnaces), a good checklist; its own pages often cite Rowe's Franklin Furnace chapter for furnaces it does not cover.
- Waymarking furnace pages give a visitor's GPS reading where nothing else gives a coordinate; data/pock/oh.json held the HMdb positions of the Olive, Vesuvius, Hopewell and Mill Creek markers.
- No furnace was found at Lake Katharine; the brief's mention of it may have meant Limestone or Madison furnaces nearby.
