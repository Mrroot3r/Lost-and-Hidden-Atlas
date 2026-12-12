# December 12, 2026: a leads session (tools/leadq.py next 16), places that stood up from the queue.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_dmkx','label':'Leads settled: Esmeralda County Courthouse, Basilica of Saint Mary, Temple Emanuel on Curtis Street','added':'2026-12-12 06:50'}

PLACES=[
N('esmeralda-county-courthouse-goldfield','Esmeralda County Courthouse','Goldfield','nv','civic','standing',37.70861,-117.23417,'site','open','walk','','1907–1908',
  'When the state moved the seat of Esmeralda County from Hawthorne to the gold-rush camp of Goldfield on May 2, 1907, the county bought a lot and by July had let the building contract, for $79,833, to John Shea of Salt Lake City. The two-storey courthouse of coursed, rock-faced stone, with a stone jail wing behind fitted with three tiers of steel cells by the Pauly Jail Company of St. Louis, opened for county business by May 1908; the district court first sat in it on August 1, 1908. Goldfield faded after 1912, but the county seat stayed, and the building has been in use as the courthouse ever since. It is a contributing building in the Goldfield Historic District (1982).',
  look='A fortress-like stone block, 75 by 85 feet, with a stepped parapet over the entrance carrying the building\'s name and crenellated parapets at the corners; the 1981 survey called it the largest cut-stone building in Goldfield. The same survey found the inside almost unaltered, with its original staircases, doors, wainscoting, light fixtures and courtroom furniture. County offices fill both floors, the district courtroom upstairs.',
  accn='Owned by Esmeralda County and still the working courthouse, on U.S. 95 (Crook Avenue) at Euclid Avenue. The public may go in on county business during office hours; the hours given are the Clerk-Treasurer\'s, from the county\'s page. Street parking.',
  links=[W('Esmeralda County Courthouse'),L('Esmeralda County: the courthouse','https://www.accessesmeralda.com/tourism/county_court_house.php'),L('National Register: Goldfield Historic District (survey item G-101)','https://npgallery.nps.gov/AssetDetail/NRIS/82003213')],
  brick='no',hours='County offices Monday to Friday 8 a.m. to noon and 1 to 5 p.m.',
  builder='John Shea',archw='The 1981 Goldfield survey in the Register form names John Shea, builder; the county\'s page says the contract went to John Shea of Salt Lake City'),

N('basilica-of-saint-mary-minneapolis','Basilica of Saint Mary','Minneapolis','mn','worship','standing',44.97303,-93.28629,'exact','open','walk','','1907–1925',
  'Built as the pro-cathedral of the Archdiocese of Saint Paul on a block on Hennepin Avenue given by the merchant Lawrence S. Donaldson, to designs by Emmanuel Louis Masqueray in the Beaux-Arts manner. Ground was broken on August 7, 1907 and the cornerstone laid on May 31, 1908 before a crowd of 30,000; the first Mass was said on May 31, 1914, but the war held up the windows and plasterwork, and the church was dedicated in 1921 and finished inside in 1925. In 1926 it became the first basilica in the United States. Listed on the National Register in 1975.',
  look='White Vermont granite walls on a granite foundation, a colonnaded portico between two 116-foot towers, and inside a barrel vault 82 feet high, five great arched stained-glass windows in the nave and a marble baldacchino over the altar. A restoration of the main church began in April 2026: while it lasts the upstairs nave is closed to the public and Masses are held downstairs.',
  accn='The active co-cathedral of the archdiocese at Hennepin Avenue and 17th Street, by Loring Park. Mass times are from the basilica\'s own page; during the restoration weekend Masses are in Teresa of Calcutta Hall on the lower level and weekday Masses in Saint Joseph Chapel. Parking not checked.',
  links=[W('Basilica of Saint Mary (Minneapolis)'),L('The Basilica of Saint Mary: Mass times','https://www.mary.org/mass-times')],
  brick='?',hours='Mass Saturday 5 p.m.; Sunday 7:30 and 9:30 a.m., noon and 5:30 p.m.; weekdays 7 a.m. and noon (lower level and chapel during restoration)',
  arch='Emmanuel Louis Masqueray',archw='Wikipedia: Archbishop Ireland awarded the design contract to Emmanuel Louis Masqueray'),

N('temple-emanuel-curtis-street-denver','Temple Emanuel, Curtis Street (former synagogue)','Denver','co','worship','standing',39.75472,-104.98486,'exact','view','walk','','1882, rebuilt after fire',
  'Congregation Emanuel, the first Jewish congregation in Colorado, built its second synagogue here in Curtis Park in 1882, the first large synagogue in the Denver area. It was eclectic Victorian with Moorish and Romanesque touches. A fire gutted it, and Frank E. Edbrooke designed the rebuilding with plainer detail; the congregation moved to Pearl Street in 1899. Sources differ on the details: the Register record and History Colorado name Frank E. Edbrooke as architect, while the Denver Public Library and Clio say his brother Willoughby J. Edbrooke designed it and Frank supervised the work; the library gives the fire as 1897 and Clio as 1887. Listed on the National Register in 1978.',
  look='A former synagogue of brick with stone trim, its walls now painted a pale colour (Wikimedia Commons photographs of 2009), at 24th and Curtis streets. Clio says it housed the PlatteForum arts organization, but PlatteForum\'s own page now gives another address, so its present use was not confirmed. Interior not checked.',
  accn='Privately owned; look from Curtis Street. Owner and present use not checked. Street parking in the neighbourhood.',
  links=[W('Temple Emanuel (Denver)'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/78000853'),L('Denver Public Library: Temple Emanuel','https://history.denverlibrary.org/temple-emanuel'),L('Clio: Temple Emanuel (Curtis Street)','https://theclio.com/entry/109960')],
  conf='mixed',brick='no',bcol='painted',arch='Frank E. Edbrooke',archw='The National Register record and History Colorado name Frank E. Edbrooke; the Denver Public Library and Clio say Willoughby J. Edbrooke designed it and Frank supervised and designed the rebuilding',
  apart='temple-emanuel-pearl-street-denver: the congregation\'s later synagogue of 1898, on Pearl Street'),
]

PIN_NOTES={
 'esmeralda-county-courthouse-goldfield':'Wikipedia\'s point for the courthouse; the aerial shows a square building with a wing behind at the street corner there.',
 'basilica-of-saint-mary-minneapolis':'Address lookup of 88 North 17th Street, Minneapolis; the pin is on the church on the aerial.',
 'temple-emanuel-curtis-street-denver':'Address lookup of 2400 Curtis Street, Denver; the aerial shows a building standing on the corner there.',
}
