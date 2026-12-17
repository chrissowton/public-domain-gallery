import cv2,numpy as np,json,glob,os,sys
from PIL import Image
res={}
for f in sorted(glob.glob('library/cut/CMA*.webp')):
    i=os.path.basename(f)[:-5]
    ph=Image.open(f'library/img/{i}.jpg').convert('RGB');W0,H0=ph.size
    sc=320/W0;ph=ph.resize((320,max(1,round(H0*sc))));P=np.asarray(ph).astype(np.float32)
    c=Image.open(f).convert('RGBA');C=np.asarray(c).astype(np.float32);car=c.width/c.height
    best=(1e9,None)
    for w in range(30,321,2):
        h=round(w/car)
        if h>P.shape[0] or w>P.shape[1]: continue
        t=cv2.resize(C[:,:,:3],(w,h),interpolation=cv2.INTER_AREA);m=cv2.resize(C[:,:,3],(w,h),interpolation=cv2.INTER_AREA)
        m=(m>200).astype(np.float32)
        if m.sum()<50: continue
        r=cv2.matchTemplate(P,t,cv2.TM_SQDIFF_NORMED,mask=np.dstack([m]*3))
        r=np.nan_to_num(r,nan=9,posinf=9)
        mn,_,loc,_=cv2.minMaxLoc(r)
        if mn<best[0]: best=(mn,(loc[0],loc[1],w,h))
    x,y,w,h=best[1]
    res[i]=[round(x/P.shape[1],4),round(y/P.shape[0],4),round((x+w)/P.shape[1],4),round((y+h)/P.shape[0],4)]
    if best[0]>0.03: print('weak match',i,round(best[0],4),flush=True)
# usage: python3 scripts/sculpture/cutbox.py  (from the repo root)
# Finds where each cut-out sits in its source photograph (cb = [x0,y0,x1,y1] as fractions) so that hotspot
# positions, which are fractions of the whole photograph, can be mapped onto the cut-out statue in the 3D gallery.
L=json.load(open('app/library.json'))
for p in L['paintings']:
    if p['id'] in res: p['cb']=res[p['id']]
json.dump(L,open('app/library.json','w'),separators=(',',':'),ensure_ascii=False)
