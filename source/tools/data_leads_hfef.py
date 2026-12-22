# December 22, 2026: leads from the queue (tools/leadq.py), settled one by one.
# Sources read: the Province of Manitoba's Provincial Heritage Site pages (Brandon); Wikipedia and the Smithsonian's
# MySmithsonian page (National Museum of Natural History); the National Register record and form, the City of Opelousas
# walking tour and the Opelousas Daily World (Michel Prudhomme House); the Canadian Register (Acadian Battlefield).
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def PHS(n): return ['Province of Manitoba: Provincial Heritage Site No. '+str(int(n)),'https://www.gov.mb.ca/chc/hrb/prov/p'+n+'.html']

BATCH={'key':'leads_hfef','label':'Leads settled: five Brandon heritage sites, the Natural History Museum and two more','added':'2026-12-22 11:53'}

PLACES=[
N('paterson-matheson-house-brandon','Paterson/Matheson House, Brandon','Brandon','mb','house','standing',49.84404,-99.95249,'site','view','drive','','1893; enlarged 1904',
  'A house built in 1893 for George A. Paterson by the Brandon builders William Bell and Sons, which the Province calls a splendid example of the Eastlake style, with ornament cut by chisel, gouge and lathe. Renovations in 1904 doubled its size, and about then a stained-glass window, "Listening", designed by the Winnipeg artist John Allward, was put in on the second-floor landing. The owner, Norman A. Matheson, gave the house to the Western Region Alcoholism Foundation of Manitoba in 1969. It became a Provincial Heritage Site in 1984.',
  look='From Louise Avenue: the verandah and tower balcony with turned posts, curved brackets and spindle work, and gables trimmed with bargeboards and a half-circle of knobs. The stained-glass window is inside; interior not checked.',
  hook='Lathe-turned Eastlake trim on a Brandon house that doubled in size in 1904.',
  accn='Privately owned (the Province\'s page). Look from Louise Avenue only; parking not checked.',
  links=[PHS('011')],
  brick='yes', bcol='red', builder='William Bell and Sons', archw='Province of Manitoba page: "built for George A. Paterson in 1893 by Brandon\'s William Bell and Sons"', hours=''),

N('brandon-court-house-1884','Brandon Court House (1884)','Brandon','mb','gov','standing',49.84284,-99.93136,'site','view','drive','','1883–1884',
  'Brandon was chosen in 1883 as the seat of the new Western Judicial District, and its court house and gaol, designed by C. Osborn Wickenden (architect of the Winnipeg and Neepawa court buildings), opened officially in March 1884. The Province calls the Italianate-inspired building the oldest remaining court house on the Prairies and points to its intricate brickwork. When a new court house opened on Princess Avenue in 1910 this one was remodelled as a gaol; it served as a detention centre in 1979, the gaol was demolished in 1985, and the renovated court house became the Rideau Park Personal Care Home.',
  look='The 1884 court house, now part of a personal care home at 525 Victoria Avenue East: look for the Italianate detailing and the brickwork the Province singles out. The gaol behind it is gone. Interior not checked.',
  hook='The oldest court house left on the Prairies, now a care home.',
  accn='Owned by the Rideau Park Personal Care Home (the Province\'s page). A care home: look from Victoria Avenue East only; parking not checked.',
  links=[PHS('015')],
  brick='?', arch='C. Osborn Wickenden', archw='Province of Manitoba page: "designed by C. Osborn Wickenden"', hours=''),

N('brandon-normal-school','Brandon Normal School','Brandon','mb','school','standing',49.83069,-99.95237,'site','view','drive','','1912–1913',
  'A classically styled teacher-training school built in 1912 and 1913 to the design of Victor Horwood, then Provincial Architect; it was one of four normal schools built in Manitoba (St. Boniface, Manitou, since demolished, and Winnipeg were the others). Its first principal, Benjamin J. Hales, founded the natural history museum later established at Brandon University. Rural teachers were trained here until 1943, when National Defence took the building over for the Second World War; from 1946 it housed the provincial Department of Agriculture, and from 1959 the Agricultural Extension Centre.',
  look='The classical school building at 1129 Queens Avenue. Interior not checked.',
  hook='Where Manitoba trained its rural teachers, until the army moved in.',
  accn='Owned by the Province of Manitoba (the Province\'s page, which does not say how it is used today). Look from Queens Avenue; parking not checked.',
  links=[PHS('018')],
  brick='?', arch='Victor Horwood', archw='Province of Manitoba page: "Designed by Victor Horwood, then Provincial Architect"', hours=''),

N('merchants-bank-brandon','Merchants Bank Building, Brandon','Brandon','mb','bank','standing',49.84861,-99.95253,'exact','view','walk','','1907',
  'The Merchants Bank opened in Brandon in 1882, soon after the townsite was chosen, and in 1907 put up this Beaux-Arts Classical building to the design of the Montreal firm of Taylor, Hogle and Davis. The bank was absorbed by the Bank of Montreal in 1922. The building was given to the City, was Brandon\'s first public library from 1944 to 1983, and was then handed to the Brandon Chamber of Commerce, which reopened it in 1986 after major renovations.',
  look='Ionic columns and decorative wrought ironwork on Rosser Avenue, in the business district. Interior not checked.',
  hook='A Beaux-Arts bank that became Brandon\'s first library.',
  accn='Owned by the Brandon Chamber of Commerce (the Province\'s page). Look from Rosser Avenue; whether visitors may go in and when was not found.',
  links=[PHS('024')],
  brick='?', arch='Taylor, Hogle and Davis', archw='Province of Manitoba page: "designed by the Montreal architectural firm of Taylor, Hogel and Davis" (the page spells it Hogel)', hours=''),

N('st-matthews-cathedral-brandon','St. Matthew\'s Anglican Cathedral, Brandon','Brandon','mb','worship','standing',49.84348,-99.95509,'exact','view','walk','','1912–1913',
  'The cathedral church of the Anglican Diocese of Brandon, built in 1912 and 1913 to the designs of the Brandon architect W. A. Elliott by William Bell and Son. The Province calls it a carefully modelled mass of limestone and brick in the English Gothic Revival style, with a complex floor plan that joined the church to rooms for Sunday school and parish life, as Anglican churches of those prosperous years began to do. It became a Provincial Heritage Site in 1999.',
  look='Limestone and brick walls, many rooflines, crenellations and tall lancet windows at 403 Thirteenth Street. The Province singles out the interior as particularly beautiful; when it is open was not found.',
  hook='Brandon\'s Gothic cathedral of the 1912 boom.',
  accn='Owned by the Parish of St. Matthew (the Province\'s page). An active church: look from Thirteenth Street; service times were not read.',
  links=[PHS('104')],
  brick='yes', bcol='red', arch='W. A. Elliott', builder='William Bell and Son', archw='Province of Manitoba page: "Built in 1912-13 to designs by Brandon architect W.A. Elliott, and constructed by the firm of William Bell and Son"', hours=''),

N('national-museum-natural-history-dc','National Museum of Natural History, Washington','Washington','dc','civic','standing',38.8913,-77.0259,'site','open','walk','','1903–1911',
  'The Smithsonian\'s natural history museum, one of its first buildings made purely to hold the national collections. Congress authorized it in 1902, the Washington firm of Hornblower & Marshall designed it, and soil testing for the foundations was set for July 1903. It opened to the public on March 17, 1910, though it was not fully finished until June 1911. It was the first building on the north side of the Mall under the McMillan plan of 1901, and Wikipedia calls it Neoclassical.',
  look='The domed building on the Mall at 10th Street and Constitution Avenue. Under the rotunda is the Baird Auditorium, finished in 1909, whose shallow tile dome by the Guastavino company spans 90 feet. Admission is free (Wikipedia).',
  hook='The Smithsonian\'s 1910 museum on the Mall.',
  accn='Run by the Smithsonian Institution. Free. Hours from the Smithsonian\'s MySmithsonian page for the museum, read December 2026. Parking not checked; the Mall is reached on foot.',
  links=[W('National Museum of Natural History'),L('Smithsonian: National Museum of Natural History (hours)','https://my.si.edu/locations/national-museum-of-natural-history')],
  brick='?', arch='Hornblower & Marshall', archw='Wikipedia: "The D.C. architectural firm of Hornblower & Marshall was chosen to design the structure"', hours='Daily 10 a.m. to 5:30 p.m.; closed December 25'),

N('michel-prudhomme-house-opelousas','Michel Prudhomme House, Opelousas','Opelousas','la','house','standing',30.5439,-92.07664,'area','ask','drive','','c. 1770',
  'A French Colonial house built by Michel Prudhomme, who gave a large tract of his land for St. Landry Catholic Church; the City of Opelousas calls it believed to be the oldest building still on its first site in St. Landry Parish, about 1770, and the National Register record gives 1775. It was later owned by the Ringrose family, and some still call it Ringrose Plantation; Union officers were quartered in it during the Civil War. The nonprofit St. Landry Preservationists look after it, and the Opelousas Daily World reported the group short of members and money, the house of cypress and mud brick unlived in for more than half a century and in need of a new cypress-shingle roof and porch repairs.',
  look='A two-storey French Creole house whose upper porch stands on original brick columns (Daily World), with a pigeonnier of hewn cypress on the grounds, one of few left in Louisiana, and a big camellia tree (the City). Interior not checked.',
  hook='Possibly the oldest house in St. Landry Parish, with its pigeonnier.',
  accn='Kept by St. Landry Preservationists Inc., a nonprofit (Opelousas Daily World). The City\'s walking tour says it is available for tours, meetings and receptions by appointment and gives the telephone number (337) 948-8011 (the same page also prints 337-942-8011). The City\'s tour gives 1128 Prudhomme Circle and the Register 1152; the house is at the end of Prudhomme Circle. Otherwise look from the street.',
  links=[L('City of Opelousas walking tour: Michel Prudhomme House','https://www.cityofopelousas.com/historic-district-walking-tour/north-opelousas-tour/c-michel-prudhomme-house-c-1770/'),L('National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/77001518'),L('Opelousas Daily World: A historic Opelousas home hangs in the balance','https://news.yahoo.com/historic-opelousas-home-hangs-balance-010020095.html')],
  conf='mixed', brick='some', bcol='red', hours=''),

N('acadian-battlefield-hillsborough','Acadian Battlefield (Battle of Hillsborough, 1755)','Hillsborough','nb','fort','traces',45.92211,-64.64526,'area','view','walk','','1755; cairn 1922',
  'The marsh below the village where, on September 3, 1755, an Acadian and French force under Charles Deschamps de Boishébert caught a detachment of Major Frye\'s men sent from Fort Cumberland to burn the Acadian settlements on the Petitcodiac and round up the people for deportation. The British, who had burned the village, were cut off from their boats on the open fields and fought for several hours before getting away; the Canadian Register compares the losses to all the British suffered taking Fort Beauséjour that summer. The Acadians mounted no further organised resistance to the expulsion.',
  look='A stone cairn of 1922 above the battlefield, whose inscription reads in part "COMBAT of the PETITCODIAC Near this town on 3rd September, 1755". Below it the open marsh with the dykes and an aboiteau the Acadians had built some fifty years before the battle; the Register says the landscape is unaltered.',
  hook='Where Acadians beat back a deportation raid in 1755.',
  accn='A local historic place of the municipality, at 2861 Main Street (Canadian Register). Who owns the field is not stated: see the cairn and the marsh from Main Street. Parking not checked.',
  links=[L('Canadian Register of Historic Places: Acadian Battlefield','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=18123')],
  brick='no', bcol='none', hours=''),
]

PIN_NOTES={
 'paterson-matheson-house-brandon':'Address lookup of 1039 Louise Avenue, Brandon.',
 'brandon-court-house-1884':'Address lookup of 525 Victoria Avenue East, Brandon.',
 'brandon-normal-school':'Address lookup of 1129 Queens Avenue, Brandon.',
 'merchants-bank-brandon':'Address lookup of 1043 Rosser Avenue, Brandon.',
 'st-matthews-cathedral-brandon':'Address lookup of 403 Thirteenth Street, Brandon.',
 'national-museum-natural-history-dc':'Wikipedia article coordinate, on the museum building.',
 'michel-prudhomme-house-opelousas':'Address lookup of 1152 Prudhomme Circle; the National Register list gives 30.544167, -92.076389, about 30 m away. The aerial is blurred under trees and the house could not be picked out, so the pin marks the area.',
 'acadian-battlefield-hillsborough':'The address lookup of 2861 Main Street, the Canadian Register\'s address for the battlefield and cairn, fell on a small building with a lot beside the marsh; the cairn could not be picked out on the aerial, so the pin was moved onto Main Street beside the marsh and marks the area only.',
}
