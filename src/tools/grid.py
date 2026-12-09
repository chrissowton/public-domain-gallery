import sys,json
from PIL import Image,ImageDraw,ImageFont
IMG='/home/claude/public-domain-gallery/library/img/'
def grid(q,out,spots=None,W=760):
    im=Image.open(IMG+q+'.jpg').convert('RGB');w,h=im.size;s=W/max(w,h)*1.0
    if h>w: s=W/h
    im=im.resize((int(w*s),int(h*s)));w,h=im.size;d=ImageDraw.Draw(im)
    f=ImageFont.load_default(16)
    if spots is None:
        for i in range(1,10):
            x=w*i/10;y=h*i/10
            d.line([(x,0),(x,h)],fill=(255,0,255),width=1);d.line([(0,y),(w,y)],fill=(255,0,255),width=1)
            d.text((x+2,2),str(i),fill=(255,255,0),font=f,stroke_width=2,stroke_fill=(0,0,0));d.text((2,y+2),str(i),fill=(255,255,0),font=f,stroke_width=2,stroke_fill=(0,0,0))
    else:
        for j,sp in enumerate(spots):
            x,y,r=sp['x']*w,sp['y']*h,sp['r']*max(w,h)
            d.ellipse([x-r,y-r,x+r,y+r],outline=(255,0,0),width=3)
            d.text((x-5,y-9),str(j),fill=(255,255,0),font=ImageFont.load_default(22),stroke_width=3,stroke_fill=(0,0,0))
    im.save(out,quality=85)
if __name__=='__main__':
    for q in sys.argv[1:]: grid(q,f'/home/claude/nb/v/{q}.jpg')
