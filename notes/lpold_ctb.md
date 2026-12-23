# lpold_ctb: Oldest buildings, Connecticut, part 2
state: Connecticut
region: cte, cthv, ctsw
date: 2026-12-23
places: 27
file: data_lpold_ctb.py

## What this batch is

Twenty-seven of the oldest buildings in Connecticut, about 1645 to 1723: the second half of the rows of Wikipedia's "List of the oldest buildings in Connecticut" that the Atlas did not have. None was left out. Each was read from its Wikipedia article and, for all but the Feake-Ferris, Grave, Harris and Starr houses, its National Register form or record; the museums' own pages or the state tourism listings gave the hours. Every pin was put on a roof on the 2023 leaf-off aerial, checked against a street address or the Register form's description. Not checked: parking at most of the museums, whether visitors can walk into the Meigs-Bishop House, how far the restoration of the Stanton-Davis Homestead has got, and the age of the undated state listing that gives the Grave House hours. The Samuel Harris House rests on Wikipedia's Middletown article and the date on the town's inventory card alone: the card's text could not be read. The Stanton-Davis pin is the farmhouse that fits the address and the form; no source marks that roof by name.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Edward Waldo House (on the map) | Scotland, CT | Museum of the Scotland Historical Society, 96 Waldo Road | Its open days: the society's page would not open |
| Samuel Harris House (on the map) | Middletown, CT | 612 Middle Street, dated 1686 | A description, and any test of the date |

None of the rows was found demolished.

## Tips

- When `form.py` gives only photo captions, `python3 tools/page.py https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/<ref>.pdf -n 60000 --all` opened the whole form for six of these.
- Wikipedia's Avery Homestead article carries the wrong Register number (92001614 is a hotel); the right one is 92001641.
- Wikipedia's point for the Stanton-Davis Homestead is in woods about 700 m southwest of the farm.
- On the darker 2023 Connecticut aerial a tan roof can look like bare ground (Deacon John Moore House, Windsor): look at a second picture before calling a house gone.
