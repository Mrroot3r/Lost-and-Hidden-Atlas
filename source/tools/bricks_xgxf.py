# Brick, looked up after the places were written (tools/brick.py set; the rules are in tools/brickrule.py).
# id: (red brick yes|some|no, how it is known, the brick's colour or '', the words of a source that says fire brick or '')
# or ('?', 'Looked: <what was seen>', '', '') for a look that settled nothing (tools/brick.py unsure)
BRICK={
 'ariaanje-coeymans-house':('?', 'Looked: Black-and-white 1930s HABS photo: walls are rubble stone; chimney could be brick but its colour cannot be told.', '', ''),
 'cape-florida-light':('no', 'Photograph of the lighthouse: tower is coated white, no brick courses or red showing; https://en.wikipedia.org/wiki/Cape_Florida_Light', 'painted', ''),
 'central-market-lancaster-pa':('?', "Looked: Only picture the article names is a 1942 photograph of a stall holder and wife, not the building's walls; does not settle brick.", '', ''),
 'fairview-odessa':('yes', 'Photograph of the house front: walls are red brick laid in courses, brick chimneys; https://en.wikipedia.org/wiki/Fairview_(Odessa,_Delaware,_1773)', 'red', ''),
 'fort-flagler':('?', 'Looked: Picture shows a few white-painted buildings across the parade ground from afar; the fort has many other buildings, so one view does not settle it.', '', ''),
 'hallockville-museum-farm-northville':('some', 'Photograph of the house: walls are wood shingles; two red brick chimneys on the roof; https://en.wikipedia.org/wiki/Hallock_Homestead', 'red', ''),
 'job-lane-house-bedford':('some', 'Photograph of the farmstead: house is weathered wood clapboard, with one red brick chimney; barn is wood; https://en.wikipedia.org/wiki/Job_Lane_House', 'red', ''),
 'memorial-building-topeka':('no', "1914 black-and-white dedication photograph: the hall's walls are pale and smooth with no brick courses, classical stone-like facing; red brick would show dark; https://en.wikipedia.org/wiki/Memorial_Building_(Topeka,_Kansas)", 'maybe', ''),
 'michigan-state-capitol':('no', 'Photograph of the capitol front: walls are pale cut stone throughout, no brick visible; https://en.wikipedia.org/wiki/Michigan_State_Capitol', 'none', ''),
 'spring-valley-carnegie-library-mn':('?', 'Looked: Only picture is a modern stucco/panel library with a green roof, evidently not the Carnegie building; settles nothing.', '', ''),
 'st-johns-episcopal-highgate-falls':('?', "Looked: Black-and-white 1940 photograph: brick courses show on the front and tower but the brick's colour cannot be told.", '', ''),
 'st-patricks-church-new-orleans':('no', "Photograph of the church tower and rectory: walls are covered in grey-white stucco, no brick courses visible; https://en.wikipedia.org/wiki/St._Patrick's_Church_(New_Orleans)", 'maybe', ''),
 'terrace-hill-des-moines':('yes', 'Photograph of the mansion: walls are red brick with pale stone trim, red brick chimney; https://en.wikipedia.org/wiki/Terrace_Hill', 'red', ''),
}
