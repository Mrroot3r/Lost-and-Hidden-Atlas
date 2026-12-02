# Alabama: a scatter of National Register places in Russell, Macon and Limestone counties, read from the
# National Register records and Wikipedia articles, with visiting details from search results where a page quoted them.
from data_b import N
from data_ma import W

def NR(n, label='National Register record'): return [label, 'https://npgallery.nps.gov/AssetDetail/NRIS/%s' % n]
PRIV = 'Private property; look from the public road only. Who owns it now, and any open days, not checked.'

BATCH={'key':'al_ruhm','label':'Alabama: Russell, Macon and Limestone counties','added':'2026-12-02 04:28'}

PLACES=[
N('fort-no-5-phenix-city','Fort No. 5 (Confederate Fort)','Phenix City','al','fort','traces',32.48333,-85.03444,'area','ask','drive','','1863–',
  'A pentagonal earthen fort, each side about 30 yards, built in 1863 as one of eight forts defending Columbus, Georgia, a major producer of war goods for the Confederacy. On April 16, 1865, at the Battle of Columbus, the Confederate army was badly undermanned and the fort was left empty as Union troops took the city. The National Register nomination calls it the best preserved of the two that remained of the series. Listed in 1976.',
  'Earthen walls with a cannon pad on the west wall and a network of trenches outside the south wall, as shown in the 1975 Register photographs. Whether the earthwork is unchanged today was not checked.',
  '','The Park Service lists parking and wheelchair access at the site, and a roadside marker stands on U.S. 80/280 near Stadium Drive. The land is listed as open to visitors but who manages it was not checked. No hours found.',
  [W('Fort No. 5'), NR('76000354'), ['National Park Service: The Confederate Fort','https://www.nps.gov/places/the-confederate-fort.htm']],
  conf='', th=None, thn=None, brick='no', bcol='none', arch='Jeremy Gilmer', archw='National Register record (architect: Gilmer, Major General Jeremy)'),

N('old-russell-county-courthouse-seale','Old Russell County Courthouse','Seale','al','civic','standing',32.29848,-85.16744,'area','view','drive','','1869–',
  'A two-storey T-shaped red brick courthouse with a two-storey portico of Roman Doric columns, built for Russell County when Seale became the county seat. Simeon O\'Neal won the contract with a bid of $6,500 and the building was first used in 1869. Wings were added and the whole building re-bricked in 1908. The seat moved to Phenix City in 1935 (the Register form) and the Seale courthouse stayed in use as a branch until 1943; sources differ on the exact year of the move. After use by a draft board and the schools it stood empty from 1958. The Register form, written in 1974, proposed restoring it as a museum. Listed in 1974.',
  'The portico and the arched windows with keystones. The walls are 42-inch thick in the old vault room on the ground floor. Present condition and whether it can be entered were not checked.',
  '','Owned by Russell County in 1974. A search result says a fair is held at the old courthouse every Labor Day to raise money for its upkeep and that it may now serve as a museum; no opening hours were found. Ask the county.',
  [NR('74000436'), W('Russell County Courthouse at Seale'), ['Alabama Tourism: Old Russell County Courthouse','https://www.alabama.travel/places-to-go/old-russell-county-courthouse']],
  conf='', th=None, thn=None, brick='yes', bcol='red', arch="Simeon O'Neal", archw="National Register record (architect: O'Neal, Simeon; he won the building contract)"),

N('uchee-methodist-church','Uchee Methodist Church','Hatchechubbee','al','worship','standing',32.35333,-85.33139,'site','view','drive','','1859–',
  'A Greek Revival country church built about 1859 by the master carpenter L. Scott Johnson, who also built the Greek Revival Good Hope Baptist Church nearby. The congregation dates from 1833 and met in a log church from 1836. The Register form says the church stands on its original site. In 1980 the porch floor was rebuilt, the windows replaced and the pulpit end reversed, and the pews turned to an angle; the old rear section kept for the Black congregation was removed. The congregation dispersed in the mid-1980s but members kept watch over the building. Listed in 1997.',
  'A weatherboarded building with a deep porch, on brick foundations. A small cemetery lies some way behind it, partly owned by the Walker and Williamson families. Interior not checked beyond the Register form.',
  '','Open times and ownership today were not found; look from County Road 22, 1.8 miles west of the junction of County Roads 65 and 22.',
  [W('Uchee Methodist Church'), NR('97000654')],
  conf='', th=None, thn=None, brick='?', arch='L. Scott Johnson', archw='National Register form: Johnson, L. Scott (builder), a master carpenter'),

N('bass-perry-house-seale','Bass-Perry House (Magnolia Green)','Seale','al','landmark','standing',32.34611,-85.1325,'site','view','drive','','1840–1844',
  'A Greek Revival plantation house built between 1840 and 1844 for Hartwell Bass, who came from Virginia and grew cotton with enslaved labour. It passed to his widow Elizabeth and her son-in-law Patrick Henry Perry and stayed in the family until 1939. Hillary Mott, later chairman of the Nehi Corporation, owned it from 1939 to 1968. Listed in 1976 as Bass-Perry House, also called Magnolia Green.',
  'A Greek Revival house; the 1976 Register photographs are the only description read. Interior not checked.',
  '',PRIV+' It stands about 4 miles northeast of Seale on U.S. 431.',
  [W('Bass–Perry House'), NR('76000355')],
  conf='', th=None, thn=None, brick='?'),

N('glenn-thompson-plantation-pittsview','Glenn-Thompson Plantation (Cedar Heights)','Pittsview','al','landmark','standing',32.13722,-85.15083,'site','view','drive','','1837–',
  'A Greek Revival plantation house built in 1837 by Massilon McKendree Glenn, a trustee of the Glennville Female Academy, five years after the Treaty of Cusseta ceded Muscogee land. He traded it in 1840 to the planter George Hargraves Thompson, whose son Willis was among the first in the area to turn his land to pecans. A hipped roof covers the house and its six-column front portico; a rear addition of 1840 added four rooms. A sunroom was added in the 1940s. Listed in 1980.',
  'Original wood mantels in the first four rooms and a double front door with sidelights and a transom, per Wikipedia. Interior not checked.',
  '',PRIV,
  [W('Glenn–Thompson Plantation'), NR('80000735')],
  conf='', th=None, thn=None, brick='?'),

N('macon-county-courthouse-tuskegee','Macon County Courthouse','Tuskegee','al','civic','standing',32.42444,-85.69083,'exact','open','drive','','1905–1906',
  'A Romanesque Revival courthouse on the square at Tuskegee, designed by J. W. Golucke and built in 1905, completed 1906. Its clock tower is adorned with gargoyles, and it is the only courthouse in Alabama with gargoyles and the only one in the state by Golucke, who designed many in Georgia. It has granite trim and replaced an earlier brick courthouse. Gerrymander and syphilis-study cases were heard here. A Confederate monument in front of it is disputed. Listed in 1978.',
  'The gargoyles on the clock tower and the granite trim.',
  '','A working courthouse at 101 East Northside Street; the square can be seen at any time. Office hours not checked.',
  [W('Macon County Courthouse (Alabama)'), NR('78000495')],
  conf='', th=None, thn=None, brick='?', hours='?', arch='J. W. Golucke', archw='Wikipedia: designed by J.W. Golucke'),

N('creekwood-creekstand','Creekwood','Creekstand','al','landmark','standing',32.3,-85.47944,'area','view','drive','','c. 1850–',
  'A two-storey, four-over-four plan Greek Revival house on brick and mortar piers near Creekstand, with a full-width porch on Tuscan columns and a three-quarter-width balustraded balcony above. A two-storey west wing and a one-storey north wing were added in the 1920s. Listed in 1989 with two contributing buildings. Wikipedia gives c. 1850 as the date.',
  'Brick piers and a Tuscan-columned porch. Interior not checked.',
  '',PRIV,
  [W('Creekwood'), NR('89000310')],
  conf='', th=None, thn=None, brick='?'),

N('belle-mina-limestone','Belle Mina','Belle Mina','al','landmark','standing',34.64472,-86.88028,'site','view','drive','','1826–',
  'A red brick Late Georgian house finished in 1826 for Thomas Bibb, Alabama\'s second governor, at the centre of a 2,500-acre plantation worked by enslaved people. With no sawn lumber or bricks to be had, Bibb built a sawmill and a brick kiln and enslaved skilled artisans to make the materials and build the house; outbuildings went up as late as 1835. The Bibb family held it until 1941. A kitchen wing and garage were added in 1967. Listed in 1972.',
  'One of the earliest columned plantation houses in Alabama. Interior not checked.',
  '','Privately owned and, according to a marker listing, not open to the public; look from the road. Tour times, if any, not found.',
  [W('Belle Mina'), NR('72000164'), ['Historical Marker Project: Belle Mina / Woodside','https://historicalmarkerproject.com/markers/HMJIC_back-to-HMJIC.html']],
  conf='', th=None, thn=None, brick='yes', bcol='red'),

N('woodside-belle-mina','Woodside (burned 2022)','Belle Mina','al','landmark','gone',34.65167,-86.87333,'area','view','drive','','1861–2022',
  'A two-storey Greek Revival house built in 1861 by Porter Bibb for his daughter Mary Chambers Bibb, half a mile from Belle Mina. It had a center-hall plan, a double-height portico widened across the front in the early 1900s, and Greek Revival mantels and panelled stair walls. Listed in 1982. Wikipedia says it was destroyed by fire in late November 2022; what remains on the site was not checked.',
  'The site only; privately owned. A marker listing says Belle Mina and Woodside are not open to the public.',
  '',PRIV,
  [W('Woodside (Belle Mina, Alabama)'), NR('82002048')],
  conf='', th=None, thn=None, brick='?'),

N('robert-donnell-house-athens','Robert Donnell House','Athens','al','landmark','standing',34.79611,-86.96806,'exact','view','drive','','1840–',
  'A two-storey clapboard house at 601 South Clinton Street built in 1840 for Robert Donnell, a minister who came to Athens in the 1820s to found a Presbyterian church. After his death in 1855 it passed to his son James, and in 1869 Joshua P. Coman bought it for the Athens Male College. The city bought it in 1879; in 1889 it went to the North Alabama Experiment Station and Agricultural School. It returned to the city in 1936 and stands on the campus of Athens Elementary School. A two-storey portico with paired square columns covers the entry. Recorded by the Historic American Buildings Survey. Listed in 1973.',
  'The double-height portico and the centre-hall plan.',
  '','On a school campus: look from the street and do not enter the grounds during school hours without asking the school. Interior not checked.',
  [W('Robert Donnell House'), NR('73000354')],
  conf='', th=None, thn=None, brick='no', bcol='none'),

N('blackburn-house-athens','Blackburn House','Athens','al','landmark','standing',34.79222,-87.05444,'site','view','drive','','c. 1873–',
  'A one-and-a-half-storey saltbox house of about 1873 with an Italianate portico on four chamfered columns, near Athens. Restored in the early 1980s, it then served as an antique store. On the Alabama Register in 1983 and the National Register in 1984.',
  'The Italianate portico and the centre-hall plan. Whether it is still a shop was not checked.',
  '','Present use and opening hours not found; look from the road.',
  [W('Blackburn House (Athens, Alabama)'), NR('84000643')],
  conf='', th=None, thn=None, brick='?'),

N('old-post-office-athens','Old Athens Main Post Office','Athens','al','civic','standing',34.8025,-86.97278,'exact','view','drive','','1932–1933',
  'A Neoclassical Revival post office begun on September 15, 1932, with Works Progress Administration money ($70,000 authorized by Congress), opened November 1, 1933 and dedicated December 18, 1933. The Postal Service left in the 1970s and Limestone County bought it in 1979 for $103,500 as the Washington Street Courthouse Annex; the county archives sat in its basement from 1980 to 2004. It lies one block from the courthouse square and is part of the Courthouse Square Commercial Historic District. Listed in 1982.',
  'A Neoclassical front one block off the square. Interior not checked.',
  '','A county office building; the outside can be seen from the street at any time. Hours not checked.',
  [W('Old Athens, Alabama Main Post Office'), NR('82002047')],
  conf='', th=None, thn=None, brick='?', hours='?'),
]

PIN_NOTES={
 'fort-no-5-phenix-city':'The coordinate in the Wikipedia article; the aerial shows only woods at the pin, so it marks the area.',
 'old-russell-county-courthouse-seale':'The National Register point at Courthouse Square, Seale; the aerial there is blurred and shows open ground, so the pin marks the area.',
 'uchee-methodist-church':'The coordinate in the Wikipedia article.',
 'bass-perry-house-seale':'The coordinate in the Wikipedia article.',
 'glenn-thompson-plantation-pittsview':'The coordinate in the Wikipedia article.',
 'macon-county-courthouse-tuskegee':'The coordinate in the Wikipedia article.',
 'creekwood-creekstand':'The National Register point; the pin marks the area.',
 'belle-mina-limestone':'The coordinate in the Wikipedia article.',
 'woodside-belle-mina':'The coordinate in the Wikipedia article; the aerial shows a clearing at the pin, so it marks the area.',
 'robert-donnell-house-athens':'The coordinate in the Wikipedia article.',
 'blackburn-house-athens':'The coordinate in the Wikipedia article.',
 'old-post-office-athens':'The coordinate in the Wikipedia article.',
}
