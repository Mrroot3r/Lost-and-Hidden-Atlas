# court_sd: County courthouses, South Dakota

## What this batch is
Twenty-nine South Dakota county courthouses from the list pass on courthouses, Plankinton to Dupree. Sources: the National Register form or record for each, the Register's cover document on the state's county courthouses, Wikipedia, a page per county on Courthouses.co (which has every one of them still in use) and, for Burke, the South Dakota Historical Society Foundation. Every pin was looked at on the aerial and sits on its building. Not checked: visiting hours for any of them, and most interiors beyond what the forms say. Brick colour is left "not checked" where the sources disagree or give none: Clark (tan by the form, orange by Courthouses.co), Pierre, Madison and Salem. No form text could be read for Tyndall, Vermillion, Watertown, Armour or Highmore (photo captions only) or Leola (not digitized), so those rest on Wikipedia, the Register record and Courthouses.co. At Miller the 1931 jail behind the courthouse does not show on the aerial, where there is parking and lawn; no source read says it was taken down, and the place says so.

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Old Moody County Courthouse (Flandreau Masonic Temple) | Flandreau, SD | 1882, wood, at 100 East Second Avenue and North Prairie Street; stuccoed and now a church, by Courthouses.co. | A second source, and what is left of the old building to see. |
| First Ziebach County Courthouse | Dupree, SD | 1911, very small, on Main Street; an Odd Fellows and Rebekah lodge in 1992, by the National Register form for the present courthouse. | Whether it still stands, and exactly where. |

## Tips
- Courthouses.co has an index page for South Dakota that lists the address of every county's page.
- `python3 tools/geo.py "<street address>"` put the four hardest pins (Armour, Miller, Onida, Burke) on the right block at once, when the name search was refusing. The Register coordinates for Armour and Miller are in fields, about 580 m and 460 m from the buildings, and the nearest OpenStreetMap building at Onida is a shed three blocks away.
- The completion paragraph in the Edmunds County form (January 7, 1935, pink marble) is word for word the Clark County one, so its day is not to be trusted.
