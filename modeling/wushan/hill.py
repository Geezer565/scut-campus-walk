"""Bai Bu Ti at Banshan West Road. Survey profile via SCUT Architectural Design Institute.
Topographic apron beyond the four flights is an interpolation, not survey data."""
from math import *
from random import Random
X,Y=-117.39,245.592
a=atan2(6.59,84);C=cos(a);S=sin(a)
def point(t,v,z=0):return (X-C*t+S*v,Y+S*t+C*v,z)
def local(x,y):return (-(x-X)*C+(y-Y)*S,(x-X)*S+(y-Y)*C)
def sat(u):return max(0,min(1,u))
def ease(u):
    u=sat(u);return u*u*(3-2*u)
H=16.70
flights=[(0,6.5,0,3.8,22),(9.6,17.1,3.8,8.10,27),(20.2,27.7,8.1,12.4,27),(30.8,38.3,12.4,H,27)]
def grade(t):
    if t<=0:return 0.
    for a0,b,z,top,n in flights:
        if t<=b:return z+(top-z)*sat((t-a0)/(b-a0))
    return H
def height(x,y):
    if not (-385<x<-116 and 139<y<386):return 0.
    t,v=local(x,y)
    if t<=0:return 0.
    north=H*ease((t+1)/37)
    if v<0:north=max(north,H*ease(t/16.5)*ease((y-151)/46))
    side=abs(v)
    if side<19:
        base=grade(t)
        top=max(base, north, min(H,base+4.82*sin(pi*sat(t/38.3))**.7))
        q=base+(top-base)*sat((side-2.83)/6.75)
        if side>11:q+=(north-q)*ease((side-11)/8)
    else:q=north
    return q*ease((x+385)/90)*ease((y-148)/51)*ease((385-y)/68)
def clear(x,y):
    t,v=local(x,y)
    return not(-4.5<t<45 and abs(v)<7.6 or 38<t<89 and abs(v)<4.45 or -266<x<-185 and 223<y<316 or -26<t<0 and abs(v)<6.3)
