# leads_qpqs: Leads settled: Cimarron, Liberty, Tacoma, Council Crest
state: Kansas, Missouri, Oregon, Washington
region: kcmo, ks, or, wa
date: 2026-12-08
places: 6
file: data_leads_qpqs.py

## What this batch is
A scheduled leads session handed 16 leads by `leadq.py next 16`. Outcomes: 5 added (6 places, since the Cimarron lead
gave two buildings), 1 onmap (Ardis Furnace), 1 gone (the Armour packing plant, Omaha), 3 dropped (Isabella Furnace:
private residence with no public way in; Stoker-Stampfli Farm: private farmhouse at a road's dead end; the Hodges and
Hyer houses in Olathe: private houses known only by style), 6 nosource (Old Wash Shanty, Burns Mill Site, Sioux City
Tribune building, Janesville fire station, the "john rusin school", the Bay City YMCA), 0 later, 0 not reached.
Places added: the old Gray County courthouse and the Cimarron Hotel (Register record and form, SAH Archipedia,
Wikipedia), the Jewell-Lightburne Historic District in Liberty pinned on Lightburne Hall (the Register form, now online
at Missouri State Parks, read with `form.py`), the Carlton Hotel / Carlton Center and the Rhodes Brothers store in Tacoma
(SAH Archipedia; HistoryLink and the Pacific Coast Architecture Database), and the site of the Council Crest amusement
park (Wikipedia and the Portland Parks page, which gave the hours). Not checked: anything on the ground; whether the
Cimarron Hotel still takes guests; red brick for five of the six (only the Carlton was seen in a picture: red brick);
interiors. The courthouse's build date is given both ways (Wikipedia 1880; the Register form about 1886 to 1887,
undocumented, "new" in the 1888 lease), so it is conf='mixed'. Dates recorded: Cimarron Hotel work begun 1886 (SAH
Archipedia), Rhodes store opened 1903 (HistoryLink). Pages that failed: historicplaces.ca reset the connection once
(the www. address read), and a 2011 Second Wave Media item on the Bay City Y answered 404.

Hesitations: "Carlton Hotel" in Tacoma: the lead's row guessed the 1929 Marymac/Carlton Apartments on the city
register; the hotel actually named the Carlton (1907-1909, 1551 Broadway, now the Carlton Center) was added instead,
and the apartments were not researched. The "john rusin school" sits among Terre Haute names in its video record, not
Paducah. Burns Mill Site: closed as nosource because the record names no owner and the address reads as a private lot.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Marymac/Carlton Apartments | 615 South 7th Street, Tacoma, WA | Tacoma landmarks register (2026 list): 1929, architect Silas Nelsen | Any description and whether it is worth a visit |

## Tips
- `form.py` found the Jewell-Lightburne form (00001606) at Missouri State Parks after older notes said it was not online: rerun it on Missouri leads marked "form not on line".
- Commons answered at the slow pace without a login: `photo_find.py look` on two places took five and a half minutes.
