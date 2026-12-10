# December 10, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Three places added: the Storz brewery chimney in North Omaha, Nebraska; Neighborhood House, Portland, Oregon;
# the Checkerboard Inn, Monroe, New York.
from data_b import N
from data_ma import W

def L(t,u): return [t,u]

BATCH={'key':'leads_xtvn','label':'Leads settled: the Storz chimney, a Portland settlement house and an Orange Turnpike inn','added':'2026-12-10 14:03'}

PLACES=[
N('storz-brewery-chimney-omaha','Storz Brewery chimney','Omaha','ne','industry','ruins',41.27609,-95.93659,'exact','view','drive','','1880s–1977',
  "Gottlieb Storz came to work at the Columbia Brewery in North Omaha in 1876, bought it with a partner in 1884 and in the 1880s built a big new brewery at 1800 North 16th Street. Storz beer was brewed here until a Minneapolis brewing company that had bought the business closed it in 1977. The largest buildings were pulled down in 1994 and many of the smaller ones in 2000, North Omaha History says, leaving the tall smokestack with the Storz name on it and a few other remnants.",
  look="The brewery's smokestack, which a 2025 article describes as large and carrying the Storz family name, stands east of North 16th Street near Clark Street among later industrial yards. A 2015 article adds that the brewery's last major building still stood at 1807 North 16th Street. When the chimney was built is not given in what was read. Not checked on the ground.",
  hook="The last thing standing of the beer that was Omaha's own.",
  accn="The chimney stands on private industrial ground (owner not checked): look from North 16th Street and Clark Street, and do not go into the yards. Street parking only.",
  links=[L('North Omaha History: a history of the Storz Brewery (2015)','https://northomahahistory.com/2015/11/05/a-history-of-north-omahas-storz-brewery'),L('North Omaha History: a biography of Charles Storz (2025)','https://northomahahistory.com/2025/04/15/a-biography-of-charles-storz/'),W('Storz Brewing Company')],
  brick='?'),

N('neighborhood-house-portland-or','Neighborhood House','Portland','or','civic','standing',45.50117,-122.67946,'exact','view','walk','','1909–1910',
  "The Portland Section of the National Council of Jewish Women built Neighborhood House as a settlement house for the immigrant families of South Portland. Albert E. Doyle designed it; work began on October 3, 1909, and it was dedicated on December 7, 1910, at a cost of $40,500 (Oregon Encyclopedia). Over the years it held a sewing school, the city's Hebrew School from 1916, classes, a gym and a medical centre. The social agency moved out to Multnomah Village in 1982, and the Cedarwood Waldorf School bought the building in 2000.",
  look="A two-storey red brick building in the Georgian Revival style, with a cream glazed terra cotta cornice and entrance portico, on a raised basement; brick and concrete wings of later years run off its north side, and a concrete indoor swimming pool was added in 1926 (Register form, 1979). The form describes a gymnasium with a running track above it. It is a school now, so the inside is not open to visitors; interior not checked beyond the 1979 form.",
  hook="Where South Portland's immigrants learned to sew, swim and vote.",
  accn="A private school (Cedarwood Waldorf School, 3030 SW 2nd Avenue): look from SW 2nd Avenue and from the city's Lair Hill Park beside it, open 5 a.m. to midnight with a small lot and street parking (Portland Parks). Do not go onto the school grounds.",
  links=[L('Oregon Encyclopedia: Neighborhood House','https://oregonencyclopedia.org/articles/neighborhood-house'),L('National Register form (1979)','https://npgallery.nps.gov/GetAsset/462d50dd-9c32-4a44-99e6-fa71c60013c8'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/79003737'),W('Neighborhood House (Portland, Oregon)'),L('Portland Parks: Lair Hill Park','https://www.portland.gov/parks/lair-hill-park'),L('NAIS school directory: Cedarwood Waldorf School','https://www.nais.org/school-directory/school/40766')],
  brick='yes',bcol='red',arch='Albert E. Doyle',archw="National Register record and form (Doyle and Patterson, Architects); Oregon Encyclopedia: 'Architect Albert E. Doyle designed the two-story brick settlement house'"),

N('checkerboard-inn-monroe-ny','Checkerboard Inn (Forshee-Jenkins House)','Monroe','midh','hotel','standing',41.30056,-74.18361,'site','view','drive','','1790–1810',
  "A farmhouse built for Bernard Forshee between about 1790 and 1810 that, by local lore, became an inn once the Orange Turnpike toll road opened past it in 1802; the story goes that it was painted in black and white squares to stand out from the inns of Monroe, which has never been proved. From 1916 it was part of Moses Migel's Greenbraes Farm estate, which moved the road away, and wings were added in the late 1940s. Lived in until the mid-1990s, it was given to the Town of Monroe by the developer of the Mansion Ridge golf course, and was listed on the National Register in 2006.",
  look="A one-and-a-half-storey frame house, five bays wide, with a Federal doorway of fluted pilasters, brick chimneys at both ends and two later wings; the old turnpike's grade shows to the east (Wikipedia, from the Register form). The newest sources read describe it as vacant beside the golf club's clubhouse, with the town hoping to make it a local history museum; its state today was not checked.",
  hook="The inn that, they say, painted itself like a checkerboard to win the turnpike trade.",
  accn="Owned by the Town of Monroe (Wikipedia) and set next to the clubhouse of the Golf Club at Mansion Ridge, 1292 Orange Turnpike. It is not open; whether visitors may walk up to it was not checked, so ask at the clubhouse or look from the club's drive.",
  links=[W('Checkerboard Inn'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/06001078'),L('The Golf Club at Mansion Ridge (Troon)','https://troon.com/course/the-golf-club-at-mansion-ridge')],
  brick='?'),
]

PIN_NOTES={
 'storz-brewery-chimney-omaha':'On the round top of the smokestack, seen from above on the Esri aerial about 110 m east of North 16th Street; North Omaha History puts the chimney at North 16th and Clark Streets.',
 'neighborhood-house-portland-or':'The geocoded street address, 3030 SW 2nd Avenue, which falls on the building on the aerial.',
 'checkerboard-inn-monroe-ny':"Wikipedia's coordinate, beside the golf club's clubhouse.",
}
