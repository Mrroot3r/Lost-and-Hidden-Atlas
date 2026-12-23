# December 23, 2026: seven places taken from the leads queue: the old federal building at Del Rio, the 1931
# Cochise County Courthouse at Bisbee, the Brooklyn Training School for Teachers, the Fitzpatrick saloon building in
# Kansas City, the Winchester Repeating Arms works in New Haven, Hikinaakala Heiau at the mouth of the Wailua River,
# and downtown Shreveport. Each was read in sources opened for this batch: the Park Service's records and Register
# forms (the Winchester and Shreveport districts), Wikipedia, the Val Verde County Historical Commission's walking tour,
# the Bisbee Mining and Historical Museum's postcard pages, American Courthouses, Brownstoner, KC Yesterday,
# Waymarking's copy of the Garment District plaque text, The Pitch, the New Haven Independent, Visit KC, and the
# Hawaii State Parks page and brochure. Nothing comes from a video.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
NR='https://npgallery.nps.gov/AssetDetail/NRIS/'

BATCH={'key':'leads_reqh','label':'Leads: downtown Shreveport, a Kauai heiau, the Winchester works and four more','added':'2026-12-23 11:20'}

PLACES=[
N('old-federal-building-del-rio-tx','Old Federal Building (old post office, now the County Judicial Center)','Del Rio','tx','gov','standing',29.36148,-100.89968,'exact','view','walk','',
  '1911–1912',
  'Del Rio\'s post office and federal courthouse, built in 1912 in the Spanish Mission manner at the corner of South Main Street and Broadway. American Courthouses gives it as built from 1911 to 1912 to a design credited to James Knox Taylor, then the Treasury\'s supervising architect. Val Verde County owns it now and turned it into its Judicial Center in 1996; two state courts sit inside.',
  look='A three-storey building of cream-coloured stucco under a hipped roof of red tile, with three arched entrances and arched windows on the ground floor, small balconies on the second and a cornice below the third (American Courthouses). Interior not checked.',
  hook='A Spanish Mission post office on the border that became a county court.',
  accn='Owned by Val Verde County and in use as a courthouse: look from the sidewalk at South Main Street and Broadway. Visiting hours were not checked. Street parking downtown.',
  links=[L('Val Verde County Historical Commission: downtown walking tour (stop 5, Old Federal Building)','https://www.vvchc-org.whiteheadmuseum.org/downtown-area-walking-tour.html'),
         L('American Courthouses: Val Verde County (County Judicial Center)','https://courthouses.co/?p=36356')],
  brick='?',arch='James Knox Taylor',archw='American Courthouses: "Architect: James Knox Taylor"',hours=''),

N('cochise-county-courthouse-bisbee','Cochise County Courthouse (1931)','Bisbee','az','gov','standing',31.44316,-109.92133,'area','view','walk','',
  '1931',
  'When the county seat moved from Tombstone to Bisbee in 1929, a new courthouse was put up on Quality Hill on land the Phelps Dodge Corporation gave. The Tucson architect Roy Place designed it in the Art Deco manner, with white walls that call adobe to mind; work was held up by a strike of thirty men in January 1931, and it was dedicated on October 16, 1931 (American Courthouses gives the build as 1931 to 1932). Art Deco work inside and out was added under the WPA\'s Federal Art Project, and in 1935 the copper-coated Iron Man statue by Raymond Phillips Sanderson was unveiled in front.',
  look='The white Art Deco courthouse at the top of Quality Hill, with the Iron Man miners\' statue before it. Inside, a plaster relief by Sanderson, "A Cavalcade of Cochise County History", was made for the building under the Federal Art Project (Bisbee museum). Interior not checked. It stands in the Bisbee Historic District beside St. Patrick\'s church.',
  hook='A copper town\'s Art Deco courthouse with its iron miner out front.',
  accn='The working county courthouse: look from Quality Hill Road and the plaza. Visiting hours were not checked. OpenStreetMap shows small lots on Tombstone Canyon Road and Quality Hill Road close by; whether they are public was not checked.',
  links=[L('Bisbee Mining and Historical Museum: postcard of the Cochise County Courthouse and St. Patrick\'s','https://bisbeemuseum.org/?p=236004'),
         L('American Courthouses: Cochise County','https://courthouses.co/?p=2583'),W('Bisbee Historic District')],
  apart=['st-patricks-church-bisbee: the church stands beside the courthouse on Quality Hill; the two pins fall on the same address point'],
  brick='no',bcol='maybe',arch='Roy Place',builder='Clinton Campbell',archw='Bisbee Mining and Historical Museum: "Tucson architect Roy Place was hired"; American Courthouses: "Architect: Roy Place: Contractor: Clinton Campbell"',hours=''),

N('brooklyn-training-school-for-teachers','Brooklyn Training School for Teachers (P.S. 138)','Brooklyn (Crown Heights)','nyc','school','standing',40.67395,-73.95135,'exact','view','walk','',
  '1902–1907',
  'A school for training the city\'s elementary teachers, begun in 1902 and opened in 1907, with a model school joined to it where the students learned to teach. C. B. J. Snyder, the Board of Education\'s architect, made it a great H that fills the block between Prospect Place and Park Place: the training school on the Park Place side, the model school on Prospect Place, joined by a wide corridor. It was renamed the Maxwell Training School in 1920 and is Public School 138 today.',
  look='A Collegiate Renaissance Revival school building running right through the block from 760 Prospect Place to 783 Park Place, between Nostrand and Rogers Avenues (Brownstoner). Interior not checked.',
  hook='Where two-thirds of New York\'s teachers were once made.',
  accn='A working public school: look from Prospect Place and Park Place, not on school grounds during the school day. Subway and street parking in Crown Heights.',
  links=[W('Brooklyn Training School for Teachers'),
         L('Brownstoner: Building of the Day, 760 Prospect Place','https://www.brownstoner.com/architecture/building-of-the-day-760-prospect-place')],
  brick='?',arch='C. B. J. Snyder',archw='Brownstoner: "Architect: C.B.J. Snyder"; Wikipedia: designed by C. B. J. Snyder',hours=''),

N('fitzpatrick-saloon-building-majestic-kc','James Fitzpatrick Saloon Building (The Majestic)','Kansas City','kcmo','hotel','standing',39.10266,-94.58800,'exact','open','walk','',
  '1911',
  'A three-storey saloon built in 1911 for James Fitzpatrick at Tenth and Broadway, to designs by Thurtle and Thayer, with the Flanagan Brothers as builders (the Garment District plaque, as Waymarking quotes it). KC Yesterday says Fitzpatrick had the backing of the Pendergast brothers, and the plaque text says its basement was a speakeasy in Prohibition. The Sebree family and Jim Nutter restored it in the early 1980s, bringing in old bars bought in New Orleans (The Pitch), and it has been a restaurant since, the Majestic.',
  look='A three-storey tapestry-brick building with a two-storey projecting bay, described on the plaque as intact; inside, the 19th-century bars brought from New Orleans. It stands in the Register\'s Wholesale District.',
  hook='A Pendergast-era saloon that still pours.',
  accn='A working restaurant at 931 Broadway Boulevard. Visit KC lists dinner every day and a Sunday lunch, but the restaurant\'s own page was not read, so check before going. Street and lot parking downtown.',
  links=[L('KC Yesterday: Majestic Steakhouse (the Fitzpatrick Saloon Building)','https://kcyesterday.substack.com/p/majestic-steakhouse-the-fitzpatrick'),
         L('Waymarking: J. Fitzpatrick Saloon Building, 1911','https://www.waymarking.com/waymarks/WMW8DD_J_Fitzpatrick_Saloon_Building_1911_Kansas_City_Missouri'),
         L('The Pitch: The new Majestic Restaurant','https://www.thepitchkc.com/?p=37359'),
         L('Visit KC: The Majestic Restaurant','https://visitkc.com/business-detail/majestic-restaurant')],
  brick='?',arch='Thurtle and Thayer',builder='Flanagan Brothers',archw='Garment District plaque as quoted by Waymarking: "931 Broadway, 1911, architect - Thurtle & Thayer, builder - Flanagan Brothers"; KC Yesterday: "Architect/Style: Thurtle & Thayer"',hours='?'),

N('winchester-repeating-arms-works-new-haven','Winchester Repeating Arms Company works (Winchester Lofts, Science Park)','New Haven (Newhallville)','ctsw','industry','standing',41.32256,-72.92850,'site','view','walk','',
  '1883–1916',
  'The gun maker came back to New Haven in 1870 and built on this ground; by 1887 its plant covered several blocks and by the early 1900s more than six, with over a thousand hands. The first buildings are gone, but the Register form of 1988 lists the factories that were left either side of Winchester Avenue: a single-storey brick-pier factory of 1883, another of 1886, a five-storey one of 1895, and the World War I mill, forge, power house and concrete factories, many designed by the company\'s architect Leoni W. Robinson. From 1983 the empty buildings were fitted out as Science Park, and part of the complex has since been made into the Winchester Lofts apartments.',
  look='Long brick and concrete factory blocks of three to six storeys on Winchester Avenue at Munson and Henry Streets, among them the tall 1916 brass mill, 423 by 170 feet, and the five-storey factory on the north side of Munson Street (Register form). The district round it is the workers\' houses of Newhallville and Dixwell.',
  hook='The rifle that won the West was made here, and people live in it now.',
  accn='Private: apartments and offices. Look from Winchester Avenue and Munson Street. Street parking.',
  links=[W('Winchester Repeating Arms Company Historic District'),
         L('National Register record and form: Winchester Repeating Arms Company Historic District',NR+'87002552'),
         L('New Haven Independent: The Lofts Win the West','https://www.newhavenindependent.org/article/the_lofts_win_the_west')],
  brick='?',arch='Leoni W. Robinson',archw='National Register form (87002552): "indicates building designed by Leoni Robinson" for most of the 1910–1916 plant buildings; the record gives "Robinson, Leoni W. Et al."',hours=''),

N('hikinaakala-heiau-wailua','Hikinaakalā Heiau and Hauola','Wailua','hi','worship','ruins',22.04372,-159.33596,'site','public','walk','',
  '',
  'A walled temple of about an acre at the mouth of the Wailua River, part of the Wailua Complex of Heiau, the religious and royal centre of old Kauaʻi; its name means the rising of the sun, and the dawn was greeted here with prayers and chants. Traditional history puts it as early as the 1300s, and in the 1700s its walls stood six feet high and up to eleven feet wide. The place is Hauola, a place of refuge where one could escape punishment in war. After the old religion was put down in 1819 the site was turned to other uses, and in the late 1800s and early 1900s many of its stones were taken for road beds (state park brochure).',
  look='The parallel rows of big upright boulders that were the footings of the walls. When the river and the sea take the sand off the boulders along the bank, petroglyphs of people, fish and patterns show, with smooth hollows where adzes were ground (state park brochure).',
  hook='A sunrise temple at a river mouth, its walls taken for roads.',
  accn='Part of Wailua River State Park; a volunteer group, Nā Kahu Hikina A Ka Lā, looks after it. The park page gives the park\'s hours as daily 7:00 a.m. to 7:45 p.m. and charges visitors from outside Hawaii an entry fee and a parking fee, by credit card only, since February 2026; whether that applies at this spot was not confirmed. The parking point is a mapped lot in the beach park at the end of Nalu Road. A heiau is sacred: do not wrap or move rocks and leave no coins, incense or candles (the brochure asks this).',
  links=[L('Hawaii State Parks: Hikinaakalā Heiau brochure','https://dlnr.hawaii.gov/dsp/files/2014/09/Hikinaakala_brochure.pdf'),
         L('Hawaii State Parks: Wailua River State Park','https://dlnr.hawaii.gov/dsp/parks/kauai/wailua-river-state-park/'),
         W('Wailua River State Park')],
  th=[22.04014,-159.33557],thn='Beach park lot at the end of Nalu Road',
  apart=['holoholoku-heiau-wailua: another heiau of the same complex, 600 m up the river'],
  brick='no',bcol='none',hours=''),

N('downtown-shreveport-commercial-district','Downtown Shreveport (Shreveport Commercial Historic District)','Shreveport','la','town','standing',32.51425,-93.74777,'area','public','walk','',
  '1860s–1940s',
  'Shreveport was laid out in 1836 by the Shreve Town Company as a grid of eight blocks back from the Red River, and the grid is all that is left of the town before the Civil War. After the war a railroad along the river brought rows of two-storey brick stores with cast-iron fronts, still standing between Market and Commerce Streets; the oil and lumber boom after 1900 rebuilt the blocks up to Common Street on a grander scale. The 1980 Register form calls it the finest old downtown in Louisiana after New Orleans, with the state\'s only Gothic skyscraper and its only group of Chicago-style skyscrapers.',
  look='Walk Texas Street, the hundred-foot-wide main street: the 100 block\'s brick warehouses of the cotton factors, with cast-iron arcades (121 Texas has six fluted Corinthian columns, about 1860); the public square with the Caddo Parish Courthouse of 1926; the seventeen-storey Slattery Building and the fifteen-storey Commercial National Bank at Texas and Marshall; and at the head of the street the portico of the First Methodist Church, set on the street\'s centre line. On Milam Street, the Blanchard Building of 1901 and the ten-storey Lane Building at 501 Milam (Register form).',
  hook='Louisiana\'s second city downtown, from cotton warehouses to skyscrapers.',
  accn='Public streets. The courthouse, the churches and the shops keep their own hours. Lots and street parking downtown.',
  links=[L('National Register record and form: Shreveport Commercial Historic District',NR+'82002760')],
  brick='?',hours=''),
]

PIN_NOTES={
 'old-federal-building-del-rio-tx':'Address point for 100 East Broadway, Del Rio, from the geocoder.',
 'cochise-county-courthouse-bisbee':'Address point for 100 Quality Hill Road, Bisbee, from the geocoder. It falls among the buildings at the top of Quality Hill, but the aerial does not show plainly which of them is the courthouse and which St. Patrick\'s church, so the pin marks the area.',
 'brooklyn-training-school-for-teachers':'Address point for 760 Prospect Place from the geocoder.',
 'fitzpatrick-saloon-building-majestic-kc':'Address point for 931 Broadway Boulevard from the geocoder.',
 'winchester-repeating-arms-works-new-haven':'Address point for 275 Winchester Avenue (Winchester Lofts) from the geocoder; the plant spreads over several blocks round it.',
 'hikinaakala-heiau-wailua':'The National Register list point for the Wailua Complex of Heiaus, at the river mouth where the state park brochure places Hikinaakalā.',
 'downtown-shreveport-commercial-district':'The crossing of Texas and Market Streets, in the middle of the district, from the geocoder.',
}
