# ESPN Stadium art

**Outside (new design, Dec 2026):** `posters.py` draws the banners and the field, `site3d.py` builds the hotel and the 50,000-seat stadium as one site and renders either view (`python3 site3d.py hotel out.png 40 1400` or `stadium`), and `fin.py` does the final color. It borrows people, palms and cars from `blend.py` (imported as `blend_final`). Needs `pip install bpy opencv-python pillow`.

**Inside (old design, to be redone):** `scene.js` is the 3D scene, `shoot.js` with `jobs.py` exports it, `blend.py` ray-traces it and `post.py` does the final color. Every inside picture still shows the old stadium.

Pictures go in `images/` as `stad-<scene>.jpg`. `stad-night.jpg` is the stadium, `espn-resort.jpg` is the hotel.
