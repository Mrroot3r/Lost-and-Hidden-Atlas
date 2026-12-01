# dc_rbzt: Washington, D.C.: a fourth scatter, Kalorama to Takoma
state: District of Columbia
region: dc
date: 2026-12-01
places: 10
file: data_dc_rbzt.py

## What this batch is
Ten standing buildings, one or two from each part of the District: the Lindens (a 1754 Massachusetts house moved here in the 1930s), the Highlands, the Cady-Lee house, Metropolitan AME, Mount Zion UMC, St. Aloysius, the Brodhead-Bell-Morton mansion, the True Reformer Building, the Prince Hall Masonic Temple and the Tivoli Theatre. Facts come from the Park Service records and nomination forms (form.py) and Wikipedia read as raw text. The congregations' own pages (metropolitanamec.org, mountzionumcdc.org) could not be reached from the shell, and GALA's about page answered 404, so no service times or show times were read; all ten are view-only and say so. Not checked on the ground: interiors, parking, whether St. Aloysius has reopened after the 2017 tornado, current use of the Prince Hall and True Reformer buildings. Pins were looked at on the aerial; the Lindens (under trees) and the Prince Hall temple (pin on the corner of the block) are marked site, not exact. Two Register list coordinates were wrong (the Brodhead mansion and the Tivoli) and Wikipedia's were used instead. No lego, stone or build-date rows were recorded. Two pictures were chosen from Commons (pics_kgma.py).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Warder-Totten House | 2633 16th St NW, Washington, DC (38.92406, -77.03591) | Register 72001437, H. H. Richardson et al., 1885 to 1925 | No Wikipedia article under any title tried; form not read in full |
| Lothrop Mansion | 2001 Connecticut Ave NW, Washington, DC (38.91694, -77.04667) | Register 88001346; Hornblower and Marshall, 1908 to 1909, Beaux-Arts, owned by Russia | Not added; a Russian-owned embassy compound, interior closed |
| Meridian House | 1630 Crescent Pl NW, Washington, DC | Register 73002101, John Russell Pope, 1921 to 1923 | Form is only 2,337 characters; source not read further |

## Tips
- gaps.py gave wrong list coordinates for some DC listings (the Brodhead mansion at Rhode Island Ave and the Tivoli Theatre, both a kilometre or more off); check Wikipedia's coordinate and the aerial.
- gaps.py reference 07001061 for the Temperance Fountain opens a Phoenix, Arizona form in form.py; the numbers were not matched to the right listing.
