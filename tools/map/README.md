# Resort map
Each piece is modeled in Blender, rendered from above with a slight lean, then given thin ink lines so it reads like a drawing.

`pip install bpy shapely opencv-python OpenEXR`, then in this folder:

    K=6 python3 harbor.py 3000 28 final      # width, samples, output name (writes final.exr and final.json)
    python3 ink.py final.exr final.png       # then save as images/map/harbor.webp (and a 480 px harbor-small.webp)
    python3 pins.py final.json ../../maps.js # puts every pin on its building in the app

- `harbor.py`: Elemental Harbor and The Mariner. It lists any building that overlaps another one, the water, the stands or a road; neighbors that share a wall show small numbers, which is fine.
- `props.py`: ship, boats, buses, shelters and other things used in more than one piece.
- `places.py`: one design for every restaurant, shop and hotel. `lineup.py` renders them all side by side.
- `kit3.py`, `kit4.py`: walls, roofs, windows, ships, trees, boats. `paint.py`: the ground and water.
- `BORDER=x0,y0,x1,y1` renders only that part; `ink.py patch.exr out.png full.exr` lays it over the full picture.
- `layout.py`: every place in the resort, from the sketch board.

1 unit is 1 meter. The ground keeps the sketch's x and y, and anything tall moves up the page by 0.6745 times its height. No real logos are drawn: names come from the pins.
