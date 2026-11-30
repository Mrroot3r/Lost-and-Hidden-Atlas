# sc_hrkd: South Carolina: York County mills, churches and houses
state: South Carolina
region: sc
date: 2026-11-30
places: 10
file: data_sc_hrkd.py

## What this batch is
Ten places in York County, South Carolina, from the Register listings the Atlas lacked: the Old Yorkville Jail (Robert Mills), Bethel and Bethesda Presbyterian churches, the Rock Hill Cotton Factory, Highland Park Mill, the Bleachery, Hightower Hall, the W. L. Hill Store at Sharon, Springfield Plantation House and Ebenezer Academy. Sources: Park Service records and Register forms (form.py), Wikipedia as raw text, and web search summaries for the Bethel church's service times and the Bleachery's reuse. Not checked: any interior, hours (except Bethel's), present use of the Hill Store, Highland Park Mill and Ebenezer Academy, and brick colour (all brick '?'). Pin check on the Esri aerial: five pins moved to address lookups; Hightower Hall's Register point is in a field, so it is prec 'area'; the Bleachery pin is the district point, not the Power House. The Bethesda and Ebenezer Academy forms from NPGallery hold the York County Courthouse text, so those two rest on Wikipedia and the Park Service record. The Park Service gives Ebenezer Academy 1819 and Wikipedia about 1860; both are in the entry. The photo finder found nothing for the Bleachery.

## Leads
Places you read about and could not finish. One row each; delete the example row. Leave the table header.

| Place | Where | What is known | What is missing |
|---|---|---|---|
| Highland Park oil mill and office | Rock Hill, SC (34.9208, -81.0117) | 1902 buildings across the tracks from the mill (Register form) | Where exactly they stand and whether they survive |
| Remaining York County listings | York County, SC | About 45 more listings in `tools/gaps.py sc York`: Fort Mill's downtown houses, Clover and Sharon downtowns, Rosenwald schools, Allison Plantation (form is photos only) | Sources for each |

## Tips
- The NPGallery text for 77001233 (Bethesda) and 77001234 (Ebenezer Academy) is the courthouse nomination, wrong for both; check a form's first lines.
- Register and Wikipedia points were off for the Hill Store, Ebenezer Academy, the jail and Hightower Hall; `geo.py` with the street address fixed all but Hightower Hall (its address is the Brattonsville visitor area).
- schpr.sc.gov answers 403 and chmuseums.org/hightower-hall-hb/ is 404.
