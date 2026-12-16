import sys, json
from PIL import Image
import numpy as np
sys.path.insert(0,'.')
from pieces import A, PAL
N=32; F=8
def hx(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def sprite(t,v,c):
    im=np.array(Image.open(f'hi/{t}_{v}_{c}.png').convert('RGBA')).astype(float)
    pal={k:hx(x) for k,x in PAL[c].items()}
    names=list(pal); cols=np.stack([pal[k] for k in names])
    grid=[[None]*N for _ in range(N)]
    for y in range(N):
        for x in range(N):
            blk=im[y*F:(y+1)*F, x*F:(x+1)*F].reshape(-1,4)
            op=blk[blk[:,3]>128]
            if len(op) < F*F*0.38: continue
            d=((op[:,None,:3]-cols[None])**2).sum(2); idx=d.argmin(1)
            cnt=np.bincount(idx,minlength=len(names))/len(op)
            pick=cnt.argmax()
            if cnt[names.index('eye')]>=0.12: pick=names.index('eye')
            elif cnt[names.index('line')]>=0.34 and names[pick]!='line': pick=names.index('line')
            elif cnt[names.index('trim')]>=0.3: pick=names.index('trim')
            grid[y][x]=names[pick]
    out=np.zeros((N,N,4))
    solid=lambda yy,xx: 0<=yy<N and 0<=xx<N and grid[yy][xx] is not None
    edge=lambda yy,xx: (not solid(yy,xx)) or grid[yy][xx]=='line'
    for y in range(N):
        for x in range(N):
            k=grid[y][x]
            if k is None: continue
            col=pal[k].copy()
            if k not in ('line','eye','dark'):
                lum=1.0
                hi_=edge(y-1,x) or edge(y,x-1); lo=edge(y+1,x) or edge(y,x+1)
                if hi_ and not lo: lum=1.32
                elif lo and not hi_: lum=0.72
                lum+=0.14-0.28*(y/N)
                # second ring of shadow on the lower right for depth
                if not lo and (edge(y+2,x) or edge(y,x+2)) and not hi_: lum-=0.12
                col=np.clip(col+(lum-1)*120,0,255)
            elif k=='eye':
                col=np.clip(col*1.0+25,0,255)
            out[y,x,:3]=col; out[y,x,3]=255
    # outline around the whole sprite
    ol=hx('#1a0f08') if c=='w' else hx('#000000')
    o2=out.copy()
    for y in range(N):
        for x in range(N):
            if grid[y][x] is None and any(solid(y+dy,x+dx) for dy,dx in ((1,0),(-1,0),(0,1),(0,-1))):
                o2[y,x,:3]=ol; o2[y,x,3]=255
    # soft drop shadow under the base
    for y in range(N):
        for x in range(N):
            if o2[y,x,3]==0 and y>=28 and y<=30 and 6<=x<=25:
                o2[y,x,:3]=0; o2[y,x,3]=70 if y==30 else 95
    return o2.astype(np.uint8)
def to_svg_rects(arr):
    runs=[]
    for y in range(N):
        x=0
        while x<N:
            if arr[y,x,3]==0: x+=1; continue
            r,g,b,a=arr[y,x]; x0=x
            while x<N and tuple(arr[y,x])==(r,g,b,a): x+=1
            fill='#%02x%02x%02x'%(r,g,b)
            op='' if a==255 else ' fill-opacity="%.2f"'%(a/255)
            runs.append(f'<rect x="{x0}" y="{y}" width="{x-x0}" height="1" fill="{fill}"{op}/>')
    return ''.join(runs)
if __name__=='__main__':
    res={}; prev=[]
    for t in A:
        res[t]={}
        for v in ('front','back'):
            res[t][v]={}
            for c in ('w','b'):
                arr=sprite(t,v,c); res[t][v][c]=to_svg_rects(arr)
                Image.fromarray(arr).resize((N*6,N*6),Image.NEAREST).save(f'px_{t}_{v}_{c}.png')
    json.dump(res,open('pixel_art.json','w'))
    print(sum(len(res[t][v][c]) for t in res for v in res[t] for c in res[t][v])//1024,'KB')
