# Leads settled from the queue, December 2026: the Saskatchewan Pool (Cargill Pool) Elevator on Buffalo's Outer Harbor.
# Read from Wikipedia (Cargill Pool Elevator) and the Industrial Heritage Trail marker as the Historical Marker Database gives it.
from data_b import N
from data_ma import W

BATCH={'key':'leads_wykw','label':'Leads settled: Cargill Pool Elevator, Buffalo','added':'2026-12-22 02:52'}

PLACES=[
N('cargill-pool-elevator-buffalo','Cargill Pool Elevator (Saskatchewan Pool Elevator)','Buffalo','wny','industry','standing',42.83958,-78.86085,'site','view','drive','','1925–1960s',
  'A grain elevator built in 1925 by the Monarch Engineering Company for a cooperative of Canadian wheat farmers, the Saskatchewan Co-operative Elevator Company, to a design by the civil engineer C. D. Howe; its trail marker says it stands on more than 2,700 wooden piles driven to bedrock. It is the only Buffalo elevator right on Lake Erie. Investors calling themselves the Pool Elevator Company bought it in 1945, Pillsbury in 1952 and Cargill in 1964, but Cargill soon left Buffalo and the building stood idle until the city put it up for auction for unpaid taxes.',
  look='The bins, built in stages (the different extensions still show), on a long finger pier at the lake. The marine legs that unloaded boats and the railroad tracks have been taken away. In Wikipedia\'s account it belongs to South End Marina and is used for general storage; an unnamed bidder bought it with its 12.2 acres at auction in June 2013. Interior not checked.',
  hook='Canadian farmers built their own grain elevator in Buffalo.',
  accn='Private (South End Marina, by Wikipedia\'s account; the 2013 buyer was not named). Look from Fuhrmann Boulevard or from the water, not from the pier. The parking point is a mapped lot on the Fuhrmann Boulevard side path, on Buffalo Harbor State Park land about 200 m to the northeast.',
  links=[W('Cargill Pool Elevator'), ['Historical Marker Database: The Saskatchewan Pool Elevator','https://www.hmdb.org/m.asp?m=85748']],
  conf='mixed', th=[42.84101,-78.85905], thn='Fuhrmann Boulevard side path lot', brick='?', hours='',
  arch='C. D. Howe', builder='Monarch Engineering Co.', archw='Industrial Heritage Trail marker (Historical Marker Database 85748): built in 1925 by the Monarch Engineering Company; its designer was C. D. Howe'),
]

PIN_NOTES={
 'cargill-pool-elevator-buffalo':'Wikipedia\'s coordinate for the elevator. The leaf-off aerial shows the long block of bins standing on the pier by the lake, inside the ring.',
}
