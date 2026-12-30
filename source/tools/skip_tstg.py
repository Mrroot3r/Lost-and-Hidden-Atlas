# Register listings set aside (tools/choose.py --skip writes this file; the rules are in tools/dry.py).
# '<state key>:<reference number>': (gone|nosource|notwanted|onatlas, when in UTC, why). Good for a year.
SKIP={
 'in:100005504':('nosource', '20261230T011347', 'No Park Service form, no state summary opened; only the county survey row'),
 'in:86001104':('onatlas', '20261230T011342', 'District covered by the buildings in data_henry_in_tstg and the Carnegie library already on the map'),
}
