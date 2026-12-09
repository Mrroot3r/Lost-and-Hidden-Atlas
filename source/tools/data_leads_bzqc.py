from data_b import N
from data_ma import W

BATCH={'key':'leads_bzqc','label':'Leads settled, December 9, 2026','added':'2026-12-09 21:52'}

PLACES=[

N('perelman-building-philadelphia','Perelman Building (Fidelity Mutual Life Insurance Company Building)','Philadelphia','pae','civic','standing',
  39.96759,-75.17939,'exact','view','walk','','1926–1928',
  'Built from 1926 to 1928 as the headquarters of the Fidelity Mutual Life Insurance Company, to designs by Zantzinger, Borie and Medary, the Philadelphia firm that also worked on the art museum across the drive. '
  'The sculptor Lee Lawrie gave it coloured facades with animals standing for the virtues of insurance: the owl of wisdom, the dog of fidelity, the pelican of charity, the opossum of protection and the squirrel of frugality. '
  'The insurer stayed until 1972. The Philadelphia Museum of Art took the building in 1999, restored it and added a wing, and reopened it in 2007 as its annex for galleries, offices, conservation labs and the library.',
  look='An Art Deco office building with cathedral-like entrances, carved and gilded ornament and Lawrie\'s animal figures, at the corner of Pennsylvania and Fairmount avenues facing the museum\'s main building. Whether its galleries are open to visitors now was not stated on the museum\'s visiting page read in December 2026; interior not checked.',
  accn='Owned by the Philadelphia Museum of Art. The sculpture and entrances are seen from the public sidewalks of Pennsylvania and Fairmount avenues. The museum\'s visiting page mentions its parking garage, within walking distance of the main building and the Perelman Building, but gives no hours for this building.',
  links=[W('Perelman Building'),['Philadelphia Museum of Art: visit','https://www.philamuseum.org/visit']],
  brick='no', bcol='maybe', hours='?',
  arch='Zantzinger, Borie and Medary', archw='Wikipedia, Perelman Building: designed by the Philadelphia firm Zantzinger, Borie & Medary; sculpture by Lee Lawrie',
  apart='philadelphia-museum-of-art: the museum\'s main building, a separate building across Kelly Drive'),

N('sacred-heart-church-fall-river','Sacred Heart Church (former), Linden Street','Fall River','south','worship','standing',
  41.70301,-71.14751,'site','view','drive','','1873–1883',
  'The Sacred Heart parish was formed out of St. Mary\'s, and land on Linden Street was bought for its church in 1872. New plans were drawn after Rev. Francis Quinn came in January 1873 and the church was begun soon after; in the autumn of 1874 it was not half done and the parish $80,000 in debt. It was completed and dedicated in September 1883. '
  'In 2015 the Bishop of Fall River closed it for worship, saying the cathedral parish could not afford to repair a fourth church. The diocese sold it, and in 2024 a developer secured financing to turn the church and its rectory into 46 apartments, to be finished in 2025; whether that work is done was not checked.',
  look='A big former Catholic church and rectory at 160 Linden Street, being turned into apartments under the name Sacred Heart Lofts. Interior not checked.',
  accn='Privately owned, being made into apartments. Look from Linden Street.',
  links=[['Henry M. Fenner, History of Fall River (1906), churches','https://www.sailsinc.org/durfee/fenner1906-15.pdf'],
         ['Diocese of Fall River: decree closing Sacred Heart Church (2015)','https://www.fallriverdiocese.org/app/uploads/2015/01/SacredHeartFallRiverDecree.pdf'],
         ['Fall River Reporter: church to become 46 apartments (2024)','https://fallriverreporter.com/?p=76183']],
  brick='?', hours=''),

]

PIN_NOTES={
 'perelman-building-philadelphia':'Wikipedia point for the building, at the corner of Pennsylvania and Fairmount avenues; on the 2021-23 aerial it falls on the building\'s roof.',
 'sacred-heart-church-fall-river':'Address lookup for 160 Linden Street; on the 2023 aerial it falls between the large green-roofed church and the smaller building south of it, so the pin marks the site.',
}
