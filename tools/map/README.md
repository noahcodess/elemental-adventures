# Resort map
`layout.py` holds the position of every place, taken from Noah's sketch board, and draws a flat layout check.
`harbor.py` is the first finished piece (Elemental Harbor and The Mariner), modeled in Blender: `pip install bpy shapely opencv-python`, then `python3 harbor.py 1900 44 out.png` (width, samples, file).
`kit3.py` has the building, tree, boat and camera tools; `paint.py` paints the ground. The ground keeps the sketch's exact x and y, so map pins can use the same coordinates. Anything tall leans up the page by about 0.67 of its height.
