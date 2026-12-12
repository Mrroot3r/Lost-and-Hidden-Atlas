# Leads settled from the queue, December 12, 2026: the Centennial Exposition's Memorial Hall in Philadelphia,
# the Clark Memorial Clubhouse in Clarkdale, the Colebrook ironmaster's house in Lebanon County and two
# Cataloochee buildings in the Smokies.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_dnha','label':'Leads: Memorial Hall, Clarkdale, Colebrook, Cataloochee','added':'2026-12-12 03:53'}
NPSCAT=L('NPS: History of Cataloochee','https://www.nps.gov/grsm/learn/historyculture/cataloochee-history.htm')
GSMLIST=W('List of historical structures maintained by the Great Smoky Mountains National Park')
PLACES=[
N('memorial-hall-philadelphia','Memorial Hall, Centennial Exposition','Philadelphia','pae','civic','standing',39.97965,-75.20909,'exact','open','drive','','1874–1876',
  'Built as the art gallery of the 1876 Centennial Exposition, the first world\'s fair held in the United States, Memorial Hall is the only large exhibition building of that fair still standing. Herman J. Schwarzmann designed it; work began on July 6, 1874 and it was finished for the opening on May 10, 1876, at a cost of $1.5 million, and it was built without wood so that it would not burn. It reopened in 1877 as the museum of the Pennsylvania Museum and School of Industrial Art, the beginning of the Philadelphia Museum of Art, which left in 1928; the Fairmount Park Commission had its offices here from 1958, and since October 18, 2008 it has housed the Please Touch Museum.',
  'A granite Beaux-Arts hall, 365 by 210 feet, under an iron and glass dome 150 feet high topped by a statue of Columbia, with four figures for industry, commerce, agriculture and mining at the corners of the dome. Inside are marble and ornamental plaster. The fair\'s other great halls are gone; Wikipedia names the Ohio House, still in Fairmount Park, as one of the few state buildings left from it.',
  'The one great hall left from America\'s first world\'s fair.',
  'In West Fairmount Park, at East Memorial Hall Drive and the Avenue of the Republic; the building is run by the Please Touch Museum, a children\'s museum, which charges admission. The museum\'s own site could not be opened when this was written; The Philadelphia Inquirer reported in October 2025 that it had cut back to Wednesday to Sunday, 9 a.m. to 4:30 p.m., and select holidays. Check before going. OpenStreetMap maps a park lot on the Avenue of the Republic just west of the hall.',
  [W('Memorial Hall (Philadelphia)'),W('Centennial Exposition'),L('The Philadelphia Inquirer: Please Touch Museum to reduce hours (October 2025)','https://www.inquirer.com/entertainment/please-touch-museum-new-hours-20251024.html')],
  brick='no',bcol='none',hours='?',arch='Herman J. Schwarzmann',archw='Wikipedia, Memorial Hall (Philadelphia): designed by Herman J. Schwarzman, chief engineer of the Fairmount Park Commission',
  th=[39.97898,-75.21235],thn='Park lot on the Avenue of the Republic'),
N('clark-memorial-clubhouse-clarkdale','Clark Memorial Clubhouse','Clarkdale','az','civic','standing',34.77213,-112.05626,'exact','view','drive','','1926–',
  'Clarkdale was the company town of the United Verde Copper Company, whose owner was the Montana senator William A. Clark. The clubhouse was built in 1926 with a $100,000 bequest from Clark, dedicated to his employees for their loyalty over forty years, and his family added $50,000 for furnishings and a swimming pool. Phoenix architects Fitzhugh and Byron designed it in a Spanish Colonial Revival manner with classical touches; it held a library, a 600-seat auditorium that served as the gymnasium, men\'s and women\'s lounges, a billiard room and a bowling alley, and it was the town\'s social centre throughout its history.',
  'A buff stucco building with a tile roof, arched openings and a portico on classical piers, set back from Main Street across from the old schools, a church and the post office. The walls are concrete block made by the copper company and finished with cement plaster. The Register form of 1982 found the outside virtually unaltered and the auditorium\'s stage still fitted with its curtains, including the proscenium curtain with the Clark monogram; the bowling alley had become a police office and jail and the library offices. The pool lies below the rear terrace. Interior today not checked.',
  'A copper king\'s gift to his company town.',
  'Owned by the Town of Clarkdale (Register form, 1982). Seen from North 9th Street and Main Street; OpenStreetMap maps small lots on both beside it. The Clarkdale Historical Society and Museum, at 900 First North Street, ran free guided tours of the clubhouse with the town in 2017 and 2019 (Sedona.Biz); whether tours still run was not checked, and the town\'s own site could not be opened when this was written.',
  [L('National Register nomination, Clark Memorial Clubhouse (1982)','https://npgallery.nps.gov/NRHP/GetAsset/NRHP/82001662_text'),L('National Register record 82001662','https://npgallery.nps.gov/AssetDetail/NRIS/82001662'),L('Sedona.Biz: Guided history tours of the Clark Memorial Clubhouse (2019)','https://sedona.biz/guided-historytours-of-the-historic-clark-memorial-clubhouse/')],
  brick='no',bcol='none',arch='Fitzhugh and Byron',archw='National Register nomination (1982): designed by prominent Phoenix architects Fitzhugh and Byron; the Park Service record names Fitzhugh & Byron',
  th=[34.77200,-112.05710],thn='North 9th Street lot'),
N('colebrook-iron-masters-house','Colebrook Iron Master\'s House','South Londonderry Township','pac','landmark','standing',40.23917,-76.51278,'site','view','drive','','c.1791–1796',
  'The house of the Colebrook iron furnace, which Robert Coleman and his descendants built up from 1791; the Coleman family held the furnace and the estate until 1893, when Robert Habersham Coleman\'s assets were assigned to the Pennsylvania Trust Company. The house went up in two parts between about 1791 and 1796, probably meant for one of Coleman\'s sons to live in while learning the business, and the addition perhaps for the furnace manager; none of the Colemans made it their permanent home. It was listed on the National Register in 2010.',
  'A two-and-a-half-story, three-bay brownstone house in a plain Georgian manner. The Register listing counts a spring house, kitchen house, stable, privy, carriage shed, spring trough and an 18th-century iron fence on the ten-acre tract. A Register plaque stands at Elizabethtown Road (Route 241) and Mount Wilson Road. Interior not checked.',
  'An ironmaster\'s brownstone from the Coleman iron empire.',
  'A private house at 5200 Elizabethtown Road (Route 241): look from the road only. OpenStreetMap maps a Lebanon Valley Rail Trail parking lot about 240 m to the southeast.',
  [W('Colebrook Iron Master\'s House'),L('National Register record 10000405','https://npgallery.nps.gov/AssetDetail/NRIS/10000405'),L('HMdb: Colebrook Iron Master\'s House','https://www.hmdb.org/m.asp?m=258370')],
  brick='no',th=[40.23851,-76.51061],thn='Lebanon Valley Rail Trail parking'),
N('palmer-chapel-cataloochee','Palmer Chapel, Cataloochee','Cataloochee','nc','worship','standing',35.62663,-83.10931,'exact','public','drive','','1898',
  'The Methodist chapel of Big Cataloochee, the largest community in the Smokies before the national park emptied the valley. The park\'s history page says Cataloochee people were mostly Baptist or Methodist, with Sunday school every week and preaching once a month, and names Palmer Chapel among the buildings that can still be seen; Wikipedia\'s list of the park\'s historic structures dates it 1898.',
  'A white clapboarded chapel with a small belfry over the door, where a sign reads Palmer Chapel Methodist Church (as photographs on Wikimedia Commons show), with the Palmer House, the Beech Grove School and the Caldwell house elsewhere in the same valley. Interior not checked.',
  'The valley church the park kept when the valley emptied.',
  'Great Smoky Mountains National Park. In Big Cataloochee, on the east side of the park; OpenStreetMap maps the Cataloochee horse trailhead parking about 300 m west. Road conditions and seasonal closures were not checked.',
  [NPSCAT,GSMLIST],brick='no',bcol='none',th=[35.62667,-83.11246],thn='Cataloochee Horse Trailhead Parking'),
N('beech-grove-school-cataloochee','Beech Grove School, Cataloochee','Cataloochee','nc','civic','standing',35.62644,-83.11345,'exact','public','walk','','1901 or 1907',
  'A small two-room schoolhouse built for the families of the Cataloochee Valley before the national park was made. The Park Service gives 1901 for it, Wikipedia\'s list of the park\'s historic structures 1907. The park\'s history page says the valley had three schools, with terms that usually ran from November through January, and that parents came on Friday afternoons to see what the children had learned.',
  'A white clapboarded schoolhouse under a metal roof, as photographs on Wikimedia Commons show, across Palmer Creek from the trailhead. Interior not checked.',
  'A two-room mountain school left standing in an emptied valley.',
  'Great Smoky Mountains National Park. The park page says to park at the Pretty Hollow Gap trailhead near the Cataloochee Horse Camp, walk across Palmer Creek on the wooden bridge, and take the walkway on the right. Road conditions and seasonal closures were not checked.',
  [L('NPS: Beech Grove School','https://www.nps.gov/places/beech-grove-school.htm'),NPSCAT,GSMLIST],
  brick='no',bcol='none',conf='mixed',th=[35.62667,-83.11246],thn='Cataloochee Horse Trailhead Parking'),
]
PIN_NOTES={
 'memorial-hall-philadelphia':'Wikipedia coordinate for Memorial Hall fell on the lawn south-west of it; moved onto the hall as seen on the aerial.',
 'clark-memorial-clubhouse-clarkdale':'OpenStreetMap feature for the Clark Memorial Clubhouse, 19 North 9th Street.',
 'colebrook-iron-masters-house':'Wikipedia coordinate for the house; the aerial shows a large house with outbuildings in a clearing there. The Register plaque at the road corner is about 150 m away.',
 'palmer-chapel-cataloochee':'OpenStreetMap feature, Palmer Chapel Methodist Church.',
 'beech-grove-school-cataloochee':'OpenStreetMap building named Beech Grove School by Pretty Hollow Gap Trail Road (another nearby OpenStreetMap building is named Indian Creek School).',
}
