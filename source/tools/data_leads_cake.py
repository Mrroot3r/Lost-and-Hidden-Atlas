# Leads settled by the leads job, December 22, 2026 (four letters: cake).
from data_b import N
from data_ma import W

BATCH={'key':'leads_cake','label':'Leads settled: Quaker Flour Mill, Polytechnic College, Milliken\'s','added':'2026-12-23 02:57'}

PLACES=[
N('quaker-flour-mill-pueblo','Quaker Flour Mill','Pueblo','co','industry','standing',38.26265,-104.60950,'site','view','walk','','1869–',
  'Built in 1869 of sandstone blocks with walls 30 inches thick, this is the oldest building in Pueblo by its Register form. It ground flour for the Quaker Flour Mill and, from 1879, the South Pueblo Flour Mill; about 1890 the Joseph Schlitz Brewing Company bought it, took off the fourth floor and the gable roof, added a two-story brick front and bottled and shipped beer here until Prohibition. A mattress maker added a one-story brick wing at the back in 1927, and when it was listed on the National Register in 1976 it had been restored as a theatre called the Show Room.',
  look='The old sandstone mill behind a two-story brick front of 1890 with segmental-arched windows, and the 1927 brick wing at the rear. The form of 1976 names open beam ceilings and a hand-powered elevator inside. What the building is used for today, and whether it can be gone into, were not checked.',
  accn='A private building at 102 South Oneida Street, a block off Union Avenue in the old South Pueblo business district. Seen from the street; street parking nearby. Its present use and owner were not checked.',
  links=[W('Quaker Flour Mill'),
         ['National Register record 76000568','https://npgallery.nps.gov/AssetDetail/NRIS/76000568']],
  brick='?', hours='',
  apart='union-avenue-district-pueblo: the mill is one building, named in the district, which has its own entry for the whole street'),
N('oneal-sells-administration-building-fort-worth','Oneal-Sells Administration Building, Texas Wesleyan University (old Polytechnic College)','Fort Worth','tx','school','standing',32.73245,-97.28028,'exact','view','walk','','1902–',
  'Polytechnic College was founded by the Methodist Episcopal Church, South, in 1890 on land east of Fort Worth given by A. S. and W. D. Hall and George Tandy, and held its first classes in 1891. This hall of Texas limestone, from a quarry at Dublin, Texas, was built in 1902 and 1903 under President Hiram A. Boaz and enlarged in 1909. The college became Texas Woman\'s College in 1914, merged into Texas Wesleyan College in 1934, and is now Texas Wesleyan University; the hall was remodelled from 1963 to 1966 with money from Cora Maud Oneal and Murray Case Sells, whose names it bears.',
  look='The limestone hall with two spiral staircases at its front entrance, and a state historical marker (Recorded Texas Historic Landmark) at the west entrance. The interior was not checked.',
  accn='On the Texas Wesleyan University campus at about 1205 Wesleyan Street in the Polytechnic Heights neighbourhood; the university\'s own building. Seen from the street and the campus walks; visitor parking rules not checked.',
  links=[W('Texas Wesleyan University'),
         ['Texas Historical Commission: Administration Building marker 5986','https://atlas.thc.texas.gov/Details/5439005986'],
         ['HMdb: Administration Building marker','https://www.hmdb.org/m.asp?m=299815']],
  brick='no', hours=''),
N('millikens-department-store-traverse-city','Milliken Place (Milliken\'s department store)','Traverse City','mi','bank','standing',44.76420,-85.62090,'area','view','walk','','1889–',
  'Built in 1889 for Hamilton & Milliken, a clothing and dry goods store founded in part by James W. Milliken, father of a Traverse City mayor and grandfather of Governor William Milliken. It grew into Milliken\'s, the town\'s best-known department store, with a tea room on the second floor looking down over the store; the family sold the chain to Uhlman\'s, Stage Stores took it over in 1996, and the store closed in 2001.',
  look='The corner building on East Front Street at Cass Street, facing the bay side, with its wide display windows. Its ground floor now holds a coffee shop and clothing shops, which are open in their own hours; the upper floors were not checked.',
  accn='A privately owned commercial building in downtown Traverse City; shops on the ground floor. Street and city lot parking downtown.',
  links=[['The Ticker: Memories of Milliken\'s','https://www.traverseticker.com/news/memories-of-millikens-a-look-back-at-the-department-store-that-built-front-street/']],
  brick='yes', bcol='red', hours=''),
]

PIN_NOTES={
 'quaker-flour-mill-pueblo':'The address point for 102 South Oneida Street from the ArcGIS geocoder; the Register list puts the mill about 60 m away.',
 'oneal-sells-administration-building-fort-worth':'The position HMdb gives for the marker at the building\'s west entrance; the aerial shows it on the building.',
 'millikens-department-store-traverse-city':'Near the corner of East Front and Cass streets, on the bay side, which is where the article puts the building; which of the two corner buildings it is was not settled.',
}
