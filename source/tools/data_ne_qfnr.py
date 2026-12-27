#!/usr/bin/env python3
# Arthur County, Nebraska (Arthur, in the Sandhills), batch ne_qfnr, December 27, 2026. Sources: the National Register form of 1979,
# the Society of Architectural Historians' Archipedia, History Nebraska's pages on the church and its marker, a visitor's account on
# strawbale.com, and Wikipedia. The pin was looked at on Esri satellite pictures.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'ne_qfnr','label':'Nebraska: Arthur County','added':'2026-12-27 16:35'}

PLACES=[
N('pilgrim-holiness-church-arthur-ne','Pilgrim Holiness Church (Baled Hay Church)','Arthur','ne','worship','standing',41.57085,-101.68856,'exact','open','drive','','1928',
'A church with walls of baled straw, put up in 1928 in a county with almost no trees to build from. A group of Congregationalists planned it in 1927. '
'Homesteaders came to the Sandhills after the Kinkaid Act of 1904 gave out 640-acre claims, and people there stacked bales the way others stacked sod or '
'brick. The National Register form (1979) calls it the only known church built that way; Archipedia calls it the oldest baled-straw church in the '
'United States. Services stopped in the mid-1960s.',
look='A plain gabled church, 32 by 56 feet, with rounded corners and walls two feet thick. Rye straw bales are plastered inside and stuccoed outside, and a '
'piece of inner wall is left open so you can see the straw. Seven rows of pews face the altar on a floor that slopes down toward it. Behind the altar are the '
'pastor\'s kitchen and parlor, with a closed stair up to two bedrooms. The outside was restored in 1976, when the roof was replaced and the walls were stuccoed again.',
hook='A 1928 church built of straw bales, still standing under its stucco.',
accn='At the northwest corner of Heath and Cedar Streets, with a state marker outside. The Arthur County Historical Society owns it and shows it as a museum by '
'appointment; a visitor of about 2023 says a sign on the door tells you how to arrange it. The outside can be seen from the street at any time.',
links=[L('National Register form (PDF)','https://npgallery.nps.gov/GetAsset/c399abf5-3293-4713-b86c-2a3cef664614'),
L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/79001434'),
L('SAH Archipedia: Pilgrim Holiness Church','https://sah-archipedia.org/buildings/NE-01-005-0090'),
L('History Nebraska: Baled Hay Church','https://history.nebraska.gov/baled-hay-church/'),
L('History Nebraska: Baled Hay Construction marker','https://history.nebraska.gov/marker-monday-baled-hay-construction/'),
L('A visit to the church, strawbale.com','https://strawbale.com/straw-bale-church'),
W('Pilgrim Holiness Church (Arthur, Nebraska)')],
hours='By appointment',brick='no',bcol='none',stars='4'),
]

PIN_NOTES={
 'pilgrim-holiness-church-arthur-ne':'OpenStreetMap marks the church building here, and the aerial shows its long gray roof at the northwest corner of Heath and Cedar Streets.',
}
