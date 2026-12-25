# Resort map
Each piece is modeled in Blender, rendered from above with a slight lean, then given thin ink lines so it reads like a drawing.

`pip install bpy shapely opencv-python OpenEXR`, then in this folder:

    K=6 python3 harbor.py 2700 34 out      # width, samples, output name (writes out.exr)
    python3 ink.py out.exr "Elemental Harbor Map.png"

- `harbor.py`: Elemental Harbor and The Mariner. It prints a warning if any building touches another one, the water, the boardwalk or a road.
- `places.py`: one design for every restaurant, shop and hotel. `lineup.py` renders them all side by side.
- `kit3.py`, `kit4.py`: walls, roofs, windows, ships, trees, boats. `paint.py`: the ground and water.
- `key.py`: the numbered key. Its positions are the start of the pins for the app.
- `BORDER=x0,y0,x1,y1` renders only that part; `ink.py patch.exr out.png full.exr` lays it over the full picture.
- `layout.py`: every place in the resort, from the sketch board.

1 unit is 1 meter. The ground keeps the sketch's x and y, and anything tall moves up the page by 0.6745 times its height. No real logos are drawn: names come from the pins.
