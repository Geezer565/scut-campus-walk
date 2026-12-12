from math import *
from random import Random
def add(g,poly,h,f,name,num):
    dorm='宿舍' in name
    major=num==567864928
    if h<7:return
    rr=Random(num); b=g.box; m=g.mat
    lime=m('走廊 · 白水泥','#e1daca')
    pale=m('遮阳板 · 砂岩','#c7b596')
    metal=m('天台 · 灰银','#8a948e',.4,.4)
    shade=m('阴影 · 棕灰','#645a50')
    grill=m('格栅 · 暗绿','#32413f')
    window=m('天窗 · 玻璃','#486569',.2,.34)
    clay=m('阳台 · 红砖','#a96049')
    row=rr.choice([lime,pale,clay,pale])
    linen=[m('晾衣 · '+k,k) for k in ('#6a929c','#896661','#e3e1cb','#516374','#c7c3b2')]
    spans=[]
    for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1]):
        L=hypot(u-x,v-y)
        if L>=9:spans.append((L,x,y,atan2(v-y,u-x)))
    if not spans:return
    spans.sort(reverse=True)
    def within(x,y):
        return sum(1 for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]) if (b>y)!=(d>y) and x<a+(y-b)*(c-a)/(d-b))%2
    for idx,(L,x,y,a) in enumerate(spans):
        ca,sa=cos(a),sin(a)
        def pt(u,v,z):return (x+u*ca+v*sa,y+u*sa-v*ca,z)
        def box(u,v,z,l,w,t,mat):b(pt(u,v,z),(l,w,t),mat,rot=(0,0,a))
        def sheet(u,v,z,w,t,mat):
            g.face([pt(u+dx*w/2,v,z+dz*t/2) for dx,dz in [(-1,-1),(1,-1),(1,1),(-1,1)]],mat)
        n=max(1,round(L/3.36));w=L/n
        if major:
            for i in range(n):
                box(i*w,.247,h/2,.29,.66,h+.61,lime)
                for j in range(f):
                    for s in (-.18,.18):box((i+.5+s)*w,.248,3.6*j+1.94,.121,.396,2.29,pale)
                if idx in (0,1) and i%4==2:box(i*w,.26,h/2,.68,.81,h+1.38,clay)
            for j in range(f+1):
                box(L*.5,.24,j*3.6+.074,L+.07,1.13,.291,lime)
                box(L*.5,.84,j*3.6+.314,L,.183,.263,pale)
            if L>34:
                box(L*.5,2.05,3.41,13.4,4.2,.33,pale)
                for s in (-5.71,5.71):box(L*.5+s,3.72,1.65,.48,.5,3.38,lime)
                for j in range(3):box(L*.5,4.52-.32*j,.075+j*.07,13,.49,.16+j*.14,pale)
        if dorm and L>=19 and idx<3:
            for j in range(1,f):
                z=j*3.6
                box(L*.5,.599,z,L,1.32,.205,pale)
                box(L*.5,1.19,z+.334,L,.15,.54,row)
                box(L*.5,1.19,z+1.14,L,.102,.128,metal)
                box(L*.5,1.19,z+.85,L,.069,.077,lime)
                for i in range(n):
                    t=w*(i+.5)
                    if i%2==0:box(w*i,1.19,z+.835,.118,.12,.69,grill)
                    if rr.random()<.31:
                        sheet(t,.89,z+2.43,w*.79,.048,metal)
                        for k in (-1,1):sheet(t+k*.527,.91,z+2.08,.74,rr.uniform(.67,.95),rr.choice(linen))
                    if i%4==1:
                        box(t+.28*w,.32,z+2.78,.88,.516,.62,lime)
                        sheet(t+.28*w,.59,z+2.78,.66,.425,grill)
            for i in range(0,n+1,2):
                box(w*i,.56,h*.5+1.8,.19,1.36,h-3.6,lime)
            box(L*.5,.62,h,L+.14,1.37,.239,row)
        if idx>=2 or L<18:continue
        def valid(cx,cy,sx,sy):
            return all(within(*pt(cx+k*sx,cy+j*sy,0)[:2]) for j in (-1,0,1) for k in (-1,0,1))
        start=rr.uniform(.17,.32)*L
        if idx==0 and valid(start,-4,4,3):
            box(start,-4,h+1.36,6.58,4.83,2.72,row)
            box(start,-4,h+2.89,7.23,5.6,.31,lime)
            box(start,-1.55,h+1.11,1.38,.137,2.22,grill)
            for j in range(3):box(start+1.38,-1.539,h+1.35+.31*j,1.09,.19,.143,metal)
        if (idx==0 or major) and valid(.65*L,-4.27,4,2.4):
            center=.65*L
            box(center,-4.27,h+.12,7.52,4.81,.24,shade)
            for i in range(rr.choice([2,3,4])):
                u=center-2.65+1.795*i
                box(u,-4.27,h+.91,1.5,2.75,1.34,metal)
                for j in (-.631,.631):
                    g.cyl(pt(u,-4.27+j,h+1.58),pt(u,-4.27+j,h+1.68),.499,grill,10)
                box(u,-4.27,h+1.597,1.5,.116,.115,lime)
            for j in (-6.32,-2.27):
                box(center,j,h+.47,7.32,.166,.19,lime)
                for k in (-3,0,3):box(center+k,j,h+.202,.278,.38,.4,metal)
        for u in (L*.43,L*.88):
            if L>=28 and valid(u,-2.16,1.09,1.1):
                box(u,-2.16,h+.632,1.48,1.41,1.26,metal)
                box(u,-2.16,h+1.15,1.51,1.44,.225,grill)
                box(u,-2.16,h+1.33,1.79,1.63,.19,lime)
    if major:
        a=-.088
        for x,y,k in [(-388,1878,4),(-433,1882,5),(-434,1904,5)]:
            b((x,y,h+.365),(k*5.35+1.24,13,.73),shade,rot=(0,0,a))
            for i in range(k):
                t=x+5.35*(i-(k-1)*.5)
                b((t,y+(t-x)*a,h+.994),(4.84,11.64,.56),pale,rot=(0,0,a))
                b((t,y+(t-x)*a,h+1.31),(4.58,11.33,.11),window,rot=(0,0,a))
                for j in range(-3,4):
                    b((t-a*1.79*j,y+(t-x)*a+1.79*j,h+1.398),(4.84,.168,.2),lime,rot=(0,0,a))

        for x,y,l,d in [(-434,1893,34,1.45),(-409.6,1882.25,1.54,43),(-389,1866,32,1.58),(-434,1869,26,1.47),(-439,1853,1.38,24)]:
            b((x,y,h+.043),(l,d,.085),pale,rot=(0,0,a))
            for t in (-1,1):
                dx=(d*.46 if d<l else 0)
                dy=(l*.46 if d>l else 0)
                b((x+t*(dy-dx*sin(a)),y+t*(dx+dy*sin(a)),h+.095),(l if l>d else .084,d if l<d else .084,.061),metal,rot=(0,0,a))
        for j in (-1,1):
            b((-429,1851+j*4.2,h+.34),(3.54,3.54,.68),pale)
            g.cyl((-429,1851+j*4.2,h+.68),(-429,1851+j*4.2,h+1.84),1.48,metal,20,1.35)
            g.cyl((-429,1851+j*4.2,h+1.84),(-429,1851+j*4.2,h+1.9),1.19,grill,20)
