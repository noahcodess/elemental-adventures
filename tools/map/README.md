# Resort map
Each piece is modeled in Blender, rendered from above with a slight lean, then given thin ink lines so it reads like a drawing.

`pip install bpy shapely opencv-python OpenEXR`, then in this folder:

    K=6 python3 harbor.py 3000 28 final      # width, samples, output name (writes final.exr and final.json)
    K=6 STRIPS=5 python3 west.py 3545 24 wfinal   # Ironworks and Azure Palms together, same 6.4655 pixels per meter, in strips to save memory
    python3 strips.py wfinal                 # joins the strips into wfinal.png
    K=6 STRIPS=4 python3 lunar.py 3349 18 lfinal    # Lunar Dunes Resort and the main road (then strips.py)
    K=6 STRIPS=2 python3 eastlot.py 1591 18 efinal  # the big Harbor parking lot (then strips.py)
    python3 espn_tex.py                      # draws the banners and signs for the Sports Resort into tex/
    K=6 STRIPS=7 python3 espn.py 6407 18 emain      # ESPN Stadium and the Sports Resort (then strips.py)
    PART=meadow K=6 STRIPS=3 python3 espn.py 2638 18 emead   # the drive out to them (then strips.py)
    K=6 STRIPS=3 python3 hub.py 3116 18 hfin        # the double lot, its bridges and The Hub (then strips.py)
    K=6 STRIPS=3 python3 omni.py 1733 18 ofin       # Omni Stonegate Resort (then strips.py)
    K=6 STRIPS=11 python3 water3.py 3621 18 waterg   # Element Water (then strips.py, saved as water.png)
    python3 ink.py final.exr final.png
    python3 base.py                          # the flat sketch of the whole resort (base.svg). shot.mjs turns it into base.png

Put the finished pictures in one folder as `harbor.png`, `harbor.json`, `west.png`, `lunar.png`, `eastlot.png`, `espn.png`, `meadow.png`, `hub.png`, `omni.png` and `base.png`, then:

    python3 pins.py <that folder> ../..      # joins the pieces, blurs the sketch around them, cuts the tiles in images/map, writes maps.js with every pin

Every piece uses the sketch board's own coordinates, so a new one only needs its left and top edge added to `PIECES` in `pins.py`. Pieces meet in open water and fade over a few meters. Where nothing is finished yet, the map shows the sketch, heavily blurred.

- `west.py`: Ironworks and Azure Palms. `west_plan.py` is the floor plan (wings, canal, roads, lots, pools, raised ground); `west_iron.py`, `west_azure.py` and `west_plants.py` build each part. `steam.py` has the wings, gears, pipes and bridges; `azure.py` has the hip roofs, balconies, pavilions, daybeds and thatch.
- `water3.py`: Element Water. `water_plan.py` is the floor plan from Noah's layout; `w_rock.py` makes the canyon and the dark rock, `w_desert.py`, `w_pirate.py`, `w_copper.py` and `w_abyss.py` are the four lands, then `w_signs.py` and `w_plants.py`. `tw.sh` renders a quick look at one part.
- `harbor.py`: Elemental Harbor and The Mariner. It lists any building that overlaps another one, the water, the stands or a road; neighbors that share a wall show small numbers, which is fine.
- `props.py`: ship, boats, buses, shelters and other things used in more than one piece.
- `places.py`: one design for every restaurant, shop and hotel. `lineup.py` renders them all side by side.
- `kit3.py`, `kit4.py`: walls, roofs, windows, ships, trees, boats. `paint.py`: the ground and water (`paint2.py` is a faster version for new pieces).
- `BORDER=x0,y0,x1,y1` renders only that part; `ink.py patch.exr out.png full.exr` lays it over the full picture.
- `lunar.py`: Lunar Dunes. `lunar_plan.py` is its floor plan (run it to see the room count); `dunes.py` has the paired buildings, lobby shells, fan palms and dry garden plants. `common_*.py` are the pieces every new scene shares.
- `espn.py`: the Sports Resort, ESPN Stadium, their parking and the drive. `espn_plan.py` is the plan (run it for spaces, rooms and drive time; the stadium and the hotel each have their own frame, `FS` and `FH`; the hotel's is turned 30 degrees); `arena.py` has the stadium, hotel tower, sky bridge and globe.
- `hub.py`: the double parking lot south of Azure Palms, the two bridges, and The Hub. `hub_plan.py` is the plan (run it for spaces and floor area).
- `earth.py`: Element Earth, the whole park. `earth_plan.py` is the plan (run it for a flat drawing). Each area is its own file: `e_front` (curved entrance), `e_fount`, `e_white`, `e_lib`, `e_paris`, `e_tundra`, `e_elder` (portal, village, castle, Hagrid's), `e_north`, `e_fiesta`, `e_wonder`, `e_tram`, `e_plants` (made by `mkplants.py` from the `pl_*.txt` parts: which trees grow in which land). `coaster.py` turns a list of points into banked track, supports and trains. Render: `K=6 STRIPS=14 python3 earth.py 4629 18 earthf`, then strips.py. `q.sh` renders one part fast. `pins.py` joins it to Omni Stonegate next door.
- `omni.py`: Omni Stonegate Resort. `omni_plan.py` is the plan (run it for rooms and spaces). Rough stone walls are stacked from thin uneven layers (`strata`).
- `eastlot.py`: the Harbor parking lot.
- `base.py`: every place in the resort, from the sketch board.

1 unit is 1 meter. The ground keeps the sketch's x and y, and anything tall moves up the page by 0.6745 times its height. No real logos are drawn: names come from the pins.
