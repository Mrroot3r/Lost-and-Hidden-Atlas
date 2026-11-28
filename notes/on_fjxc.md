# on_fjxc: Ontario, nine more places

## What this batch is
Nine places across Ontario, claimed with `choose.py --thinnest` (Ontario, 72 places before, 81 after): Matheson House (Perth), Victoria Hall (Cobourg), the Southwold Earthworks (Fingal), Colborne Lodge, Osgoode Hall and Mackenzie House (Toronto), the Basilica of Our Lady Immaculate (Guelph), the Chantry Island lighthouse (Southampton) and the first oil well site and Oil Museum of Canada (Oil Springs). Facts come from each place's Wikipedia article (`wiki_raw.py`) plus the pages of whoever runs it that opened: Parks Canada (Southwold, Matheson House), the Town of Perth, the City of Toronto (Colborne Lodge), the Marine Heritage Society, Lambton County. Only Matheson House's hours were read from a page of the manager's. Hours for Victoria Hall, Colborne Lodge, Mackenzie House, the Oil Museum and the basilica are `?`; Osgoode Hall's public access was not found. Interiors were not checked for any place. All pins were looked at on the aerial; the Southwold earthworks ring shows in the field. Southwold's dates differ between Wikipedia (1450 to 1550) and Parks Canada (1500 to 1650); both are given. The Oil Springs picture is the 1880s-style railway station moved to the museum grounds (the museum building itself is mid-century modern).

## Leads
| Place | Where | What is known | What is missing |
|---|---|---|---|
| Mackenzie House hours | Toronto, ON | Open for guided tours per Wikipedia | City page with days and times |
| Penman Textile Mill | Paris, ON | National Historic Site | A source; the HistoricPlaces id guessed was wrong |

## Tips
- The City of Toronto, Town of Perth and Parks Canada Southwold pages opened with `page.py`; `page.py -g` on toronto.ca gave only fragments, so use `--all -n 3000`.
- Many Ontario National Historic Sites are not yet on the Atlas: Newboro blockhouse, Algoma Central engine house, Penman Mill and Belleville and Prescott stations remain.
- Wikipedia titles for Canadian sites often need a parenthesis (`Matheson House (Perth)`, `Chantry Island (Ontario)`); `wiki_raw.py` on a bare name returns a disambiguation page.
