# December 5, 2026: leads from the queue (PROMPTS.md job 3), settled one at a time. Each place here began as a lead (a name
# from a video tour or a row in an earlier session's note); the lead was a tip only and every fact below comes from the
# sources linked on the place.
from data_b import N
from data_ma import W
BATCH={'key':'leads_szkc','label':'Leads settled: Tacoma, Providence, Philadelphia, Trinidad and Leslie','added':'2026-12-05 22:50'}

PLACES=[
N('pythian-temple-tacoma','Pythian Temple','Tacoma','wa','civic','standing',47.25433,-122.44067,'exact','view','walk','','1906–1907',
  'A four-storey lodge building put up in 1906 and 1907 for Commencement Lodge No. 7 of the Knights of Pythias, to designs by the Tacoma architect Frederick Heath, with Cowan and Black as contractors. As with many fraternal halls of the time, shops and offices took the lower floors and the lodge kept the top. The lodge has met there ever since its dedication in 1907, and the building was listed on the National Register in 1985.',
  'A Broadway front of cut and dressed Tenino sandstone, with tall columns rising through the third and fourth storeys; the other walls are plain brick. Inside, the lodge room called Castle Hall, two storeys high under skylights, kept its woodwork, plaster, murals, lighting and furnishings almost as they were in 1907 (Register form, 1985). The building also houses a youth theatre and a middle school (Wikipedia); whether the lodge rooms are ever shown to visitors was not checked.',
  'A Knights of Pythias lodge room hidden, nearly untouched since 1907, above Broadway.',
  'A working lodge building with tenants: see it from Broadway in the Theater District. Street parking downtown; no open hours for the lodge rooms were found.',
  [W('Pythian Temple (Tacoma, Washington)'),['National Register record 85001811','https://npgallery.nps.gov/AssetDetail/NRIS/85001811'],['National Register form','https://npgallery.nps.gov/GetAsset/0fde4097-5a60-4168-8f07-6721279b84aa']],
  brick='?',arch='Frederick Heath',builder='Cowan and Black',archw='National Register record and form 85001811: architect Frederick Heath; Cowan and Black, contractors'),
N('national-realty-building-tacoma','National Realty Building (Key Bank Center)','Tacoma','wa','civic','standing',47.25271,-122.43805,'exact','view','walk','','1909–1911',
  'A sixteen-storey steel-framed office tower on Pacific Avenue: ground was broken on May 22, 1909, and it was finished in 1911 to designs by Heath and Twichell. At about 232 feet it was the tallest building in Washington until Seattle\'s Smith Tower in 1914. It had 375 offices and a law library to draw lawyers as tenants, and its halls were faced with Alaskan marble. The Puget Sound National Bank bought it about 1920, and it later took the name Key Bank Center.',
  'The tower was designed with French Renaissance and Baroque detail and a steep mansard roof with dormers. In 1942 the bank refaced the first three storeys in red granite and took away the ornament there; there was another renovation in 1983 (Pacific Coast Architecture Database). How much of the upper detail and the roof survives was not checked; interior not checked.',
  'Washington\'s tallest building for three years, before the Smith Tower.',
  'A private office building: see it from Pacific Avenue downtown. Street parking downtown.',
  [W('Key Bank Center'),['Pacific Coast Architecture Database: National Realty Building','https://pcad.lib.washington.edu/building/11864']],
  brick='?',arch='Heath and Twichell',builder='Ketner Brothers; Hans Pederson',archw='Pacific Coast Architecture Database: designed by Heath and Twichell (Frederick Heath and Luther Twichell); Ketner Brothers and Hans Pederson, building contractors'),
N('carrie-tower-brown-university','Carrie Tower, Brown University','Providence','riprov','landmark','standing',41.82691,-71.40471,'site','view','walk','','1904',
  'A 95-foot clock tower put up as a memorial by Count Paul Bajnotti of Turin to his wife, Carrie Mathilde Brown, granddaughter of Nicholas Brown Jr., who died in 1892. Bajnotti gave Brown University the money for it; Guy Lowell of Boston won the design in a competition, the J. W. Bishop Company built it, and it was finished in 1904. Bajnotti also gave the city the Struggle of Life fountain in Burnside Park in her memory.',
  'A tapering campanile of brick and limestone in an English Baroque manner (SAH Archipedia), carved with urns, fruit panels and shields round the four clock faces, which now stand at twelve. Over the door on the base is cut "Love is Strong as Death", from the Song of Songs. The bell heard on campus rings from University Hall, not here (Brown University, 2023). The tower is not open inside.',
  'A count\'s clock tower to his wife: "Love is Strong as Death".',
  'On the Quiet Green of Brown University\'s campus, at the south-east corner of Prospect and Waterman streets; see it from either street or from the green. Street parking on College Hill is metered or by permit.',
  [['Brown University: The monumental history behind Carrie Tower (2023)','https://www.brown.edu/news/2023-07-17/carrie-tower'],['SAH Archipedia: Brown University','https://sah-archipedia.org/buildings/RI-01-PR114']],
  brick='yes',bcol='red',arch='Guy Lowell',builder='J. W. Bishop Company',archw='Brown University news, July 17, 2023: designed by Guy Lowell of Boston, chosen in a competition, and built by the J. W. Bishop Company; SAH Archipedia also names Guy Lowell',
  stone='LOVE IS STRONG AS DEATH',stonew='Brown University news, July 17, 2023, which quotes the inscription over the entrance door on the tower\'s base and corrected an earlier misquotation'),
N('drexel-main-building-philadelphia','Main Building, Drexel University (Drexel Institute)','Philadelphia','pae','civic','standing',39.95412,-75.18685,'exact','view','walk','','1889–1891',
  'Built from 1889 to 1891 for the Drexel Institute of Art, Science and Industry, founded by the financier Anthony J. Drexel, and designed by Joseph M. Wilson of the Wilson Brothers, architect-engineers who had already built a bank and houses for the Drexels. It was dedicated on December 17, 1891, with Vice President Levi Morton, Andrew Carnegie and Thomas Edison among the guests. Wilson Brothers added Randell Hall to the east in 1901, and the limestone front beyond it is of 1928, by Simon and Simon.',
  'Yellow brick and terra cotta on a regular grid of piers, at 32nd and Chestnut streets. The entrance arch is lined with busts of figures from Columbus to Bach. Inside is a skylit courtyard ringed with coloured marble columns and white brick arcades; its chandelier is a simplified copy of one destroyed when a nearby grain warehouse exploded (SAH Archipedia). The building holds the university\'s visitor centre (WHYY, 2016); visiting hours were not checked.',
  'A skylit marble courtyard Thomas Edison saw opened in 1891.',
  'Drexel University, 3141 Chestnut Street. See it from Chestnut and 32nd streets; it holds the university\'s visitor centre, whose hours were not checked. Paid parking in University City.',
  [['SAH Archipedia: Main Building, Drexel University','https://sah-archipedia.org/node/18538'],['WHYY: An American classic at the heart of an urban campus','https://whyy.org/articles/look-american-classic-heart-urban-campus/'],W('Drexel University')],
  brick='no',bcol='buff',arch='Wilson Brothers',archw='SAH Archipedia (George E. Thomas): 1889-1891, Wilson Brothers; WHYY names Joseph M. Wilson of that firm'),
N('bloom-mansion-trinidad','Bloom Mansion (Trinidad History Museum)','Trinidad','co','landmark','standing',37.16944,-104.50222,'site','open','drive','','1882',
  'A house built in 1882 on Trinidad\'s Main Street for the cattle baron and banker Frank G. Bloom and his wife Sarah, in a French manner and of locally made brick. It was listed on the National Register in 1970 and is now part of History Colorado\'s Trinidad History Museum, beside the Baca House.',
  'The brick mansion, furnished with period pieces (a horn chair, porcelain figures), open for self-guided tours with the Baca House and the Santa Fe Trail Museum; heritage gardens round the block. The doorways are narrow, with steps, and there is no wheelchair access to the upper floor (History Colorado).',
  'A cattle baron\'s French-style brick house on the Santa Fe Trail.',
  'History Colorado\'s Trinidad History Museum (page read December 2026): enter through the gate on Chestnut Street; on-street parking round about. Admission prices not checked.',
  [W('Frank G. Bloom House'),['History Colorado: Trinidad History Museum','https://historycolorado.org/trinidad-history-museum']],
  brick='?',hours='Tuesday to Saturday 10 a.m. to 4 p.m.',apart='baca-house-trinidad: the Baca House is the 1869 adobe house next door; the Bloom Mansion is a separate 1882 brick house in the same museum block'),
N('leslie-main-street-ar','Leslie Commercial Historic District (Main Street)','Leslie','ar','town','standing',35.82944,-92.56,'site','public','walk','','1903–1967',
  'One block of Main Street between Oak and Walnut streets: eighteen buildings and a small city park. Leslie grew up round the railroad, which arrived in 1903, and the Williams Cooperage Company, which came in 1906; Main Street was its commercial centre next to the depot. The tracks were taken up in 1949 after the railroad\'s shops moved to Marshall. The district was listed on the National Register in 2017.',
  'One- and two-storey brick shop fronts of the early twentieth century, still a working business street. Three were listed on their own before the district: the Meek Building (about 1905), the Farmers Bank on the corner of Main and Walnut (about 1905; the town\'s bank opened in 1905), and the American Legion Post 131, a log building with corner notching (Register form). The old depot stands just west of the block.',
  'A railroad and barrel-stave boom town\'s one-block main street.',
  'Main Street is Arkansas Highway 66 in town; a public street, walked from the pavement. Most buildings are private businesses.',
  [W('Leslie Commercial Historic District'),['National Register record 100001257','https://npgallery.nps.gov/AssetDetail/NRIS/100001257'],['National Register form','https://npgallery.nps.gov/GetAsset/c5342458-f2b0-4903-8f42-756e6c4c1b73']],
  brick='?',apart='mna-depot-leslie: the depot is a separate building just west of the Main Street district'),
]

PIN_NOTES={
 'pythian-temple-tacoma':'Address point for 924 Broadway (the Register gives 924-926 1/2 Broadway).',
 'national-realty-building-tacoma':'Address point for 1119 Pacific Avenue.',
 'carrie-tower-brown-university':'Address point for the junction of Prospect and Waterman streets; the tower stands at its south-east corner, within about 30 m, and could not be picked out on the aerial, so the pin marks the corner.',
 'drexel-main-building-philadelphia':'Address point for 3141 Chestnut Street.',
 'bloom-mansion-trinidad':'Wikipedia coordinate; on the aerial it falls on a large house among trees in the museum block beside the Baca House.',
 'leslie-main-street-ar':'Wikipedia coordinate for the district; on the aerial it falls beside Main Street among the block\'s shop buildings.',
}
