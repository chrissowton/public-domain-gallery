import json
from PIL import Image,ImageDraw,ImageFont
IMG='/home/claude/public-domain-gallery/library/img/'
def one(q,W,H,spots=None):
    im=Image.open(IMG+q+'.jpg').convert('RGB');w,h=im.size;s=min(W/w,H/h);im=im.resize((int(w*s),int(h*s)));w,h=im.size;d=ImageDraw.Draw(im);f=ImageFont.load_default(14)
    if spots is None:
        for i in range(1,10):
            x=w*i/10;y=h*i/10
            d.line([(x,0),(x,h)],fill=(255,0,255),width=1);d.line([(0,y),(w,y)],fill=(255,0,255),width=1)
            d.text((x+2,2),str(i),fill=(255,255,0),font=f,stroke_width=2,stroke_fill=(0,0,0));d.text((2,y+2),str(i),fill=(255,255,0),font=f,stroke_width=2,stroke_fill=(0,0,0))
    else:
        for j,sp in enumerate(spots):
            x,y,r=sp['x']*w,sp['y']*h,sp['r']*max(w,h);d.ellipse([x-r,y-r,x+r,y+r],outline=(255,0,0),width=3);d.text((x-5,y-9),str(j),fill=(255,255,0),font=ImageFont.load_default(20),stroke_width=3,stroke_fill=(0,0,0))
    return im
def sheet(ids,out,spots=None):
    W,H=640,500;S=Image.new('RGB',(W*2,H*2),(30,30,30));d=ImageDraw.Draw(S)
    for k,q in enumerate(ids):
        im=one(q,W-6,H-26,(spots or {}).get(q) if spots else None);x,y=(k%2)*W,(k//2)*H
        S.paste(im,(x+3,y+22));d.text((x+4,y+3),q,fill=(255,255,255),font=ImageFont.load_default(16))
    S.save(out,quality=82)
