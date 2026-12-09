# December 9, 2026: leads from the queue (tools/leadq.py next 16), settled one by one.
# Places added: Rest Haven in Monroe, New York; the Exchange Building in New Haven; the 1916 Miller & Paine store
# building in Lincoln; and Fort Wool on Rip Raps island in Hampton Roads. Sources opened: the National Register
# record and form (Park Service copy), the Monroe Historical Society's page, Wikipedia as raw text, the New Haven
# Preservation Trust's building database, Lost New England, Wikimedia Commons, Virginia Places, WTKR and the
# Virginia Department of Wildlife Resources.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_bghj','label':'Leads settled: Rest Haven, the New Haven Exchange Building, Miller & Paine and Fort Wool','added':'2026-12-09 05:51'}
PLACES=[
N('rest-haven-monroe-ny','Rest Haven','Monroe','midh','landmark','standing',41.32874,-74.19548,'exact','view','walk','','about 1903; 1923–1968',
  "A large Colonial Revival house built about 1903 for Charles G. McKendrick, to plans by the New York architect Arthur C. Longyear, by the Welch Brothers of Warwick. In 1923 the silk manufacturer Moses C. Migel, a founder and later president of the American Foundation for the Blind, bought it and gave it to Rest Haven, Incorporated as a summer retreat for blind women. Helen Keller, who worked with Migel, served as a trustee and kept its doors open until her death in 1968. It was listed on the National Register in 2017.",
  look="A big hip-roofed frame house on a stone foundation, with gables, dormers and tall chimneys; the Register form says the walls are now covered in aluminium siding. Inside, the form describes quarter-sawn oak mantels and panelling and parquet floors. A state historical marker stands at the house. The house is painted pale yellow, with a red brick chimney (Wikimedia Commons photograph 'Rest Haven, Monroe, NY'). Interior not checked for visiting.",
  accn="236 High Street, in the village. The Monroe Historical Society's page says the house is owned by HRR Corp, which means to reopen it and let the public walk the grounds; no visiting days were found. Look from the street.",
  links=[L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/100001246'),L('National Register form','https://npgallery.nps.gov/GetAsset/4f0a24a0-6de0-43b8-8a99-03680472a830'),L('Monroe Historical Society: Rest Haven','https://www.monroehistoryny.org/resthaven'),L('Pomeroy Foundation marker','https://wgpfoundation.org/historic-markers/rest-haven')],
  brick='some',bcol='red',arch='Arthur C. Longyear',builder='Welch Brothers',archw="National Register form: built by Welch Brothers of Warwick, contractor-builders, to the designs of the architect Arthur C. Longyear."),
N('exchange-building-new-haven','Exchange Building','New Haven','ctsw','civic','standing',41.30616,-72.92543,'exact','view','walk','','1832',
  "A four-storey brick Greek Revival commercial block finished in 1832 on the northeast corner of Church and Chapel Streets, one of the first large business blocks in downtown New Haven; the New Haven Preservation Trust says it made this corner the centre of the business district in the 1800s. Around 1900 its ground floor held a broker, a milliner, a florist and Riker's drug store. Its cupola was taken off in the 1900s and a billboard put up over the corner; an exterior renovation in the early 1990s added a new cupola and restored the shopfronts.",
  look="Eighteen window bays along Church Street and seventeen on Chapel, with the replacement cupola on the roof and restored shopfronts below. Interior not checked; it holds shops and offices.",
  accn="Shops and offices at Church and Chapel Streets, across Church Street from the New Haven Green. Look from the sidewalk. City street parking and garages nearby; none checked.",
  links=[L('New Haven Preservation Trust: The Exchange Building','https://nhba.yale.edu/building?id=402'),L('Lost New England: Exchange Building, New Haven','https://lostnewengland.com/2019/08/exchange-building-new-haven-connecticut/')],
  brick='?',arch='William Jekiel Forbes',archw="New Haven Preservation Trust's building database: 'Architect William Jekiel Forbes'."),
N('miller-paine-building-lincoln','Miller & Paine Building','Lincoln','ne','civic','standing',40.81330,-96.70338,'site','view','walk','','1916',
  "Miller & Paine, founded in 1880 by John Eschelman Miller and Dr. Bartlett Paine, was one of Lincoln's first department stores. Its store at 13th and O Streets of 1898 was replaced on the same site in 1916 by this building, designed by Berlinghof & Davis. It became, in 1935, the first air-conditioned department store in Nebraska, with a basement lunch counter, a fifth-floor tea room and a bakery known for its cinnamon rolls. Dillard's bought the firm in 1988 and soon closed the downtown store; the building is now offices.",
  look="A tall store block in pale buff brick with white trim, a balustrade over the shop floor and an ornamented cornice. Plaques and a Miller & Paine crest are fixed on the outside; one is beside the main entrance on 13th Street. Interior not checked.",
  accn="Offices at 1215 O Street, at 13th Street downtown. Look from the street. Downtown street parking and garages; none checked.",
  links=[W('Miller & Paine'),L('Wikimedia Commons: Miller & Paine Building','https://commons.wikimedia.org/wiki/Category:Miller_%26_Paine_Building_(Downtown_Lincoln)')],
  brick='no',bcol='buff',arch='Berlinghof & Davis',archw="Wikipedia (Miller & Paine): 'The new building was designed by Berlinghof & Davis.'"),
N('fort-wool-hampton','Fort Wool (Rip Raps)','Hampton','va','fort','ruins',36.98667,-76.30111,'site','boat','boat','forts','1819–1946',
  "An island fort in the mouth of Hampton Roads, built to cross its fire with Fort Monroe a mile to the north. Crews began dumping granite boulders on the Rip Raps shoal in 1819 and the fort itself in 1826; the island kept sinking, the young Robert E. Lee was sent to shore it up, and only part of two tiers of casemates was ever built. Named Castle Calhoun, it was renamed for General John E. Wool in 1862 and fired on the Confederate ironclad Virginia. From 1902 all but eight casemates at the west end were torn down for Endicott-era gun batteries, used into the Second World War.",
  look="Eight original casemates at the west end and the gun batteries built from 1902. The parade ground was turned into seabird nesting ground in 2020, with a protected grave marker for Lady, a Second World War garrison dog. Wikipedia says the island keeps settling and the old casemates are at times unsafe.",
  accn="The Virginia Department of Wildlife Resources keeps the island as a seabird nesting colony, and landing needs its permission (WTKR). Hampton ran boat tours from 1967, but they ended after 2017 when access was closed for safety (Virginia Places). The city has asked the state for $6.6 million to repair the dock and tower (WTKR). Seen today only from the water.",
  links=[W('Fort Wool'),L('Virginia Places: Fort Wool','https://virginiaplaces.org/military/fortwool.html'),L('Virginia DWR: Conversion of Rip Raps Island','https://dwr.virginia.gov/wildlife/seabird-conservation-in-hampton-roads/conversion-of-rip-raps-island/'),L('WTKR: Hampton requesting $6.6M for work at Fort Wool','https://www.wtkr.com/news/in-the-community/hampton/hampton-requesting-6-6m-from-state-for-work-at-fort-wool')],
  brick='?',arch='Simon Bernard',archw="Wikipedia (Fort Wool): designed by Brigadier General of Engineers Simon Bernard."),
]
PIN_NOTES={
 'rest-haven-monroe-ny':'Moved from the historical marker position on High Street onto the large hip-roofed house the aerial shows just south of it, where an address lookup of 236 High Street also lands.',
 'exchange-building-new-haven':'Address lookup of 123 Church Street, the northeast corner of Church and Chapel Streets.',
 'miller-paine-building-lincoln':'Address lookup of 1215 O Street, at 13th and O Streets.',
 'fort-wool-hampton':'The coordinate Wikipedia gives for the fort, on Rip Raps island beside the Hampton Roads Bridge-Tunnel.',
}
