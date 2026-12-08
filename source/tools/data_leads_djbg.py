# December 8, 2026: a leads session (PROMPTS.md job 3), places from the leads queue. Sources read: Wikipedia
# (Kings County Savings Bank) and the Buffalo Architecture and History site's page on the Lenox Hotel. Pins are
# address-lookup points looked at on the aerial. Neither building's own site could be opened, so no hours are given.
from data_b import N
from data_ma import W
BATCH={'key':'leads_djbg','label':'Leads: a Brooklyn bank and a Buffalo hotel','added':'2026-12-08 00:54'}

PLACES=[
N('kings-county-savings-bank-williamsburg','Kings County Savings Bank (Williamsburg Art & Historical Center)','Brooklyn (Williamsburg)','nyc','civic','standing',40.71051,-73.96362,'exact','open','walk','','1860–1867',
  'A Second Empire savings bank at Broadway and Bedford Avenue, built from 1860 to 1867 to designs by King & Willcox for the Kings County Savings Institution, chartered in 1860. Banks used it for well over a century; Wikipedia gives both the 1980s and the 1990s for when that ended. It was the seventh building the city named a landmark, in 1966, went on the National Register in 1980, and has been run since 1996 by the Williamsburg Art & Historical Center, a nonprofit that shows art and holds talks and performances.',
  'Dorchester sandstone walls under a mansard roof that hides a fourth-floor attic. Inside, each of the three main floors is one big room; the first two have six tall cast-iron Corinthian columns, and the first floor keeps its huge gas chandeliers and carved woodwork.',
  '',
  'Run by the Williamsburg Art & Historical Center at 135 Broadway, which holds exhibitions and events inside. The centre\'s own site could not be opened when this was written, so its days and hours were not checked. Look from Broadway and Bedford Avenue any time; street parking only, and the Marcy Avenue subway station is nearby.',
  [W('Kings County Savings Bank')],
  brick='no',hours='?',arch='King and Willcox',conf='mixed',archw='Wikipedia: designs of William H. Willcox in partnership with Gamaliel King, working as King & Willcox'),

N('lenox-hotel-buffalo','Lenox Hotel','Buffalo','wny','hotel','standing',42.90196,-78.87450,'exact','open','walk','hotels','1896',
  'Built in 1896 as an eight-story apartment building on North Street, among the mansions of Buffalo\'s wealthy, and turned into an apartment hotel in 1900, probably for the crowds of the Pan-American Exposition; it ran an electric carriage service for its guests. The family of F. Scott Fitzgerald lived here when they came to Buffalo in 1898, when he was a year and a half old. It is still a hotel, one of the last old hotels in the city.',
  'An eight-story front of buff brick with terra cotta window surrounds, rope moldings, spandrel panels and a belt course, bay windows on the west side, and an entrance portico with ogee arches and a balustrade. Inside not checked.',
  '',
  'A working hotel, the Lenox Hotel and Suites, at 140 North Street, with a restaurant, the Lenox Grill. Its own site was not read, so no hours are given. Look from North Street; street parking.',
  [['Buffalo Architecture and History: Lenox Hotel','https://buffaloah.com/a/north/len']],
  brick='no',bcol='buff',hours='?',arch='Loverin and Whelan',archw='Buffalo Architecture and History (buffaloah.com): "Architects: Loverin & Whelan"'),
]
PIN_NOTES={
 'kings-county-savings-bank-williamsburg':'Address-lookup point for 135 Broadway, Brooklyn; the Wikipedia point is about 50 m away. On the aerial the pin sits on the corner building at Broadway and Bedford Avenue, beside the elevated train on Broadway.',
 'lenox-hotel-buffalo':'Address-lookup point for 140 North Street, Buffalo; on the aerial it sits on the large H-shaped building on the south side of North Street.',
}
