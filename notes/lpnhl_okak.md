# lpnhl_okak: National Historic Landmarks, Oklahoma, Arkansas and Kansas
state: Arkansas, Kansas, Oklahoma
region: ar, ks, ok
date: 2026-12-22
places: 14
file: data_lpnhl_okak.py

## What this batch is
Fourteen places from Wikipedia's state lists of National Historic Landmarks that the Atlas lacked: 4 in Oklahoma, 5 in Arkansas and 5 in Kansas. Monroe Elementary School in Topeka is an extra: it is in the same Landmark listing as Sumner Elementary (87001283) and was not on the map. Sources: the Wikipedia articles, the Landmark and National Register forms, and the operators' own pages where they could be read (Park Service, Fort Sill museum, Little Rock's museum of military history, the Dickinson County museum at Abilene). Every pin was looked at on the aerial; the Fort Southerland pin was set on the earthwork as LiDAR shows it. Not checked: the state of Centennial Baptist Church since 2023; the present condition and use of Sumner School; which of Boley's 14 Landmark buildings still stand and whether its old bank has opened; storm repairs at Platt; the opening hours of Bizzell Library, Monroe School and the Seth Hays house; which Fort Sill buildings can be entered; whether the business in the Robinson House still runs; who has the Warkentin farm now and whether visits are possible. Sources disagree, and both versions are given, on Centennial Church (1905 or 1895) and on the Seth Hays house (about 1855 or 1867). Left out: the Daisy Bates House, Little Rock (a ranch house of 1955, against the style rule); the Menard-Hodges mounds (closed to the public); William Allen White's house, Emporia (already on as red-rocks-emporia); and the battlefields of the Camden Expedition, which have no old building or ruin to see. The 1836 courthouse at Washington, also part of that Landmark, is already on the map.

## Leads
| Name | Town, State | What is known | What is missing |
|---|---|---|---|
| Fort Lookout | Camden, AR | Confederate earthwork of 1864, part of the Camden Expedition Landmark; about 33.60083, -92.83444; private land with a house built on it | Whether any of it can be seen from a public road, or visited with permission |

## Tips
- The Landmark form for Platt National Park (11000628) is only a placeholder in the Park Service's record; the park's own pages on the CCC tell the story.
- For Landmark forms where the "_text" address gives only a small picture (87000518, 87001283, 74000839), `tools/form.py` with the same number read the text.
- The Camden Expedition form (Landmark) covers sites far apart. Fort Southerland is the one with earthworks open to walk; its walls do not show on the aerial, only on LiDAR.
