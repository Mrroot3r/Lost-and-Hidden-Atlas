# lpnhl_penb: National Historic Landmarks, Pennsylvania (part two)
state: Pennsylvania
region: pac, pae, pane, paw
date: 2026-12-22
places: 20
file: data_lpnhl_penb.py

## What this batch is

Twenty places from the second third of Pennsylvania's National Historic Landmarks outside Philadelphia. The Mercer row (Fonthill, Mercer Museum, tile works) is three entries, because they are three buildings on two sites. Every pin was looked at on the state's leaf-off aerial.

Left out: the Gemeinhaus in Bethlehem (already on the Atlas as `moravian-museum-gemeinhaus`) and the George Nakashima house and workshop in New Hope (its Wikipedia article calls the buildings basically International Style, which the Atlas does not collect).

Not checked:

- Regular hours for the Moravian tile works, Kennywood and the LeMoyne House: their own pages gave none.
- The Keim house has no map outline. Its pin is on the red-roofed building at Wikipedia's coordinate, beside the lane; the Trust's page describes the same group, but nothing read says which roof is the house.
- Whether the Meason house, the Marshall house and the Hershey mansion can be seen well from a public road. The Landmark form says the Marshall house is "barely within view".
- Whether visitors can go into Memorial Hall in Old West.
- Brick colour: most of the brick places are marked not checked, because the sources say brick without a colour.

## Leads

| Name | Town, State | What is known | What is missing |
|---|---|---|---|

## Tips

- Landmark forms that `tools/form.py` returns as photographs only often have their text at `https://npgallery.nps.gov/NRHP/GetAsset/NHLS/<reference number>_text`, read with the web fetch tool in a session with a person present.
- The Landmark list's coordinate for the Hershey mansion is about 230 m off, and Merion Cricket Club's falls on the lawn: look before trusting them.
- Sources disagree about Friendship Hill's brick house (1789, or standing already in 1788), about how well the LeMoyne House's Underground Railroad story is documented, and about when Leap-The-Dips last ran; the entries say so.
