# ESPN Stadium and Sports Resort renderings

`posters.py` and `screens.py` draw the banners, scoreboards and courts. `site4d.py` builds the hotel and the stadium as one site, `around.py` adds the fan zone, lawns, parking and nearby resorts for the stadium picture, and `fin2.py` (stadium) or `fin.py` (hotel) does the final color. For the stadium, `fin2.py` also paints the sunset sky and fades the far distance into haze. `rng_hotel.json` keeps every window, palm and person in the hotel picture in the same place between renders. People, palms, trees and cars come from `blend.py`, imported as `blend_final`. Needs `pip install bpy opencv-python pillow OpenEXR`.

    python3 site4d.py stadium out.png 32 1700    # about 10 minutes on two cores
    python3 site4d.py hotel out.png 40 1400      # simple lighting, about 4 minutes

Set `BOX=x0,y0,x1,y1` (0 to 1, from the top left) to render just one part of the picture. `images/stad-night.jpg` is the stadium and `images/espn-resort.jpg` is the hotel. Events use 2D graphics instead (`tools/graphics.mjs`).
