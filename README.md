A single airburst over Chelyabinsk, Russia, on 15 February 2013 released about 440 kilotons of energy, about 30 times the Hiroshima bomb and more than a third of the estimated impact energy of all 1,074 fireballs that US government sensors recorded from 1988 to October 2026. The next largest, over the Bering Sea in December 2018, released about 49 kilotons; the median fireball releases about 0.2. This dataset lists every fireball (a bright meteor or small asteroid exploding in the atmosphere) in NASA JPL's Center for Near Earth Object Studies record, with its date and time, location, altitude, speed, radiated energy and estimated impact energy.

## What stands out

- **About 33 fireballs a year are reported**, from 1995 to 2025; the count reflects what the sensors see and what is released, not a trend in impacts.
- **Only 12 released 10 kilotons or more**, and 119 released 1 kiloton or more.
- **They fall everywhere**: of the 888 with a location, 438 were north of the equator and 449 south.

## Data

- `data/fireballs.csv`: one row per fireball, from April 1988 to the latest event released: time of peak brightness (UTC), latitude and longitude (negative for south and west), altitude and speed at peak brightness, total radiated energy (in units of 10^10 joules) and estimated impact energy (kilotons of TNT). About 190 fireballs have no location and about two-thirds no speed.

Events are not added in real time, the record is not complete (it holds what US government sensors detected and released), and values may be revised. Impact energy is CNEOS's estimate from the light the fireball gave off. Figures in this text refer to the data retrieved on 20 December 2026.

## Source and licence

NASA JPL Center for Near Earth Object Studies (CNEOS), [Fireball and Bolide Data](https://cneos.jpl.nasa.gov/fireballs/), via the [Fireball Data API](https://ssd-api.jpl.nasa.gov/doc/fireball.html), version 1.2, retrieved 20 December 2026. NASA/JPL treats this data as public domain and free to republish ([JPL Solar System Dynamics FAQ](https://ssd.jpl.nasa.gov/faq.html)); credit: NASA/JPL Center for Near Earth Object Studies, Fireball and Bolide Data. This does not imply endorsement by NASA or JPL. Changes made here: north/south and east/west columns turned into signed coordinates, times written in ISO format, missing values left blank, rows sorted by date.

## Upkeep

Checked weekly. A GitHub Actions job fetches the full list from the API every Monday, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty files, large loss of rows or changed headers) and commits to the main branch if it passes.
