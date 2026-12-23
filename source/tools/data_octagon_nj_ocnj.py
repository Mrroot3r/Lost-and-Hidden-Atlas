from data_b import N
from data_ma import W
BATCH={'key':'octagon_nj_ocnj','label':'Octagon houses and many-sided old buildings, New Jersey','added':'2026-12-23 03:30'}
def NR(ref): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+ref]
PLACES=[
N('fairview-octagonal-schoolhouse-knowlton','Fairview Schoolhouse','Knowlton Township','njn','school','standing',40.92140,-75.01453,'exact','view','drive','',
 '1835–1874 (school)',
 "Pupils here faced the walls. Their desks hung on hinges from the windowsills of the eight sides, and the younger children sat on benches with no backs in the middle. George Flummerfelt built the school in 1835, with stone walls 1 foot 7 inches thick. After 1874 the graveyard round it used it as a tool shed. Of several eight-sided schools in Warren County, it was the only one left when it was listed.",
 'A small eight-sided stone building coated in cement, with slate shingles and an eight-sided brick chimney at the peak.',
 'The desks were hinged to the walls.',
 'In Fairview Cemetery on Dean Road, near Columbia. Look from the road or the cemetery lane, and keep clear of any burial.',
 [W('Fairview Schoolhouse'),['National Register form (PDF)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/77000916_text']],
 brick='some',builder='George Flummerfelt',archw='the National Register form names him as the builder'),
N('dr-smith-sanitarium-roundhouse-egg-harbor-city',"Roundhouse of Dr. Smith's Neutral Water Health Resort",'Egg Harbor City','njs','inst','standing',39.53651,-74.64281,'exact','open','drive','',
 'about 1905–',
 "Patients waded a winding canal of cedar water against the current, eating bananas and rolls as they went. Then they dried off in this wooden sun house, twelve-sided below and eight-sided above. Dr. Charles Smith, who ran the health resort, claimed to be several hundred years old. He sold it in 1921 and the main building burned about 1923. The looping canal is still there across the street. The roundhouse was boarded up in 1991 and has since become a museum.",
 'A shingled wooden roundhouse, wide at the bottom and narrower above, near the curving canal.',
 'The doctor said he was several hundred years old.',
 "City park land at London Avenue and Claudius Street. A history guide gives the historical society's hours as Wednesday and Saturday, 1 to 4 pm; call before you go.",
 [['Clio: the Roundhouse Museum','https://www.theclio.com/entry/17907'],['National Register form (PDF)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/91000267_text'],NR('91000267')],
 brick='no',hours='?'),
]
PIN_NOTES={
 'fairview-octagonal-schoolhouse-knowlton':'Eight-sided roof seen on the state aerial in the cemetery, 8 m from the published coordinate.',
 'dr-smith-sanitarium-roundhouse-egg-harbor-city':'The round building with two tiers of roof shows on the state aerial at the published coordinate.',
}
