import sys,json
sys.path.insert(0,'/home/claude/public-domain-gallery/src/tools')
from PIL import Image,ImageDraw,ImageFont
import grid
def sheet(ids,out,W=700,spots=None):
    tiles=[]
    for q in ids:
        grid.grid(q,f'/tmp/_{q}.jpg',spots.get(q) if spots else None,W)
        tiles.append(Image.open(f'/tmp/_{q}.jpg'))
    cols=2;rows=(len(tiles)+1)//2
    S=Image.new('RGB',(cols*W+10,rows*W+10),(40,40,40))
    for i,t in enumerate(tiles):
        S.paste(t,((i%2)*(W+10),(i//2)*(W+10)))
        ImageDraw.Draw(S).text(((i%2)*(W+10)+5,(i//2)*(W+10)+W-20),ids[i],fill=(0,255,0),font=ImageFont.load_default(16))
    S.save(out,quality=80)
if __name__=='__main__':
    sheet(sys.argv[2:],sys.argv[1])
