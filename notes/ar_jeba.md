# ar_jeba: Arkansas: Marianna and Lee County
state: Arkansas
region: ar
date: 2026-12-27
places: 13
file: data_ar_jeba.py

## What this batch is
Lee County, claimed by name: downtown Marianna, its Confederate monument, depot, armory, waterworks, three houses,
three churches, a lodge building, and the Horn fire tower in the St. Francis National Forest. Facts are from National
Register forms (tools/form.py), the Arkansas Historic Preservation Program survey layer (points and names, no build
dates), the National Historic Lookout Register, HMdb and the Encyclopedia of Arkansas. Pins were looked at on the
aerial. Not checked: anything on the ground, present owners and use, parking, church service times, and which roof
in the row on North Poplar Street is the lodge. The forms date from 1977 to 2006. No trail or road to the foot of
the fire tower was confirmed. Gen. Robert E. Lee's statue was on the form and on the aerial; no recent ground
picture was opened. The Park Service's map service answered 502, so the county's Register count came from
Wikipedia's list.

## Leads
Places you read about and could not finish. One row each. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Second Baptist Church | Marianna, AR (34.77322, -90.76647) | State survey: Romanesque Revival; a building with a small tower shows on the aerial | A date, a description and a picture |
| Marianna Post Office | 58 West Main Street, Marianna, AR | District form: built 1926; survey: Classical Revival; present on the aerial | Not written up in this batch |
| St. Andrew's Episcopal Church | Marianna, AR (34.77212, -90.76072) | Old church in the state survey; a building shows | A source for its date |
| Old Christian Church and Old Library | Marianna, AR | State survey records LE0041 and LE0020 | A description and a date |
| Moro Public School | Moro, AR (34.79169, -90.98835) | A building shows on the aerial; the Encyclopedia of Arkansas says the original Front Street buildings are all gone | A dated source for this building |
| Brickeys School | Brickeys, AR | Encyclopedia of Arkansas: brick, built after a 1925 fire | A position; only trees show at the survey point |
| John Patterson grave and home site | AR 44, Lee County (34.76166, -90.73389) | 1936 state history marker H-25 (HMdb 258081) | Anything old left to see besides the marker |
| Lee Grocery Store | Register listing 100004897, town given as Elaine | Listed on the National Register | Which county it is in, and a readable record |
| LaGrange Methodist Church | LaGrange, AR | State survey record | A field shows at the survey point: gone, or the point is wrong |

## Tips
- tools/form.py prints "THIS FILE BEGINS WITH THE LISTING'S REMOVAL FROM THE REGISTER" for forms that only carry an unchecked "removed from the National Register" box (94000827, 06001267, 06001281, 96000450, 98000646).
- Arkansas survey layer: its fields are Historic_N, House_Numb, Dir, Street_Nam, Town, Architect, Dec_Deg_X and Dec_Deg_Y (no owner fields); a wrong name in outFields is refused. Its points in Marianna landed on their buildings far better than the Register's own map points.
