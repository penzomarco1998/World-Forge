import sys
from PIL import Image, ImageDraw
from pixel import upscale
def sheet(imgs, names, cols=8, k=6, bg=(139,139,139,255), out='sheet.png'):
    cell=16*k+20
    rows=(len(imgs)+cols-1)//cols
    S=Image.new('RGBA',(cols*cell,rows*cell),bg)
    d=ImageDraw.Draw(S)
    for i,(im,n) in enumerate(zip(imgs,names)):
        x,y=(i%cols)*cell,(i//cols)*cell
        S.alpha_composite(upscale(im,k),(x+10,y+4))
        d.text((x+4,y+16*k+6),n[:18],fill=(20,20,20,255))
    S.save(out)
