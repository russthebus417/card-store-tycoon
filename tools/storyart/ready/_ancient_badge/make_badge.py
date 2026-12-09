import math, numpy as np
from PIL import Image
OUT=(42,28,20)
def make(N, turns=1.75, crack=True):
    S=N*8  # supersample for shape then threshold to pixels
    c=(N-1)/2; R=N/2-1.2
    img=np.zeros((N,N,4),np.uint8)
    b=math.log(R/ (R*0.12))/(turns*2*math.pi)  # growth
    pal={'dark':(104,78,56),'mid':(196,172,134),'lite':(234,218,184),'bone':(252,244,222),'shade':(150,124,92)}
    for y in range(N):
        for x in range(N):
            dx,dy=x-c,y-c; r=math.hypot(dx,dy)
            if r>R+0.5: continue
            th=math.atan2(dy,dx)
            if r<0.8: ph=0
            else: ph=((math.log(max(r,0.5)/(R*0.12))/b) - th)/(2*math.pi)
            f=ph-math.floor(ph)
            # light from top-left
            lit=(-dx-dy)/(R*1.4)
            rib=(int((th+math.pi)/(2*math.pi)*(14 if N<20 else 18)+f*3)%2)==0
            if f<0.20: col=pal['dark']
            elif f<0.32: col=pal['shade']
            elif f<0.70: col=(pal['lite'] if rib else pal['mid'])
            else: col=(pal['bone'] if rib else pal['lite'])
            if lit<-0.35 and f>=0.32: col=pal['shade'] if rib else pal['mid']
            if lit>0.45 and f>0.7: col=pal['bone']
            img[y,x]=(*col,255)
    # centre nub
    ci=int(round(c)); 
    # outline
    a=img[...,3]>0
    o=np.zeros_like(a)
    for yy in range(N):
        for xx in range(N):
            if a[yy,xx]: continue
            for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
                y2,x2=yy+dy,xx+dx
                if 0<=y2<N and 0<=x2<N and a[y2,x2]: o[yy,xx]=True
    # inner ring outline on boundary pixels = darken edge pixels bottom-right for volume
    for yy in range(N):
        for xx in range(N):
            if a[yy,xx]:
                dx,dy=xx-c,yy-c
                if math.hypot(dx,dy)>R-0.6 and (dx+dy)>0: img[yy,xx]=(*pal['shade'],255)
    img[o]=(*OUT,255)
    if crack:
        # glowing teal crack from bottom-right rim toward the centre, zigzag
        pts=[]
        n=N
        path=[(0.88,0.80),(0.78,0.74),(0.70,0.62),(0.60,0.58)]
        glow=(52,128,140); core=(190,255,248); mid=(104,226,222)
        def put(px,py,col):
            px=int(round(px*(N-1))); py=int(round(py*(N-1)))
            if 0<=px<N and 0<=py<N and img[py,px,3]>0: img[py,px]=(*col,255)
        # draw line segments
        for (x0,y0),(x1,y1) in zip(path,path[1:]):
            steps=max(2,int(max(abs(x1-x0),abs(y1-y0))*N*1.5))
            for i in range(steps+1):
                t=i/steps; px=x0+(x1-x0)*t; py=y0+(y1-y0)*t
                for ddx,ddy in((1,0),(0,1)):
                    gx=int(round(px*(N-1)))+ddx; gy=int(round(py*(N-1)))+ddy
                    if 0<=gx<N and 0<=gy<N and img[gy,gx,3]>0 and tuple(img[gy,gx,:3])!=core and tuple(img[gy,gx,:3])!=mid: img[gy,gx]=(*glow,255)
        for (x0,y0),(x1,y1) in zip(path,path[1:]):
            steps=max(2,int(max(abs(x1-x0),abs(y1-y0))*N*1.5))
            for i in range(steps+1):
                t=i/steps; put(x0+(x1-x0)*t,y0+(y1-y0)*t,mid)
        for p in path[1:4]: put(p[0],p[1],core)
    return Image.fromarray(img,'RGBA')
def crack(N=32):
    im=Image.new('RGBA',(N,N),(0,0,0,0)); px=im.load()
    OUTL=(42,28,20,255); GL=(52,128,140,255); MID=(104,226,222,255); CORE=(190,255,248,255)
    path=[(0,0),(1,1),(2,1),(3,2),(4,3),(5,3),(6,4),(6,5),(7,6),(8,6),(9,7),(10,8),(10,9),(11,10),(12,10)]
    branch=[(4,3),(4,4),(3,5),(3,6),(2,7)]
    branch2=[(8,6),(9,5),(10,5),(11,4),(12,4)]
    for x,y in path+branch+branch2:
        for dx,dy in((1,0),(0,1),(-1,0),(0,-1),(1,1)):
            X,Y=x+dx,y+dy
            if 0<=X<N and 0<=Y<N and px[X,Y][3]==0: px[X,Y]=OUTL
    for p in path+branch+branch2: px[p]=GL
    for p in path[2:-1]+branch[1:3]: px[p]=MID
    for p in path[4:11:2]: px[p]=CORE
    return im
if __name__=='__main__':
    for N in (16,24,32): make(N).save(f'ancient-badge-{N}.png')
    c=crack(); c.save('ancient-crack-tl.png'); c.transpose(Image.ROTATE_180).save('ancient-crack-br.png')