def build(g):
    from bisect import bisect
    grass=g.mat('grass · 西坡草坪','#678044')
    hedge=g.mat('地被 · 护坡','#547338')
    stone=g.mat('百步梯 · 浅米花岗砖','#c3b59d')
    stair=g.mat('百步梯 · 暖灰石阶','#9e968a')
    sides=g.mat('边坡 · 浅色预制梁','#c6c0ad')
    coping=g.mat('石缘压顶','#c8bfae')
    dark=g.mat('石芯与排水格栅','#424c49',.52,.32)
    iron=g.mat('墨蓝喷涂钢','#293e49',.39,.52)
    foot=g.mat('路灯旧石座','#a18367')
    lamp=g.mat('暖光灯环','#fff4ce',.22,.1,.94)
    strip=g.mat('灯带 · 米色','#f7c88b',.36,.12,.41)
    b=g.box; rod=g.cyl; rng=Random(1454)
    def block(t,v,h,l,w,d,m):b(point(t,v,h),(l,w,d),m,(0,0,-a))
    def pipe(t,u,v,z,z1,r,m,n=7):rod(point(t,v,z),point(u,v,z1),r,m,n)
    def post(t,v,z,h,r,m,n=8):rod(point(t,v,z),point(t,v,z+h),r,m,n)
    # Landscape mesh delineates the cut and the plateau. Grid lines are denser at the stairs.
    ts=sorted(set([-3,-1,0,6.5,9.6,17.1,20.2,27.7,30.8,38.3]+[j*.5 for j in range(85)]+list(range(43,289,2))))
    vs=sorted(set([j*.5 for j in range(-40,41)]+[2.83,-2.83]+list(range(-140,-20,2))+list(range(21,147,2))))
    verts=[];faces=[];N=len(vs)
    for i,t in enumerate(ts):
        for j,v in enumerate(vs):
            x,y,_=point(t,v)
            h=height(x,y)
            verts.append((x,y,h-.051 if h>0 else -.11))
            if i and j:
                k=i*N+j
                faces.extend([(k-N-1,k-N,k),(k-N-1,k,k-1)])
    g.mesh(verts,faces,grass)
    # Two lanes, interleaved granite steps with ribbed front lips. Three 3.1 m landings.
    for f,(t0,t1,z0,z1,n) in enumerate(flights):
        dz=(z1-z0)/n;depth=(t1-t0)/n
        for i in range(n):
            t=t0+(i+.5)*depth;z=z0+(i+1)*dz
            for s in (-1,1):
                block(t,1.225*s,z-.164,depth+.002,2.222,.328,stair)
                block(t-depth/2+.028,1.225*s,z-.003,.053,2.215,.012,coping)
                for u in (.067,.087):block(t-depth/2+u,1.225*s,z+.001,.008,2.209,.003,dark)
            block(t,0,z-.082,depth+.007,.238,.274,sides)
        for v in (-2.31,0,2.31):
            for off,r in ((.58,.024),(.973,.039)):
                pipe(t0,t1,v,z0+off,z1+off,r,iron,10)
            for j in range(7):
                t=t0+(t1-t0)*j/6;z=z0+(z1-z0)*j/6
                post(t,v,z-.04,1.029,.032,iron)
                post(t,v,z+.108,.054,.056,dark)
        for s in (-1,1):
            for v,r,ma in [(2.48,.092,coping),(2.66,.043,dark),(2.727,.022,strip)]:
                pipe(t0,t1,s*v,z0+.127,z1+.127,r,ma,8)
            for j in range(16):
                u=t0+(t1-t0)*(j+.5)/16
                z=z0+(z1-z0)*(j+.5)/16
                b(point(u,2.475*s,z-.016),((t1-t0)/16/cos(atan((z1-z0)/(t1-t0)))+.015,.352,.275),sides,(0,atan((z1-z0)/(t1-t0)),-a))
        if f==3:continue
        block(t1+1.55,0,z1-.115,3.116,5.64,.23,stone)
        for s in (-1,1):
            for off,r in ((.58,.024),(.973,.039)):pipe(t1,t1+3.1,s*2.31,z1+off,z1+off,r,iron,10)
            post(t1+1.55,s*2.31,z1,.983,.033,iron)
        for j in range(36):block(t1+2.99,(j-17.5)*.127,z1+.008,.132,.091,.016,dark)
    # Lamp bases and five pairs of annular path lights.
    for k,t in enumerate((-.39,8.05,18.65,29.25,38.72)):
        z=grade(t)
        for s in (-1,1):
            v=s*2.631
            post(t,v,z-.16,3.72,.061,iron,10)
            post(t,v,z-.15,.55,.125,dark,10)
            post(t,v,z+3.39,.161,.109,iron,10)
            for j in range(24):
                def rr(i,h):
                    u=tau*i/24
                    return point(t+.422*cos(u),v+.422*sin(u),z+h)
                for h,r,m in ((3.728,.039,iron),(3.689,.033,lamp)):
                    rod(rr(j,h),rr(j+1,h),r,m,6)
                if j%8==0:rod(point(t,v,z+3.438),rr(j,3.718),.022,iron,6)
        if k in (0,4) or k%2==1:
            for z0,w,h,m in [(0,.58,.11,foot),(.11,.474,.66,foot),(.77,.517,.089,foot),(.86,.384,.094,stone),(.954,.279,.052,foot)]:
                block(t,0,z+z0+.5*h,w,w,h,m)
    block(-1.42,0,-.068,2.94,6.45,.122,stone)
    block(60,0,H-.095,43.55,5.668,.196,stone)
    for r in range(13):block(-6.52,-3.79+.63*r,-.0005,4.53,.345,.009,g.mat('百步梯 · 斑马线','#e8e4d9'))
    # Triangulated vegetated retaining slopes, following the site profile.
    leaves=[g.mat('地被 · 细叶'+str(k),s) for k,s in enumerate(('#496832','#648539','#879e49','#426338','#6f963a'))]
    fern=Random(603)
    tips=[g.mat('护坡叶片 · '+str(k),s) for k,s in enumerate(('#42632c','#517832','#63872b','#72973b','#839d3b','#537336','#688032'))]
    for s in (-1,1):
        def bank(t,v,offset=0):
            x,y,_=point(t,s*v)
            return x,y,height(x,y)+offset
        T=[-.02,3.3,6.5,9.6,13.45,17.1,20.2,23.9,27.7,30.8,34.3,38.3]
        for i in range(len(T)-1):
            for j in (0,1):
                bounds=(2.86,6.3,10.4)
                x0,x1=T[i:i+2];y0,y1=bounds[j:j+2]
                for u0,v0,u1,v1 in [(x0,y0,x1,y0),(x0,y0,x0,y1),(x0,y1,x1,y0) if (i+j)%2 else (x0,y0,x1,y1)]:
                    n=10
                    coords=[bank(u0+(u1-u0)*k/n,v0+(v1-v0)*k/n,.066) for k in range(n+1)]
                    for A,B in zip(coords,coords[1:]):rod(A,B,.103,sides,6)
                for k in range(182):
                    t=rng.uniform(x0,x1);v=rng.uniform(y0+.1,y1-.1)
                    d=(t-x0)/(x1-x0);l=(v-y0)/(y1-y0)
                    if min(d,1-d)<.047 or abs((1-d if (i+j)%2 else d)-l)<.056:continue
                    h=rng.uniform(.126,.283)
                    # Real blades with centre ribs replace repeated faceted clumps.
                    pigment=rng.choice(leaves)
                    px,py,pz=bank(t,v,-.006)
                    rotation=fern.random()*tau
                    for u in range(7):
                        alpha=rotation+u*2.39996
                        span=h*fern.uniform(.52,1.51)
                        dx,dy=span*cos(alpha),span*sin(alpha)
                        width=fern.uniform(.127,.31)
                        z=fern.uniform(.63,1.12)*h
                        tip=height(px+dx,py+dy)+fern.uniform(.12,.82)*h
                        mid=max(pz+z,.5*(pz+tip)+.06)
                        half=(px+dx*.48,py+dy*.48,mid+.036)
                        left=(px+dx*.52-dy*width,py+dy*.52+dx*width,mid)
                        right=(px+dx*.52+dy*width,py+dy*.52-dx*width,mid)
                        g.mesh([(px,py,pz),right,half,left,(px+dx,py+dy,tip)],
                               [(0,1,2),(0,2,3),(2,1,4),(3,2,4)],fern.choice(tips) if u else pigment)
        for t in (1.38,5.4,10.2,16.7,22.1,26.4,31.1,36.6,42.8,49.1,57.2,68.4,81):
            v=rng.uniform(8.4,10.6) if t<=39 else rng.uniform(5.,7.1)
            x,y,_=point(t,v*s)
            g.tree(x,y,0,rng.uniform(8.3,13.2),'tree')
            if t<39:
                for d in (-1,1):rod(bank(t+d*.82,v-.46,.06),bank(t,v,1.93),.039,iron,5)
