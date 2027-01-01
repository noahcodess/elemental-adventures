"""Signs for Vallee Reserve: gold letters on black, in an Art Deco face."""
from PIL import Image, ImageDraw, ImageFont
def sign(n,W,H,t,s,bg=(24,27,32),fg=(246,200,92)):
    im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im); g=(226,172,62); d.rectangle((0,0,W-1,H-1),outline=g,width=H//22+2); d.rectangle((H//9,H//9,W-1-H//9,H-1-H//9),outline=g,width=max(2,H//60)) if W>1290 else None; d.text((W/2,H/2),t,font=ImageFont.truetype("tex/limelight.ttf",s),fill=fg,anchor="mm"); im.save(f"tex/{n}.png")
sign("g_main",1700,300,"VALLÉE RESERVE",170); sign("g_range",1300,300,"THE RANGE",190); sign("g_barn",1100,260,"CART BARN",190); sign("g_pro",1000,240,"PRO SHOP",186); sign("g_cart",1200,240,"GOLF CARTS",186); sign("g_half",1280,220,"HALFWAY HOUSE",150); sign("g_snack",1100,240,"SNACK BAR",176); sign("g_dock",1280,220,"VALLÉE LANDING",145)
