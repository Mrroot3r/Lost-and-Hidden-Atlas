# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'box-elder-tabernacle':('some', 'Photo shows a fieldstone-walled tabernacle with red brick buttresses, quoins, window and door arches; https://en.wikipedia.org/wiki/Box_Elder_Stake_Tabernacle', 'red', ''),
 'clay-county-courthouse-ga':('no', 'Photo shows a two-storey courthouse with pale grey-white painted or rendered walls, no brick courses visible; https://en.wikipedia.org/wiki/Clay_County_Courthouse_(Georgia)', 'maybe', ''),
 'garfield-county-courthouse-wa':('?', 'Looked: Small low-resolution photo shows white-painted walls with no courses visible; cannot tell brick from wood or stucco', '', ''),
 'keepers-house-dobbs-ferry':('?', 'Looked: Only picture is an 1859 black-and-white photo of High Bridge, a different structure', '', ''),
 'lowell-carnegie-library':('?', 'Looked: Only picture is a downtown Lowell street scene, not plainly this library', '', ''),
 'marion-carnegie-library-ia':('yes', 'Photo shows a Carnegie library with red brick walls, stone trim and a red tile roof; https://en.wikipedia.org/wiki/Marion_Carnegie_Public_Library', 'red', ''),
 'od-gunn-trade-and-sale-barn-quitman':('no', 'Photo shows a barn with walls painted red (possibly painted masonry), its own colour not visible; painted is never red brick; https://en.wikipedia.org/wiki/O.D._Gunn_Trade_and_Sale_Barn', 'painted', ''),
 'orleans-county-courthouse-square':('yes', "2010 photo shows the courthouse and Surrogate's Court with red brick walls, stone trim and basement of stone; https://en.wikipedia.org/wiki/Orleans_County_Courthouse_Historic_District", 'red', ''),
 'scoby-dam':('?', 'Looked: Photo shows only the concrete dam spillway; the power plant is not visible', '', ''),
 'strater-hotel-durango':('yes', '2010 photo shows a three-storey hotel with red brick walls and white painted trim; https://en.wikipedia.org/wiki/Strater_Hotel', 'red', ''),
 'victoria-theatre-dayton':('no', 'Photo (2009) shows a cream-painted, plastered-looking Italianate front with no brick courses visible; only a small reddish band under the cornice, too small to call; https://en.wikipedia.org/wiki/Victoria_Theatre_(Dayton,_Ohio)', 'maybe', ''),
}
