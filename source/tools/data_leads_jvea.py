# December 7, 2026: a leads session (tools/leadq.py next 12): four places from leads that stood up, in Michigan,
# Nova Scotia, Wyoming and New York. Facts come from sources opened in this session: Wikipedia read as raw text, the
# Iron Mountain Daily News (October 2024), Northern Michigan History, the Canadian Register of Historic Places statement
# for Bayview Cemetery, the Wyoming State Historic Preservation Office's listings page and the Episcopal Diocese of
# Wyoming's page for St. Andrew's, and Livingston County's own poorhouse timeline. Red brick '?' where no source said.
from data_b import N
from data_ma import W
def L(t,u): return [t,u]
BATCH={'key':'leads_jvea','label':'Leads finished: Iron Mountain MI, Mahone Bay NS, Atlantic City WY, Geneseo NY','added':'2026-12-07 14:50'}
PLACES=[
N('ardis-furnace-iron-mountain','Ardis Furnace','Iron Mountain','mi','industry','ruins',45.83694,-88.05278,'site','view','drive','','1908–1910',
  'An experimental blast furnace that the Iron Mountain mining man John T. Jones built in 1908 to test his "step" process for getting nearly pure pig iron out of low-grade ore. In place of a stack it had a rotating steel tube about 100 to 120 feet long and 8 feet across, lined with firebrick and laid at a slight slope on concrete supports of stepped height; he named it after his youngest daughter, Leah Ardis. The lining could not stand the heat, and operations were suspended in April 1910 after a last two-week test; Jones lost his fortune on it. When the remains were to be cleared in the early 1970s the Hanna Mining Company bought them and gave them to the Menominee Range Historical Foundation, and the site became a Michigan State Historic Site in 1971 and was listed on the National Register in 1972.',
  look='Only the row of concrete piers that carried the tube remains. A state historical marker stands at the site (erected 1971), and the historical foundation has posted written material there. Wikipedia carries photographs taken in October 2010.',
  hook='A furnace that lay on its side and spun, and broke its maker.',
  accn='At the northeast corner of Aragon and Antoine Streets on the north side of Iron Mountain, reached from US 2. Wikipedia says the Hanna Mining Company gave the remains to the Menominee Range Historical Foundation. No page read says whether the ground is open to walk on: look from the street. Hours not checked.',
  links=[W('Ardis Furnace'),L('Iron Mountain Daily News: Back to the Present, the Ardis Furnace (October 2024)','https://www.ironmountaindailynews.com/news/local-news/2024/10/back-to-the-present-62'),L('Northern Michigan History: The Ardis Furnace in Iron Mountain','https://northernmichiganhistory.com/the-ardis-furnace-in-iron-mountain/')],
  conf='mixed',brick='no',bcol='none',fireb='"lined with firebrick" (Wikipedia; Northern Michigan History), the lining that failed; it is not said to survive',
  arch='John T. Jones',archw='Wikipedia (infobox and text) and the Iron Mountain Daily News: built by John T. Jones to his own patented process'),

N('bayview-cemetery-mahone-bay','Bayview Cemetery (the Mush-a-Mush burying ground)','Mahone Bay','ns','burial','standing',44.45375,-64.38211,'site','public','walk','','by 1774–',
  'The burying ground of the German-speaking "foreign Protestant" settlers who took up farm grants at Mahone Bay from 1754; until 1774 they buried their dead at Lunenburg, and by then they had their own ground here, called the burying ground at Mush-a-Mush after the nearby river. It took the name Bayview Cemetery by 1872. Mahone Bay\'s first Anglican church (1833) and Presbyterian church (1861) stood on it; both buildings had been moved away by 1887 and their churchyards became more burial ground. A volunteer cemetery company ran it from 1925 until 2007, when the Town of Mahone Bay took it over.',
  look='Late-1700s stones of soft local slate and sandstone, among them Lunenburg County\'s oldest surviving German inscription, on the slate stone of Ana Catherina Zwicker (died 1780), cut in uneven block letters; other hand-cut stones in Gothic script, a tulip on George Eisenhauer\'s of 1805 and a heart on an infant\'s. Also Victorian grave curbs, cast-iron railings with linked hearts and stepped crosses, and the concrete and marble monument of the Reverend William Henry Snyder (died 1889) in the old Anglican churchyard. The fence along Edgewater Street is listed among its features.',
  accn='A working town cemetery run by the Town of Mahone Bay, on the hillside above Edgewater Street at the head of the harbour, with its municipal heritage designation on the land at Main Street and Clearland Road. Treat it as a cemetery in use: daylight, quietly, and do not touch the old slate stones. Hours not checked.',
  links=[L('Canada\'s Historic Places: Bayview Cemetery','https://www.historicplaces.ca/en/rep-reg/place-lieu.aspx?id=12008')],
  brick='no',bcol='none',
  apart=['trinity-united-mahone-bay: the cemetery is the old burying ground on the hill; Trinity United is a church building about 200 m away','st-johns-lutheran-mahone-bay: a separate church building about 250 m away']),

N('st-andrews-episcopal-atlantic-city-wy','St. Andrew\'s Episcopal Church','Atlantic City','wy','worship','standing',42.49752,-108.73096,'site','open','drive','','1912',
  'A log church that the Episcopal Diocese of Wyoming says was first built in 1912, when Atlantic City was one of the largest communities in the state and gold mining was at its height. After the bust, when the town shrank towards a ghost town, the church was kept going for the people who stayed and later for travellers on the improved South Pass road. The Wyoming State Historic Preservation Office calls it hand-built by pioneers and locals in folk log construction, and says it was on the National Trust\'s first list of 109 significant structures in 1966 and was recorded by the Historic American Buildings Survey in 1974. It was added to the National Register on December 11, 2023.',
  look='A log church, still in use; the diocese says its door is always open. Interior not checked.',
  accn='An active Episcopal church at 50 East Forbes Street, Atlantic City, beside the Atlantic City Mercantile, under the Episcopal Diocese of Wyoming. Services from the diocese\'s page for St. Andrew\'s, read December 2026. Atlantic City is on a gravel road south of Wyoming 28; winter road conditions not checked.',
  hours='Sundays: Morning Prayer 10 a.m.; Holy Eucharist one Sunday a month, 10 a.m.',
  links=[L('Episcopal Diocese of Wyoming: St. Andrew\'s, Atlantic City','https://episcopalwy.org/region-6/standrews-atlanticcity'),L('Wyoming SHPO: National Register listings in Atlantic City','https://wyoshpo.wyo.gov/index.php/nr-by-county-test/30-atlantic-city')],
  brick='no',bcol='none',
  apart='atlantic-city-mercantile-wy: the Mercantile is the neighbouring store and saloon building; this is the church'),

N('livingston-county-home-geneseo','Livingston County Poorhouse (County Home) buildings','Geneseo','wny','inst','standing',42.79668,-77.79061,'area','view','drive','','1850–1964',
  'Livingston County bought about 136 acres on the Canandaigua Road (now Route 20A) for a poorhouse farm in 1829. A three-storey brick building was finished on the north side of the road in 1850; a fire in it in February 1868 killed five women locked in cells at the back, and a second brick building for the mentally ill was finished later that year, enlarged in 1874, with a third in 1879. Renamed the Livingston County Home in 1892, it ran a farm until 1956; residents moved to a new home and infirmary built just to the south in 1964, and the old buildings served county offices into the 1970s. When the county thought of demolishing them in 1983, a local campaign saved them; they were sold in 1989 and the middle one became the Oak Valley Inn.',
  look='The three brick buildings of 1850, 1868 and 1879 stand in a row on the north side of Route 20A. The county historian says they have been renovated and are nearly full of businesses, and that the westernmost was being fitted out as a restaurant and brewery from 2018. Two poorhouse cemeteries are nearby: the old one behind the buildings, and the new one along Volunteer Drive, made into a small memorial park in 2001; a 2023 radar survey found 81 unmarked graves, now marked with flat metal disks. Interior not checked.',
  accn='Privately owned buildings holding businesses, on Lakeville Road (Route 20A) at Millennium Drive. Look from the road, or go in only to a business that is open to the public. The pin marks the state historical marker at the corner, as HMdb places it; the buildings are on the north side of the road. Hours not checked.',
  links=[L('Livingston County: Poorhouse / County Home timeline','https://livingstoncountyny.gov/1299/Poorhouse')],
  brick='?')
]
PIN_NOTES={
 'ardis-furnace-iron-mountain':'Wikipedia\'s coordinate for the Register listing, at Aragon and Antoine Streets; checked on the aerial.',
 'bayview-cemetery-mahone-bay':'OpenStreetMap\'s cemetery area for Bayview Cemetery (the Canadian Register entry\'s point fell on Edgewater Street below it); checked on the aerial.',
 'st-andrews-episcopal-atlantic-city-wy':'The address point for 50 East Forbes Street from the ArcGIS geocoder, about 70 m from the National Register list coordinate; checked on the aerial.',
 'livingston-county-home-geneseo':'HMdb\'s position for the county poorhouse marker at Lakeville Road and Millennium Drive; checked on the aerial.',
}
