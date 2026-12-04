# December 4, 2026: leads from the queue (tools/leadq.py), settled one by one.
# Sources read: National Register records and forms (Immanuel Lutheran, Springer; St. John's M.E., Johnson Mesa; Toogood Barns),
# Wikipedia, the Buffalo Architecture and History guide to St. Michael's and the parish's own page, Philadelphia Architects and
# Buildings, WHYY and Philadelphia Magazine on the Hale Building, HMdb (Fenwick's Grove), the Chenango Canal Association's trail page,
# the Post-Bulletin and Stone Barn Dentistry on the Toogood barn. Interiors were not visited by any source unless the entry says so.
from data_b import N
from data_ma import W
BATCH={'key':'leads_dsrp','label':'Leads settled: Philadelphia, Buffalo, Springer, Johnson Mesa, Salem County, Rochester (Minn.), Bouckville','added':'2026-12-04 08:51'}

NPR='https://npgallery.nps.gov/AssetDetail/NRIS/'

PLACES=[
N('hale-building-philadelphia','Hale Building (Lucas Building, Keystone National Bank)','Philadelphia','pae','civic','standing',39.95035,-75.16301,'exact','view','walk','','1887–',
  'A flamboyant commercial building at Chestnut and Juniper streets designed by Willis G. Hale, the architect of the Divine Lorraine. It went up in 1887 for the Keystone National Bank, was enlarged in 1892 and later altered, and has also been called the Lucas Building. After decades as a discount store with decaying floors above, it was bought by a developer in 2015 and restored from 2017 for offices over a ground-floor restaurant, with the facade kept.',
  look='Brownstone, brick and rough stone trim round arched doors and windows, mansard roofs with stepped gables, corbels, terra-cotta panels and turned wood columns, with some of the old stained glass. The upper floors were stripped and the corner altered over the years; the restoration put much of the front back.',
  accn='Private offices with a restaurant on the ground floor, at 1326-28 Chestnut Street in Center City; see it from Chestnut and Juniper streets. The office floors are not open to visitors.',
  links=[W('Willis G. Hale'),['Philadelphia Architects and Buildings: Keystone National Bank (Lucas Building)','https://www.americanbuildings.org/pab/app/pj_display.cfm/12393'],['WHYY: the Divine Lorraine, the Keystone National Bank and Willis Hale','https://whyy.org/articles/look-up-recent-redevelopment-proposals-for-the-divine-lorraine-and-keystone-national-bank-cast-light-on-a-lesser-known-19th-century-architect-willis-hale'],['Philadelphia Magazine: revitalized Hale Building (2015)','https://phillymag.com/?p=3058237'],['GBCA: building update, the Hale Building (2018)','https://gbca.com/gbca-news/building-update-hale-building/']],
  conf='', brick='?', arch='Willis G. Hale', archw='Wikipedia, Willis G. Hale (list of works: Lucas Building or Keystone National Bank, 1326-28 Chestnut Street, 1887, expanded 1892), and Philadelphia Magazine: "Designed by Hale in 1887"'),

N('st-michaels-church-buffalo','St. Michael\'s Church (Jesuit), Washington Street','Buffalo','wny','worship','standing',42.89145,-78.87109,'exact','open','walk','burned','1864–1867',
  'A German Catholic parish founded by Jesuits in 1851, which put up a small brick church that year and the present stone church from 1864, to designs by Patrick C. Keeley, the architect of St. Joseph\'s Cathedral. The church was dedicated on June 16, 1867; the tower was finished by 1876 and its lantern added in 1884. Canisius College began beside it in 1870. Lightning set it on fire on May 23, 1962, leaving a roofless shell, and it was rebuilt inside the old walls.',
  look='Walls of Buffalo limestone, Lockport silverstone and red and white Albion sandstone. The outside looks much as it did; the inside dates from the rebuilding after 1962, when the tower was cut down by 55 feet and its stone used for the baptistery on the north side. It seats about a thousand.',
  accn='An active Catholic church of the Downtown Family of parishes, at 651 Washington Street; go in for Mass. The parish office is at the rectory (Monday to Friday 9 to 3). Street parking downtown.',
  links=[['Buffalo Architecture and History: St. Michael\'s R.C. Church','https://buffaloah.com/how/1/1.10/stmich.html'],['Preservation Ready: St. Michael\'s','https://www.preservationready.org/Buildings/573WashingtonStreet'],['St. Michael Church: Mass times','https://michael-arch-7gnb.squarespace.com/']],
  conf='', brick='no', bcol='none', hours='Mass Saturday 5:30 p.m., Sunday noon, Monday, Tuesday, Thursday and Friday 6:45 a.m.; no Wednesday Mass',
  arch='Patrick C. Keeley', archw='Buffalo Architecture and History, Houses of Worship: "Architect: Patrick C. Keeley"'),

N('immanuel-lutheran-church-springer-nm','Immanuel Lutheran Church','Springer','nm','worship','standing',36.36012,-104.59188,'exact','view','drive','','1938',
  'A small Gothic Revival church built in 1938 by a congregation of mostly German immigrants who had met in homes, the Baptist church and the courthouse since 1933. They took down the empty St. Paul\'s Lutheran Church at Optimo, the first Lutheran church built in New Mexico, trucked its lumber to Springer and built this church from it, with a new corner tower. It has been used without a break since, and is among the earliest Lutheran churches left in the state.',
  look='A frame church covered in stucco (added between 1946 and 1960), with a steep metal roof and a square entrance tower with a Gothic parapet and louvers; the bell, given by a congregation in Indiana in 1916 for the Optimo church, hangs inside. In 2015 the sanctuary kept its pressed-tin ceiling, blue and yellow stained glass, beaded wainscoting, a pump organ and five pews made by a member of the congregation.',
  accn='An active church at 307 Summit Avenue, at Third Street, Springer. Service times were not found on a page of the congregation\'s own; see it from the street.',
  links=[['National Register record (15000026)',NPR+'15000026'],['National Register nomination (2015)','https://npgallery.nps.gov/GetAsset/6101fa26-a4c2-44ff-bcea-4a6d469287a6']],
  conf='', brick='no', arch='Fred Bockelman; Theo Steinmeyer', archw='National Register record, Architects field: "Bockelman, Fred; Steinmeyer, Theo"'),

N('st-johns-methodist-church-johnson-mesa-nm','St. John\'s Methodist Episcopal Church, Johnson Mesa','Raton','nm','worship','standing',36.91448,-104.20546,'exact','view','drive','','1897–1898',
  'A stone church that homesteading families built in 1897 and 1898 near the middle of Johnson Mesa, a plateau 1,000 feet above the plains east of Raton, settled from 1887 by coal miners from Blossburg and later by farmers from the Midwest. It was the social and religious centre of the mesa. After the Second World War the farms gave way to summer grazing, and the church was left standing among deserted homesteads; descendants of the settlers met there each August 14 for a service and a basket picnic.',
  look='A 24 by 36 foot gabled church of rough red sandstone with white sandstone quoins and trim round three arched windows on each side and the arched door. A small sandstone plaque over the door names the church and gives 1897; a later red marble memorial at the corner lists the families who built it. Green storm shutters go on for the winter.',
  accn='About 17 miles east of Raton on NM 72, on Johnson Mesa; the road climbs steeply through Yankee Canyon. The Register form (1978) gives a private owner and access as restricted: see it from the highway. Present owner not checked.',
  links=[W("St. John's Methodist Episcopal Church (Raton, New Mexico)"),['National Register record (78001814)',NPR+'78001814'],['National Register nomination (1978)','https://npgallery.nps.gov/GetAsset/7451bc27-32e1-4cc1-98c7-221e5653d05a']],
  conf='', brick='no', bcol='none'),

N('fenwicks-grove-mannington-nj','Fenwick\'s Grove memorial','Mannington Township','njs','curio','standing',39.62695,-75.37131,'site','view','drive','','1924',
  'A memorial stone set up on July 4, 1924, and rededicated on July 4, 1986, in a grove beside the Salem-Woodstown Road. Its words say that Major John Fenwick (1618 to 1683), who founded Salem in 1675, the first lasting English settlement on the Delaware, lies buried here, and quote his will and his colony\'s concessions. Whether he is buried on this spot is not settled: the man who recorded the marker in 2026 noted that most sources put the grave somewhere in this area, its exact place lost.',
  look='An inscribed stone in a grove by the road, near 871 Salem-Woodstown Road.',
  accn='By Salem-Woodstown Road (County Route 45) in Mannington Township, on the right going north. Who owns the grove was not found: look from the roadside and do not walk onto private ground.',
  links=[['HMdb: Fenwicks Grove','https://www.hmdb.org/m.asp?m=304140'],W('John Fenwick (Quaker)')],
  conf='mixed', brick='?'),

N('toogood-barns-rochester-mn','Toogood Barns (Stone Barn)','Rochester, Minnesota','mn','landmark','standing',44.00022,-92.47258,'site','view','drive','','1870',
  'Fieldstone barns built about 1870 by William F. Toogood, who came to Rochester in 1864, ran a meat market and then farmed hundreds of acres south of town, with his wife Alzina. The register listing of 1975 took in a north and a south barn and the stone wall round the barnyard. The main barn was gutted by fire in 1977; its stone walls stood, and since 1981 it has housed a dental office, in a neighbourhood that grew up round it east of Apache Mall.',
  look='The stone walls of the barn on 16th Street Southwest, rebuilt inside after the fire. Whether the second barn and the barnyard wall are still there was not checked.',
  accn='A private dental office (Stone Barn Dentistry) at 615 16th Street SW, Rochester; see it from the street.',
  links=[['National Register record (75001003)',NPR+'75001003'],['Post-Bulletin: Lens on history, Toogood Barn','https://www.postbulletin.com/news/lens-on-history-cutline-only-toogood-barn'],['Stone Barn Dentistry: about the barn','https://www.stonebarndentistry.com/about-us/']],
  conf='', brick='no', bcol='none', builder='William F. Toogood', archw='National Register record, Architects field: "Toogood, William F."'),

N('chenango-canal-oriskany-aqueduct','Chenango Canal aqueduct abutments and Lock 76, Oriskany Creek','Bouckville','cny','canal','ruins',42.90883,-75.52589,'area','public','walk','canal','1837–1878',
  'The north end of the Chenango Canal\'s five-mile summit level, where an aqueduct carried boats over Oriskany Creek and the canal began its drop toward Utica and the Erie Canal. The canal opened in 1837 and closed in 1878. The trough is gone; the hand-cut stone abutments still stand, and Lock 76 is just north of the creek.',
  look='Stone abutments on both banks of Oriskany Creek, in excellent condition according to the canal association, with summit water spilling down into the creek; a lock chamber just north.',
  accn='The north end of the Chenango Canal Towpath Trail, two miles north of the association\'s Cottage Museum at Route 20 and Canal Road in Bouckville. Room for two or three cars on Canal Road just past the creek crossing. The Chenango Canal Association keeps the trail open to walkers and its own page sends visitors here; who owns the land at the creek was not found, so keep to the trail and the roadside.',
  links=[['Chenango Canal Association: visit the Towpath Trail','https://www.chenangocanal.org/home/visit-the-towpath-trail'],['HMdb: Chenango Canal Towpath','https://www.hmdb.org/m.asp?m=304137'],W('Chenango Canal')],
  conf='', brick='no', bcol='none', apart='chenango-canal-summit-bouckville: the summit-level entry is the trail as a whole; this is the aqueduct and lock at its north end'),
]

PIN_NOTES={
 'hale-building-philadelphia':'Address point for 1326 Chestnut Street.',
 'st-michaels-church-buffalo':'Address point for 651 Washington Street.',
 'immanuel-lutheran-church-springer-nm':'Latitude and longitude given on the 2015 Register form.',
 'st-johns-methodist-church-johnson-mesa-nm':'Wikipedia coordinates for the listing fell in the open pasture; moved 41 m west onto the only small building there, a gabled building of about the size the form gives, on the satellite picture.',
 'fenwicks-grove-mannington-nj':'HMdb position of the marker; on the 2020 leaf-off aerial it falls in the small triangle where the road forks, with open fields round it and no grove to be seen.',
 'toogood-barns-rochester-mn':'Address point for 615 16th Street SW, on a building by the street; the Register list point is 10 m away. Which roof is the barn could not be told for sure on the satellite picture.',
 'chenango-canal-oriskany-aqueduct':'OpenStreetMap: the Canal Road bridge over Oriskany Creek, where the association says to park; LiDAR shows the canal bank meeting the creek just east of the bridge. The abutments themselves were not picked out.',
}
