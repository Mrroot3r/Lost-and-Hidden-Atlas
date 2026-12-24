# December 24, 2026: places finished from the leads queue (tools/leadq.py), batch leads_cwzd.
# Sources opened: National Park Service records and Register forms, Wikipedia as raw text, SAH Archipedia,
# HMdb, WCBI news pages, Alabama News Center, a blog post on the Noxubee County Library.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
def NRL(n): return ['National Register record','https://npgallery.nps.gov/AssetDetail/NRIS/'+n]
BATCH={'key':'leads_cwzd','label':'Leads: Macon, Fairfield, Lancaster, Gautier','added':'2026-12-24 00:57'}

PLACES=[
N('old-noxubee-county-jail-1907-macon','Old Noxubee County Jail of 1907 (Noxubee County Library)','Macon','ms','gov','standing',33.10637,-88.5606,'exact','open','drive','','1907',
'A T-shaped two-storey brick jail designed by the Jackson architect William S. Hull and built by the Pauly Jail Company of Memphis, finished in 1907. The jailer and his family lived on the first floor and the prisoners were kept on the second. '
'A few months after it opened, Si Connor, condemned to hang, preached from his cell window to large crowds on Monroe Street while a gallows went up across the street; he was hanged on September 27, 1907, and the 1979 Register form says public hangings were given up after that. '
'It served as the county jail for about seventy years: the form says the county built a new jail in 1978, the library director told WCBI it closed in 1977. Residents raised money to restore it from 1982, and it opened as the Noxubee County Library in 1984.',
look='Romanesque in red brick: a five-bay front whose three middle bays step forward round a deep arched brick doorway, an arcade of windows above it, round-arched windows at the sides and a wide bracketed eave (1979 Register form). '
'A 2013 blog post on the library says some of the iron cell bars, the original doors, barred windows and the gallows were kept; the library director told WCBI the old cells are on the second floor. A National Register marker stands at the building (HMdb). A public library, so the inside can be seen when it is open.',
accn='The Noxubee County Library, 103 West Dr. Martin Luther King Jr. Drive (the marker\'s address; the Register form of 1979 gives 209 Monroe Street), in a county building. No page of the library\'s own could be read for its opening hours. Street parking.',
links=[NRL('79001333'),L('Register nomination form (1979)','https://npgallery.nps.gov/GetAsset/0d2bbe11-2bd4-4337-9f7e-24e65b8a168a'),
 L('Old Noxubee County Jail marker (HMdb)','https://www.hmdb.org/m.asp?m=92667'),
 L('WCBI: Historic Building Standing Tall For Over 100 Years','https://www.wcbi.com/?p=66380'),
 L('WCBI: Noxubee County Public Library renovates its historic roof','https://wcbi.com/?p=2368775'),
 L('Stories of the South: Noxubee County Library (2013)','https://hickoryridgestudio49.blogspot.com/2013/08/noxubee-county-library.html')],
conf='mixed',brick='yes',bcol='red',hours='?',
arch='William S. Hull',builder='Pauly Jail Company',archw='National Register form (1979): designed by William S. Hull, popular Jackson, Mississippi, architect, and built by Pauly Jail Company of Memphis',
apart='old-noxubee-county-jail-1870-macon: the county\'s earlier jail of 1870, a different building on South Washington Street, listed separately in 1990'),

N('miles-college-historic-district-fairfield','Miles Memorial College Historic District (Miles College)','Fairfield','al','school','standing',33.48128,-86.90864,'site','view','drive','','1907–1943',
'Miles Memorial College opened on this campus in January 1908, in Williams Hall, begun in 1907 and named for Bishop R. S. Williams of the C.M.E. Church in Augusta, chairman of the trustees. '
'Brown Hall followed in 1927 as the administration building, with the library, science laboratories and auditorium, and Erskine Ramsey Hall, a practice-teaching building of about 1920, was enlarged in 1943 as the library. '
'Lightning struck Williams Hall in about 1937 and took off its upper half-storey, roof and bell lantern. The district was listed on the National Register in 1994 for Black education, and in 2021 the college received a federal Historic Preservation Fund grant of $499,869 for the second phase of restoring Williams Hall.',
look='Brown Hall faces the boulevard: red brick with limestone trim, four two-storey Ionic columns set between the walls and three round-arched double doors. Williams Hall, the oldest building, is red brick on a raised brick basement, now flat-roofed, with a porch on four brick piers. '
'A red brick campus wall runs along the boulevard (1993 Register form). Interior not checked.',
accn='Miles College, a private college at 5501 Myron Massey Boulevard. Look from the boulevard; rules for visitors on the campus were not checked.',
links=[NRL('93001031'),L('Register nomination form (1993)','https://npgallery.nps.gov/GetAsset/a1152d05-d3db-4062-b327-1f9197014a13'),
 L('Alabama News Center: grant to restore Williams Hall (2021)','https://alabamanewscenter.com/?p=280953'),W('Miles College')],
brick='yes',bcol='red',
arch='Tisdale, Stone and Pinson',builder='E. G. Holladay',archw='Register form (1993), of Brown Hall: Tisdale, Stone & Pinson were the architects; E.G. Holladay was the contractor (the Park Service record lists the firm as Tisdale, Stone & Patton). The architect of Williams Hall is unknown, the form says.'),

N('hamilton-club-lancaster-pa','Hamilton Club (Long mansion)','Lancaster','pae','mansion','standing',40.03968,-76.30336,'exact','view','walk','','1891–1892',
'Built in 1891 and 1892 to designs by the Lancaster architect James H. Warner as the house of the heiress Catherine Haldeman Long, who died in 1900. '
'The Hamilton Club, named for James Hamilton, who laid out Lancaster, bought it in 1911 and still owns it. SAH Archipedia calls it a superb Richardsonian Romanesque mansion inside and out, and says it marks the heart of the city\'s old social life, across the street from St. James\' Episcopal Church.',
look='A Richardsonian Romanesque house of worked stone, with touches of the French château style (SAH Archipedia). A private club: interior not checked.',
accn='106 East Orange Street, at the corner of North Duke Street, owned by the Hamilton Club, a private club. Look from the sidewalk; city street parking and garages nearby.',
links=[L('Hamilton Club (SAH Archipedia)','https://sah-archipedia.org/buildings/PA-02-LA19')],
brick='?',
arch='James H. Warner',archw='SAH Archipedia, Hamilton Club: 1891-92, James H. Warner; designed by local architect James H. Warner'),

N('gautier-school-ms','Gautier School','Gautier','ms','school','standing',30.38366,-88.61736,'site','view','drive','','1940–1941',
'The Jackson County School Board chose a ten-acre lot off De La Pointe Drive in 1940 for a new school for the rural community. The Hattiesburg architect James Warren McCleskey designed a reinforced-concrete building with four classrooms, an auditorium with a stage, a library and a cafeteria; ground was broken in 1940 and it was dedicated on January 5, 1941. '
'It was the centre of the community: a voting place, a hall for plays and parties, and where the First Baptist Church of Gautier was organised. A flat-roofed addition and a separate four-classroom building by C. H. Lindsley of Ocean Springs followed in 1962. '
'Listed on the National Register in 2012, it is still one of Gautier\'s elementary schools (Wikipedia).',
look='A Streamline Moderne school of 1940 (Wikipedia): a long, low white building with bands of windows and a flat roof in the 2012 photographs on Wikimedia Commons, with its 1962 additions behind and beside it. Interior not checked.',
accn='A working public elementary school at 505 Magnolia Tree Drive. Look from the street; the grounds are not open to visitors during school hours.',
links=[NRL('12000922'),L('Register nomination form (2012)','https://npgallery.nps.gov/GetAsset/5469b68c-784e-4159-ae31-abdac644518a'),W('Gautier School')],
brick='no',bcol='maybe',
arch='James Warren McCleskey',builder='W. F. Breland',archw='Register form (2012): Hattiesburg architect James Warren McCleskey, Sr., designed the building; the builder was W. F. Breland (Wikipedia names him McCleskey Jr.)'),
]

PIN_NOTES={
'old-noxubee-county-jail-1907-macon':'Moved about 30 m from the National Register point onto the brick building with a red tile roof on the north side of the street, which matches the form\'s south-facing jail with a pantile roof.',
'miles-college-historic-district-fairfield':'The green of the old quadrangle north of Myron Massey Boulevard, among the oldest campus buildings; the first point was on houses a block east.',
'hamilton-club-lancaster-pa':'The club as OpenStreetMap maps it, which agrees with the address lookup for 106 East Orange Street.',
'gautier-school-ms':'Address lookup for 505 Magnolia Tree Drive.',
}
