# sd_mkvr: Custer County, South Dakota: log buildings, schools and a prairie railroad town
state: South Dakota
region: sd
date: 2026-11-30
places: 7
file: data_sd_mkvr.py

## What this batch is
Seven places in Custer County, from the National Register records and nomination forms (tools/form.py), the Game, Fish and Parks Custer State Park page, Wikipedia and a web search for the Badger Hole's hours. Not checked: owners and whether any building is open (Badger Hole's hours differ between park guides, so hours='?'), interiors, and the state of Cold Springs, Fourmile School and the Norbeck house on the ground. The Norbeck pin is `area` (dark forest on the aerial). Four places have a Commons photograph chosen (pics_cttt.py).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Way Park Museum (73001739) | Custer, 4th St and Mt Rushmore Rd (Register point 43.75998, -103.60132) | Log cabin museum, 1875 | Register point falls in woods; real spot and hours |
| Towner House (90000959) | 218 Crook St, Custer | Stick Style, c. 1890; form read | Register point is in woods about 1 km off; needs a geocoded address |
| Tubbs House (93001341) | 35 Centennial Dr, Custer | Stick Style, 1891; B&B use per form | Register point lands on a highway; text of form unreadable |
| Custer State Game Lodge, Park Museum (83003007, 83003008) | Custer State Park | 1920s/1930s buildings; forms are photo sheets only | A readable description |
| Hermosa Masonic Lodge (09000043) | Hermosa | 1889 school moved and rebuilt 1929; form read | Plain; not wanted unless more is found |
| Bridges (93001280, 93001281, 84003254, 88000024), Fairburn district, ranch districts, Streeter and Bauer homesteads | Custer County | Register records only | Forms not read in full |

## Tips
- The Register points for town houses in Custer were off by up to a kilometre; look at the aerial before trusting them.
- The first start.py/gaps run lists 29 listings; many are ranches and bridges whose forms need the long path.
