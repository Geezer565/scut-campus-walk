"""Wushan campus. Layout coordinates © OpenStreetMap contributors, ODbL 1.0."""
from math import sin,cos,pi,hypot,atan2,ceil,floor
from pathlib import Path
import json
from random import Random

def build(g):
    data = json.loads(Path(__file__).with_name('layout.json').read_text(encoding='utf-8'))
    rng=Random(1934)
    M=g.mat
    grass=M('grass · 五山','#758443')
    road=M('沥青 · 湖滨路','#565755',.86)
    path=M('水磨石路面','#BDB3A1')
    slate=M('嵌缝板岩','#6F6F6A')
    granite=M('花岗石压顶','#B7AFA5')
    curb=M('湖岸石砌面','#766E60')
    lime=M('白水刷石','#DDD6C2')
    dark=M('阴影 · 廊底','#272F2D')
    water=M('water · 湖面','#335D50',.15,.16)
    track=M('塑胶跑道','#B96348')
    turf=M('足球草坪','#527D52')
    court=M('球场','#588780')
    white=M('白漆','#E8E6DC')
    tile=M('青绿釉瓦','#32645A',.38)
    edge=M('青色瓦当','#3C7163',.4)
    wood=M('漆木','#643B2C')
    ochre=M('琉璃尖顶','#D4C498',.35,.11)
    brass=M('石质瓦脊','#897B57',.45,.16)
    finial=M('石质顶饰','#D3CDB7',.38,.22)
    cap=M('石栏罩面','#C5C2B4',.64)
    glaze=[M('石质屋瓦'+str(j),c,.32,.11) for j,c in enumerate(('#C7BA92','#CFC29A','#C2B488','#D1C59E','#CFC096'))]
    leaves=M('亭檐瓦当','#596448',.41,.13)
    tileseam=M('瓦口阴影','#305E53')
    lattice=M('湖中亭石花窗','#466356')
    underside=M('湖中亭檐下石米','#CEC5AE')
    iron=M('铁艺','#243735',.37,.5)
    red=M('岭南红砖','#B66849')
    red2=M('褐红面砖','#9A4D36')
    sand=M('橙红面砖','#CE835A')
    stone=M('石米外墙','#D8D6CA')
    cream=M('米色外墙','#BDAF9C')
    beige=M('粉质外墙','#C8B49C')
    roof=M('隔热层','#92948B')
    frames=M('铝窗框','#AEB7B1',.48,.45)
    glass=[M('窗玻璃·校园'+str(i),v,.19,.55) for i,v in enumerate(['#24383C','#344D53','#445D64','#566D6C','#404E52','#405556','#354B50'])]
    lamps=M('灯罩','#F2EDD8',.36,.2,.28)
    b=g.box
    def area(poly):
        return sum(x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1]))
    def ccw(poly):
        return poly if area(poly)>0 else poly[::-1]
    def flat(poly,z,m):
        g.face([(x,y,z) for x,y in ccw(poly)],m)
    def shell(poly,z0,z1,m,cap):
        poly=ccw(poly)
        N=len(poly)
        g.mesh([(x,y,z) for z in (z0,z1) for x,y in poly],[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)],m)
        flat(poly,z1,cap)
    def line(A,B,w,h,z,m):
        x,y=A;u,v=B
        b(((x+u)/2,(y+v)/2,z),(hypot(u-x,v-y)+.014,w,h),m,rot=(0,0,atan2(v-y,u-x)))
    def segments(poly):
        return zip(poly,poly[1:]+poly[:1])
    def tree(x,y,h=12,k='tree',z=-.045):
        g.tree(x,y,z,h=h,kind=k)
    def lamp(x,y,h=5.6):
        g.cyl((x,y,0),(x,y,h),.068,iron,8,r2=.043)
        g.cyl((x,y,.01),(x,y,.47),.14,slate,8,r2=.09)
        g.cyl((x,y,h),(x,y,h+.32),.075,lamps,8,r2=.205)
        g.cyl((x,y,h+.32),(x,y,h+.48),.255,iron,8,r2=.06)
    def hip(x,y,z,w,d,rise,rot=0,detail=False):
        # Four sweeping roof planes and paired ridge caps.
        if d>w:w,d,rot=d,w,rot+pi/2
        a,b0=w/2,d/2
        def P(u,v,h):
            return x+u*cos(rot)-v*sin(rot),y+u*sin(rot)+v*cos(rot),z+h
        def V(side,t,q):
            u=(a-b0*t)*q;v=(1-t)*b0
            return P(side*u,side*v,rise*(.66*t+.34*t*t)+abs(q)**6*.36*(1-t)**3)
        N=12 if detail else 6
        for side in (-1,1):
            for j in range(N):
                q=2*j/N-1;v=q+2/N
                for lo,hi in ((0,.33),(.33,1)):
                    g.face([V(side,lo,v),V(side,lo,q),V(side,hi,q),V(side,hi,v)],tile)
                g.cyl(V(side,0,q),V(side,0,v),.128,edge,6)
            if y<740:
                # Individual courses follow the eaves even when the roof is oblique.
                nr=round(w/.315)
                for j in range(1,nr):
                    q=2*j/nr-1
                    def rib(t,lift):
                        px,py,pz=V(side,t,q)
                        return px,py,pz+lift
                    for lo,hi in ((0,.33),(.33,1)):
                        A=rib(lo,.041);B=rib(hi,.041)
                        E=(.064*cos(rot),.064*sin(rot),0)
                        for sign,mat in ((1,edge),(-1,tileseam)):
                            g.face([A,B,(B[0]+sign*E[0],B[1]+sign*E[1],B[2]-.046),
                                    (A[0]+sign*E[0],A[1]+sign*E[1],A[2]-.046)],mat)
            for j,(t,u) in enumerate(((0,.33),(.33,1))):
                A=V(side,t,1);B=V(-side,t,-1);C=V(-side,u,-1);D=V(side,u,1)
                g.face([B,A,D,C] if j==0 else [B,A,D],tile)
                g.cyl(A,D,.15,edge,6);g.cyl(B,C,.15,edge,6)
            g.cyl(P(side*(a-b0),0,rise),P(side*(a-b0+.42),0,rise+.48),.16,edge,6)
        g.cyl(P(-a+b0-.1,0,rise),P(a-b0+.1,0,rise),.21,edge,8)
        b((x,y,z-.12),(w-.16,d-.16,.26),wood,rot=(0,0,rot))
    # Grid index for canopy exclusion along the roads, shore and buildings.
    grid={}
    def block(x1,y1,x2,y2,check):
        for i in range(floor(x1/20),floor(x2/20)+1):
            for j in range(floor(y1/20),floor(y2/20)+1):
                grid.setdefault((i,j),[]).append(check)
    def reserve(poly,pad=0,exact=False):
        xx,yy=zip(*poly);a=min(xx)-pad;c=max(xx)+pad;d=min(yy)-pad;e=max(yy)+pad
        def check(x,y):
            if not (a<x<c and d<y<e):return False
            if not exact:return True
            return sum(1 for (x0,y0),(x1,y1) in segments(poly) if (y0>y)!=(y1>y) and x0+(x1-x0)*(y-y0)/(y1-y0)>x)%2
        block(a,d,c,e,check)
    def reserve_line(A,B,w):
        x,y=A;dx=B[0]-x;dy=B[1]-y;dd=dx*dx+dy*dy or 1
        def check(a,b):
            u=a-x;v=b-y
            t=max(0,min(1,(u*dx+v*dy)/dd))
            return (u-dx*t)**2+(v-dy*t)**2<w*w
        block(min(x,B[0])-w,min(y,B[1])-w,max(x,B[0])+w,max(y,B[1])+w,check)
    def clear(x,y):
        return all(not f(x,y) for f in grid.get((floor(x/20),floor(y/20)),()))
    flat([(-4000,-3300),(4000,-3300),(4000,4300),(-4000,4300)],-.05,grass)
    for bounds in [((-34,-65),(34,7)),((-19,0),(19,165)),((-115,163),(116,280)),((-73,270),(78,310)),((-39,552),(44,707)),((-429,500),(-398,522)),((-424,477),(-402,486)),((-37,-127),(37,-53))]:
        reserve(list(bounds))
    for i,p in data['paths']:
        flat(p,-.029,path)
        reserve(p,0,True)
    # Approach to south gate and rings of campus boulevards.
    b((0,-80,-.077),(62,40,.11),path)
    g.cyl((0,-96,-.12),(0,-96,-.027),31,path,48)
    for side in (-1,1):
        b((side*17,-85,.04),(17,49,.20),granite)
        b((side*17,-85,.12),(16.5,48.5,.10),grass)
        for y in range(-105,-59,11):
            tree(side*17,y,rng.uniform(11,16),'palm',.16)
            tree(side*20,y+1,1.3,'bush',.16)
        for x in range(4,29,5):
            line((side*x,-61),(side*x,-113),.085,.015,-.013,slate)
    for i,k,p in data['roads']:
        w=dict(secondary=7.2,steps=3.6,path=2,footway=2.3,service=4,unclassified=9.8,pedestrian=3.2,living_street=4.4).get(k,6.8)
        if i==360052993:w=8.2
        m=road if w>=4 and k!='steps' else path
        if i in (331713871,331714270):w=10
        for j,(A,B) in enumerate(zip(p,p[1:])):
            length=hypot(A[0]-B[0],A[1]-B[1])
            if length<.08: continue
            reserve_line(A,B,w/2+1.1)
            z=-.024+((i+j)%9)*.0011 if w<6 else -.009+((i+j)%7)*.001
            line(A,B,w+.01,.05,z-.025,m)
            if w>5:line(A,B,w+2.9,.018,-.0415,path)
            if j:g.cyl((*A,-.053),(*A,z-.001),w/2,m,10)
            if i==360052993:
                for z0 in range(1,100):
                    x=A[0]+z0*.84
                    b((x,A[1]-z0*.066,.002),(.72,8.1,.07),granite,rot=(0,0,-.078))
    # Lake outlines, granite revetments, islands and promenades.
    for i,p in data['lakes']:
        flat(p,.015,water)
        reserve(p,exact=True)
        for A,B in segments(p):
            if {tuple(A),tuple(B)}=={(-491.29,434.71),(-458.63,392.78)}:continue
            if hypot(A[0]-B[0],A[1]-B[1])<.05:continue
            reserve_line(A,B,1.4)
            line(A,B,.55,.55,.20,curb);line(A,B,.66,.105,.485,granite)
            if i in (107712566,107712568):
                L=hypot(A[0]-B[0],A[1]-B[1]);n=max(1,round(L/2.55))
                for j in range(n):
                    x=A[0]+(B[0]-A[0])*j/n;y=A[1]+(B[1]-A[1])*j/n
                    if -419<x<-410 and 480<y<516:continue
                    b((x,y,.742),(.16,.16,.54),granite)
                    if j==0 and (hypot(A[0]+410,A[1]-511)>10):line(A,B,.09,.11,.969,granite)
    for i,p in data['islands']:
        shell(p,.012,.81,curb,grass)
        for A,B in segments(p):
            line(A,B,.36,.1,.825,slate)
            if A[0]>-410 or A[0]<-600:
                tree(*A,rng.uniform(.9,2.3),'bush',.83)
        xx,yy=zip(*p)
        for j in range(56):
            t=rng.random()*pi*2;r=rng.uniform(.24,.91)
            x=sum(xx)/len(xx)+r*cos(t)*(max(xx)-min(xx))*.41
            y=sum(yy)/len(yy)+r*sin(t)*(max(yy)-min(yy))*.39
            tree(x,y,rng.uniform(8,19) if j%3==1 else rng.uniform(1,4),'tree' if j%3==1 else 'bush',.81)
    # Pavilion and its companion bridge: four upturned corners, glazed finial,
    # open lattice railings, textured eaves and a translucent central spire.
    def pavilion(x,y):
        def P(u,v,h):return x+u,y+v,h
        def post(u,v,a,c,r,m):g.cyl(P(u,v,a),P(u,v,c),r,m,12)
        def bar(A,B,r,m):g.cyl(P(*A),P(*B),r,m,8)
        def railing(u,v,s,t,h):
            dx=s-u;dy=t-v;L=hypot(dx,dy);n=round(L/.72)
            def pt(j,z):return (u+j*dx,v+j*dy,h+z)
            for z,r,m in ((.10,.073,slate),(.52,.065,granite),(.97,.063,cap)):
                bar(pt(0,z),pt(1,z),r,m)
            for i in range(n+1):
                q=i/n
                bar(pt(q,0),pt(q,.99),.045,granite)
                if i==n:break
                for z in (.13,.49):
                    bar(pt(q,.31),pt(q+.5/n,z),.026,lattice)
                    bar(pt(q+.5/n,z),pt(q+1/n,.31),.026,lattice)
                bar(pt(q+.5/n,.205),pt(q+.5/n,.41),.019,lattice)
                bar(pt(q+.5/n,.54),pt(q+.5/n,.96),.02,iron)
        for s in [-1,1]:
            for t in [-1,1]:
                b(P(1.57*s,1.57*t,.69),(.41,.41,1.48),curb)
                b(P(1.57*s,1.57*t,.12),(.43,.43,.26),iron)
                b(P(1.82*s,1.82*t,3.07),(.265,.265,3.76),lime)
                b(P(1.82*s,1.82*t,1.67),(.36,.36,.33),slate)
                b(P(1.82*s,1.82*t,4.55),(.45,.45,.12),granite)
                b(P(1.82*s,1.82*t,4.72),(.5,.5,.22),wood)
                for a,b0 in ((.65,0),(0,.65)):
                    bar((1.82*s,1.82*t,4.05),((1.82-a)*s,(1.82-b0)*t,4.72),.073,wood)
            b(P(1.82*s,0,4.595),(.195,3.82,.17),cap)
            b(P(0,1.82*s,4.595),(3.82,.195,.17),cap)
            for z,w,m in ((4.78,.22,wood),(4.95,.12,brass),(5.06,.14,tile)):
                b(P(1.82*s,0,z),(w,4.52,w),m)
                b(P(0,1.82*s,z),(4.52,w,w),m)
            railing(-2.64,s*2.64,2.64,s*2.64,1.55)
            railing(-2.64,s*2.64,-2.64,s*1.04,1.55)
            b(P(0,s*2.36,2), (4.98,.36,.11),wood)
            for j in (-1.9,-.71,.71,1.9):
                b(P(j,s*2.36,1.79),(.13,.23,.46),curb)
        railing(2.64,-2.64,2.64,2.64,1.55)
        b(P(0,0,1.29),(5.52,5.52,.39),curb)
        b(P(0,0,1.525),(5.64,5.64,.095),granite)
        b(P(0,0,5.12),(4.31,4.31,.20),wood)
        for j in range(15):
            b(P(.26*(j-7),0,4.995),(.062,3.32,.06),brass)
        for j in range(1,6):
            bar((-2.28+j*.76,-2.72,1.59),(-2.28+j*.76,2.72,1.59),.006,slate)
            bar((-2.72,-2.28+j*.76,1.59),(2.72,-2.28+j*.76,1.59),.006,slate)
        for i in range(4):
            a=i*pi*.5
            def roofpt(q,t,dz=0):
                r=3.21*t
                h=5.26+2.14*(1-t)**3.5+.91*(abs(q)*t)**5
                return P(r*(cos(a)-q*sin(a)),r*(sin(a)+q*cos(a)),h+dz)
            for j in range(30):
                t=j/30;u=(j+1)/30
                for k in range(32):
                    q=k/16-1;s=q+1/16
                    A=roofpt(q,t);B=roofpt(q,u);C=roofpt(s,u);D=roofpt(s,t)
                    g.face([A,B,C,D] if j else [A,B,C],glaze[(j*3+k*7+i)%5] if j<22 else leaves)
                    if j>=1 and (j>=13 or not k%2):
                        g.cyl(B,A,.014+.013*t,finial if j<22 else leaves,5)
                    if j>=1:
                        g.face([roofpt(q,u-.003,.004),roofpt(q,u,.005),
                                roofpt(s,u,.005),roofpt(s,u-.003,.004)],brass)
                    if j>=15:
                        g.face([roofpt(q,t,-.122),roofpt(s,t,-.122),roofpt(s,u,-.122),roofpt(q,u,-.122)],underside)
                    if j==29:
                        g.cyl(B,C,.068,leaves,8)
                        g.cyl(roofpt(q,u,-.102),roofpt(s,u,-.102),.064,underside,6)
                        g.cyl(roofpt(q,u,-.139),roofpt(q,.53,-.129),.035,underside,6)
                    if k==0:
                        g.cyl(roofpt(q,u,.043),roofpt(q,t,.043),.066,brass,8)
                        g.cyl(roofpt(q,u,.096),roofpt(q,t,.096),.03,finial,6)
        post(0,0,7.33,7.68,.15,brass)
        g.cyl(P(0,0,7.59),P(0,0,8.13),.177,finial,12,r2=.087)
        post(0,0,7.64,7.688,.179,brass)
        post(0,0,8.1,8.14,.094,brass)
        for j in range(19):
            u=-2.8-j*.315
            b(P(u,0,1.43-.052*j),(.317,2.02,.18),granite,rot=(0,-.161,0))
            if j%3==0:
                for s in (-1,1):
                    post(u,s*.95,1.42-.052*j,2.43-.052*j,.048,granite)
                    if j==18:continue
                    for a in (0,1):
                        for z in (.21,.61):
                            x0=u-.47*a
                            z0=1.43-.052*j-.078*a
                            bar((x0,s*.95,z0+.41),(x0-.235,s*.95,z0+z-.039),.019,tile)
                            bar((x0-.235,s*.95,z0+z-.039),(x0-.47,s*.95,z0+.332),.019,tile)
        for s in (-1,1):
            for z in (1.63,2.17,2.43):
                bar((-2.7,s*.95,z),(-8.75,s*.95,z-1),.059,cap if z>2.2 else granite)
        b(P(-8.78,0,.208),(.72,2.09,.43),granite)
        b(P(-9.47,0,.091),(.77,2.22,.27),granite)
    pavilion(-410,511.35)
    line((-425,484.2),(-408,483.2),2.46,.33,.72,granite)
    for s in (-1,1):
        for j in range(9):
            x=-425+j*2.125;y=484.2+s*1.1-j*.125
            b((x,y,1.25),(.16,.16,1.0),lime)
            if not j%2:b((x,y,.34),(.21,.21,.74),curb)
        for z in (1.23,1.74):line((-425,484.2+s*1.1),(-408,483.2+s*1.1),.105,.13,z,lime)
    for j in range(15):
        y=447+j*9.0;x=-426-(max(0,487-y)*.94)
        if y>539:x-=max(0,(y-539)*.4)
        tree(x,y,rng.uniform(11,17),'palm')
        if j%2:lamp(x+1.8,y-.3)
    # Landing and shoreline paving continuing out of both bridges.
    line((-434,484.55),(-425,484.2),2.6,.25,.106,path)
    for j in range(6):
        b((-427.76+j*.5,484.25,.071+j*.072),(.51,2.6,.14+j*.144),granite)
    line((-430,513.3),(-419.5,511.35),2.28,.156,.048,path)
    for j in range(29):
        y=492+j*1.35
        x=-423.1-.014*(y-506)**2
        if 510<y<515:continue
        tree(x,y,1.13+.26*sin(.46*j),'bush')
    # East Lake Quays and north-south lawn.
    for k,y in enumerate((491.6,551.3)):
        line((-164,y),(161,y),4.4,.12,.025,path)
        for j in range(34):
            x=-161+j*9.69
            if k and abs(x-4)<12:continue
            tree(x,y+(-2.9 if not k else 3.1),rng.uniform(8.6,13.1))
            if not j%2:lamp(x-3,y)
            tree(x+3.8,y+(-2.5 if not k else 3.2),1.55,'bush')
    for x in (-29,34):
        b((x,604,-.038),(4.2,64,.1),path)
        for j in range(6):
            tree(x+(-4 if x<0 else 4),578+j*10,12+j*.5,'palm')
            lamp(x,578+j*10)
    b((2.5,579,.001),(57,7,.1),path)
    b((2.5,585,.001),(11,8,.19),granite)
    g.ball((2.5,585,1.23),(4.3,1.3,1.6),cream,n=10)
    for j in range(14):
        b((4,642+1.1*j,j*.103),(55-j*.4,1.15,.23+j*.015),granite)
    # Courts, three running tracks and pitches.
    for i,x,y,k,p in data['fields']:
        reserve(p,4)
        if i in (316797576,316797586,316797588):
            angle={316797576:.55,316797586:-.165,316797588:.435}[i]
            def loc(u,v,z):return x+u*cos(angle)-v*sin(angle),y+u*sin(angle)+v*cos(angle),z
            reserve([loc(u,v,0)[:2] for u in (-95 if x< -700 else -64,52) for v in (-89,89)])
            for j in range(17):
                r=46.26-j*.61
                points=[loc(r*cos(a*pi/36),s*42.195+r*sin(a*pi/36),-.025+.0022*j) for s,beg in ((1,0),(-1,36)) for a in range(beg,beg+37)]
                if not j:g.face(points,track)
                elif j==16:g.face(points,turf)
                elif j%2==0:
                    for A,B in segments(points):g.cyl(A,B,.035,white,6)
            for s in (-1,1):
                for u,v,w,d in [(0,0,63,.19),(0,49*s,63,.19),(31.5*s,0,.19,98),(0,33*s,38,.19)]:
                    b(loc(u,v,.039),(w,d,.045),white,rot=(0,0,angle))
                for t in (-1,1):
                    b(loc(t*19,s*41,.039),(.19,16,.045),white,rot=(0,0,angle))
                    g.cyl(loc(t*3.67,s*49,0),loc(t*3.67,s*49,2.43),.071,white,6)
                g.cyl(loc(-3.67,s*49,2.43),loc(3.67,s*49,2.43),.071,white,6)
            for j in range(32):
                g.cyl(loc(9*cos(j*pi/16),9*sin(j*pi/16),.06),loc(9*cos((j+1)*pi/16),9*sin((j+1)*pi/16),.06),.055,white,5)
        else:
            flat(p,-.016,court if k=='tennis' else track)
            for A,B in segments(p):line(A,B,.12,.05,.018,white)
            if len(p)==4:
                for j in (0,1):
                    A=p[j];B=p[j+1];C=p[(j+2)%4];D=p[(j+3)%4]
                    line(((A[0]+B[0])/2,(A[1]+B[1])/2),((C[0]+D[0])/2,(C[1]+D[1])/2),.095,.045,.018,white)
    # Extrude each mapped footprint. Planar glazing and inset mouldings on
    # facades near the lake; more distant blocks retain window rhythm.
    drapes=[M('窗帘·浅棕','#afa184'),M('窗帘·米白','#c4bda9'),M('窗帘·灰蓝','#738389')]
    def facade(poly,z0,h,floors,detail=False,narrow=False):
        for (x,y),(u,v) in segments(ccw(poly)):
            L=hypot(u-x,v-y)
            if L<2.25:continue
            dx=(u-x)/L;dy=(v-y)/L
            angle=atan2(dy,dx)
            def pos(a,z,offset=.045):
                return x+a*dx+dy*offset,y+a*dy-dx*offset,z0+z
            def pane(a,z,w,d,m,o):
                g.face([pos(a-w/2,z-d/2,o),pos(a+w/2,z-d/2,o),pos(a+w/2,z+d/2,o),pos(a-w/2,z+d/2,o)],m)
            n=max(1,round(L/(3.36 if not narrow else 3.83)))
            w=L/n;f=h/floors
            if detail:
                for k in range(n+1):
                    b(pos(k*w,h/2,.049),(.18,.20,h-.12),cream if narrow else stone,rot=(0,0,angle))
                for z in (h-.08,.37):
                    b(pos(L/2,z,.09),(L+.13,.29,.23),lime,rot=(0,0,angle))
            for j in range(floors):
                z=f*(j+.525)
                if detail:
                    b(pos(L/2,j*f+.76,.185),(L,.43,.16),granite,rot=(0,0,angle))
                    pane(L/2,j*f+.93,L,.24,slate,.09)
                for k in range(n):
                    xw=(k+.5)*w
                    ww=w*(.55 if narrow else .72)
                    door=(j==0 and k==n//2 and n>=4)
                    if door:
                        pane(xw,f*.38,ww,.76*f,dark,.05)
                    else:
                        pane(xw,z,ww,f*.555,rng.choice(glass),.052)
                    if detail:
                        pane(xw,z+f*.107,ww,.105,frames,.071)
                        pane(xw,z,.096,f*.56,frames,.074)
                        if j and (x+u< -565 or (650<y<707 and abs(x)<41) or (x+u>40 and y<151)):
                            hsh=int(x*141+y*651)+k*17+j*7
                            if hsh%7 in (1,4,6):
                                side=1 if hsh%2==1 else -1
                                cloth=drapes[hsh%3]
                                pane(xw+ww*.293*side,z-f*.082,ww*.329,f*.34,cloth,.066)
                                for l in (-1,1):pane(xw+ww*(.293*side+l*.104),z-f*.082,ww*.026,f*.34,cream,.069)
                            if hsh%6==2:
                                pane(xw,z+.183*f,ww*.98,f*.127,drapes[hsh%3],.068)
                            if -495<x<-398 or (650<y<707 and abs(x)<41):
                                for a in (-1,1):b(pos(xw+a*ww*.488,z,.104),(.087,.197,f*.574),frames,rot=(0,0,angle))
                                b(pos(xw,z+f*.283,.116),(ww+.07,.265,.107),lime,rot=(0,0,angle))
                        if k%5==3 and j:
                            b(pos(xw+.3*w,z-1.49,.377),(.77,.37,.43),stone,rot=(0,0,angle))
                            pane(xw+.3*w,z-1.49,.43,.31,slate,.578)
    def blockhouse(x,y,z,w,d,h,m,floors=0,detail=False,narrow=False):
        poly=[(x+sx*w/2,y+sy*d/2) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1))]
        b((x,y,z+h/2),(w,d,h),m)
        if floors:facade(poly,z,h,floors,detail,narrow)
        b((x,y,z+h+.03),(w+.6,d+.6,.2),roof)
    def lee_woo():
        # Height including the cap is about 48 m. Lateral podium and elevated portal.
        blockhouse(5,699,-.05,64,41,10,sand,2,True,True)
        blockhouse(5,702,9.94,40,28,29.2,red,8,False,True)
        for s in [-1,1]:
            blockhouse(5+23*s,703,9.94,9.8,25,27.6,sand,8,True,True)
            hip(5+s*23,703,37.76,12,27,1.42)
            blockhouse(5+15*s,690,9.94,6.9,9.3,30.1,red2,8,True)
            for j in range(3):
                b((5+(12+j*3)*s,684.8,25.74),(.56,1.5,31.6),sand)
            hip(5+15*s,690,40.15,10.5,13,1.5)
            blockhouse(5+21*s,682,0,17.3,9,9.5,red,2,True)
            hip(5+21*s,682,9.75,21,12,1.3)
        for i in range(8):
            b((5+(i-3.5)*3.15,687.52,25.2),(.6,.8,30.4),sand)
        for i in range(9):b((5,687.36,10.5+i*3.57),(22.2,.9,.45),sand)
        blockhouse(5,701,39.4,31,24,4.82,red,1,False,True)
        b((5,688.61,42.09),(17,.96,3.98),dark)
        for i in range(7):
            b((5+(i-3)*2.87,687.65,42.18),(.69,1,4.2),stone)
        hip(5,701,44.36,39,27,3.4,detail=True)
        b((5,677.86,7.58),(24.32,9.25,.58),granite)
        b((5,678.41,4.24),(20.88,.4,6.48),glass[3])
        for i in range(7):
            b((5+3.5*(i-3),675.1,4.25),(.75,.8,6.51),red)
        for i in range(12):b((5,667.6+i*.42,.07+i*.063),(28,.43,.14+i*.126),granite)
    heightmap={}
    for i,x,y,name,l,p in data['buildings']:
        reserve(p,1.75)
        if i==315241220:
            lee_woo()
            continue
        if i==331708001:
            blockhouse(72,90,-.06,55,118,21.4,beige,5,True)
            blockhouse(42.2,90,-.06,12.6,41,23.6,cream,5,True)
            for s in [-1,1]:
                blockhouse(45,90+s*47,-.05,15.5,24,21.64,red,5,True)
            for oy in [53,90,127]:
                b((73,oy,22),(32,16,1.15),granite)
                b((73,oy,22.62),(30,14,.23),roof)
                for ox in (61,65,69,73,77,81):
                    b((ox,oy,23.18),(2.8,7,1.12),lime)
                    b((ox,oy,23.82),(2.35,5.93,.18),glass[5])
            b((34,90,4.5),(8,29,.55),granite)
            for j in range(7):
                b((31,80+j*3.36,2.21),(.5,.5,4.45),stone)
            for j in range(5):
                b((26+j*.75,90,.095*j),(1,28,.19*j+.1),granite)
            continue
        if i==331708005:
            shell(p,-.075,12.7,cream,roof)
            facade(p,0,12.7,3,True)
            b((-259,521,15.9),(4.61,5.81,32.1),stone)
            b((-259,521,30.8),(5.3,6.4,.66),lime)
            b((-259,521,33.1),(3.36,4.1,3.6),stone)
            for x0 in (-266,-265):
                for j in range(9):b((x0,500+5.55*j,5.4),(.36,.38,10.85),lime)
                b((x0,523,10.87),(.51,47,.47),stone)
            continue
        if i in (360052165,360052166):
            s=1 if x>0 else -1
            X=5+s*62.5
            blockhouse(X,392,-.05,15.7,91,15.8,red,4,True,True)
            hip(X,392,15.91,18.3,94,2.81)
            for t in (-1,1):
                blockhouse(X+s*19,392+37*t,-.04,22.05,17.6,15.75,sand,4,True,True)
                hip(X+s*19,392+37*t,15.98,25.23,19.6,2.96)
            continue
        if i==360052167:
            for j in (-1,1):
                blockhouse(4,450+j*15,-.05,59,15,14.1,red,3,True,True)
                hip(4,450+j*15,14.21,63,19,3)
            blockhouse(4,450,-.02,16,15,16.2,sand,3,True)
            hip(4,450,16.3,20,18,2.85)
            continue
        if i==315240173:
            blockhouse(-227,291,-.03,74,19,13.23,red,3,True,True)
            hip(-227,291,13.41,78,22,3.4)
            for s in (-1,1):
                blockhouse(-227+s*30,292,0,14,32,13.54,sand,3,True,True)
                hip(-227+s*30,292,13.71,17,35,2.93)
            continue
        if i==362682630:
            blockhouse(-84,617,-.03,75,36,14.11,sand,3,True,True)
            hip(-84,617,14.3,79,40,2.75)
            blockhouse(-84,617,16.68,70,24,2.75,cream,1)
            hip(-84,617,19.6,74,29,3.7)
            continue
        if i in (315242231,315242653):
            blockhouse(x,y,-.05,58 if i==315242231 else 77,19,14.8,red,3,True,True)
            hip(x,y,14.98,62 if i==315242231 else 81,23,3.27)
            continue
        if i==315242639:
            blockhouse(x,y,-.05,29,63,13.9,red2,3,True,True)
            hip(x,y,14.05,34,66,4.1)
            continue
        if i==258363502:
            shell(p,-.05,12.6,beige,cream)
            facade(p,0,12.6,3)
            g.cyl((x,y,12.67),(x,y,18),35.7,roof,32,r2=22)
            continue
        detail=(-570<x<-273 and 375<y<705) or (abs(x)<135 and -20<y<157)
        m=rng.choice([cream,stone,beige,lime,stone,cream])
        f=int(l) if l.isdigit() else rng.choice((4,5,6,7))
        if 568400205<=i<=568400210:f=7;m=stone
        if i==315240414 or i==334895540:f=6;m=stone
        if i==334895536:f=10;m=cream
        if i in (365995700,365995702,365995703,365995705):f=7
        if i in (569329732,569329734):f=4;m=red
        if i==569329733:f=5;m=beige
        if i==488110305:f=1
        h=3.6*f
        shell(p,-.08,h,m,roof)
        if i not in (569329732,569329734,334895540) and h>7:heightmap[i]=h
        if y>1250 and len(p)>3:
            for A,B in segments(p):
                if hypot(A[0]-B[0],A[1]-B[1])>11:
                    for k in range(1,f):
                        line(A,B,.36,.22,3.6*k-.18,granite if k%2 else lime)
        facade(p,0,h,f,detail or i==567864928)
        if '宿舍' in name or (y>1210 and -840<x<0):
            import north
            north.add(g,ccw(p),h,f,name,i)
        for A,B in segments(p):
            if hypot(A[0]-B[0],A[1]-B[1])>.22:line(A,B,.32,.67,h+.12,cream)
        if i in (569329732,569329734):
            hip(-56,139,14.7,69,32,3.36) if i==569329732 else hip(-61,48,14.7,63,24,3.11)
        if i==334895540:hip(-478,523,21.9,45,44,3.73)
        if detail and i!=334895540 and '宿舍' not in name:
            X,Y=p[0];u,v=p[1]
            if hypot(X-u,Y-v)>19:
                theta=atan2(v-Y,u-X)
                b(((X+u)*.5-3*sin(theta),(Y+v)*.5+3*cos(theta),h+1.14),(8,4,2.3),m,rot=(0,0,theta))
        if i in (568400205,568400206):
            for x0 in (x-39,x+39):
                b((x0,y,h/2),(6.5,19,h+1),stone)
                b((x0,y-9.62,h/2),(3,.22,h-2),glass[3])
            b((x,y,h+.73),(95,11,.81),stone)
    # Mapped surroundings retained for high views. Secondary buildings use simple massing.
    surroundings=json.loads(Path(__file__).with_name('surroundings.json').read_text(encoding='utf8'))
    rr=Random(1952)
    from PIL import Image, ImageDraw
    mask=Image.new('L',(5400,5300))
    md=ImageDraw.Draw(mask)
    def polygon(poly,c=255):md.polygon([(round(a+2700),round(b+1800)) for a,b in poly],fill=c)
    def within(x,y):return mask.getpixel((int(x+2700),int(y+1800)))>0
    for j,p in enumerate(surroundings['campus']):polygon(p,255 if j==0 else 0)
    for i,x,y,k,p in data['fields']:
        if i in (316797576,316797586,316797588):
            reserve([(x-77,y-102),(x+77,y+102)])
    for i,p in surroundings['lakes']:
        flat(p,.015,water);reserve(p,exact=True)
    secondary=M('周边道路','#797B79')
    for i,k,p in surroundings['roads']:
        w=dict(motorway=13,motorway_link=8,trunk=12,primary=10,secondary=8,tertiary=7,residential=5,footway=2,path=2,steps=2).get(k,4.3)
        for a0,a1 in zip(p,p[1:]):
            if hypot(a1[0]-a0[0],a1[1]-a0[1])<.06:continue
            reserve_line(a0,a1,.5*w+.8)
            line(a0,a1,w,.044,-.036,secondary if w>3.1 else path)
            if w>=8:line(a0,a1,.26,.05,-.024,curb)
    coolroof=[M('屋面'+str(i),name) for i,name in enumerate(('#8b908d','#807c70','#999888','#70888b','#aca68f','#858575','#7d8884'))]
    def embellish(poly,h,skip=False):
        # Service access and air-conditioning above the longest parapet.
        poly=ccw(poly)
        A,B=max(segments(poly),key=lambda s:hypot(s[0][0]-s[1][0],s[0][1]-s[1][1]))
        a,beta=A;dx,dy=B[0]-a,B[1]-beta;L=hypot(dx,dy)
        if L<12:return
        angle=atan2(dy,dx);dx/=L;dy/=L
        def unit(s,t,z,w0,d0,h0,color):
            if skip:return
            b((a+dx*s-dy*t,beta+dy*s+dx*t,h+z),(w0,d0,h0),color,rot=(0,0,angle))
        L0=rr.uniform(.22,.78)*L
        unit(L0,4.36,1.15,5.2,4.53,2.32,cream)
        unit(L0,4.36,2.4,5.69,5.02,.21,rr.choice(coolroof))
        if L>26:
            for i in range(int(L/7)):
                s=3.1+i*2.16 if L0>L*.5 else L-3.1-i*2.16
                unit(s,3.5,.49,1.73,1.39,1.02,granite)
                unit(s,3.5,1.015,1.23,1.02,.052,slate)
            unit(L*.5,1.12,.16,L-3,.26,.34,slate)
            for j in range(2):
                x0=L*.5+j*4.2
                unit(x0,8.36,.36,3.92,2,.66,rr.choice((glass[2],glass[1],granite)))
    for i,x,y,name,l,p in surroundings['buildings']:
        reserve(p,1.3)
        if len(p)<3:continue
        h=3.45*min(32,max(1,int(l))) if l.isdigit() else rr.choice((11,14,19,23,28,34,41))
        if abs(x)<700 and -380<y<2200:h=min(h,28)
        shell(p,-.12,h,rr.choice((lime,cream,stone,beige,granite)),rr.choice(coolroof))
        if h>=10:
            embellish(p,h)
            for (x0,y0),(x1,y1) in segments(ccw(p)):
                L=hypot(x1-x0,y1-y0)
                if L<6:continue
                ox=.07*(y1-y0)/L;oy=-.07*(x1-x0)/L
                m=rr.choice(glass)
                for floor0 in range(3,round(h),4):
                    if floor0>h-1:break
                    g.face([(xx+ox,yy+oy,zz) for xx,yy,zz in [(x0,y0,floor0-1.32),(x1,y1,floor0-1.32),(x1,y1,floor0+.56),(x0,y0,floor0+.56)]],m)
    # Only distant context beyond the mapped urban fringe is estimated.
    for X in range(-2270,1850,132):
        for Y in range(-1090,3260,142):
            if -980<X<1220 and -595<Y<2360:continue
            if X>0 and Y>1510 and rr.random()<.92:continue
            if rr.random()<.37:continue
            a=rr.uniform(-.27,.27);h0=rr.choice([16,22,32,36,47,62,77]);r0=rr.randrange(2,5)
            for j in range(r0):
                x=X+cos(a)*((j%2)*54-26)-sin(a)*((j//2)*47-24)
                y=Y+sin(a)*((j%2)*54-26)+cos(a)*((j//2)*47-24)
                if within(x,y) or not clear(x,y):continue
                w=rr.uniform(23,43);d=rr.uniform(13,26);h=h0*rr.uniform(.75,1.23)
                b((x,y,h/2-.12),(w,d,h),rr.choice([cream,stone,beige]),rot=(0,0,a))
                b((x,y,h+.94),(w*.54,d*.57,2.31),rr.choice(coolroof),rot=(0,0,a))
                for s in (-1,1):
                    for z in range(3,int(h),5):b((x-s*sin(a)*d*.5,y+s*cos(a)*d*.5,z),(w*.9,.18,2.47),glass[3],rot=(0,0,a))
                reserve([(x-w*.55,y-d*.58),(x+w*.55,y+d*.58)])
            line((X-61,Y-62),(X+71,Y-62),8,.05,-.04,secondary)
            line((X-61,Y-62),(X-61,Y+80),9,.05,-.04,secondary)
    for i,x,y,name,l,p in data['buildings']:
        if i in heightmap:embellish(p,heightmap[i],'宿舍' in name or (y>1210 and -840<x<0))
    # New trees are grouped in groves, with gaps over roads and built areas.
    def addtree(x,y,h):
        if clear(x,y) and not (abs(x)<145 and -100<y<312) and not (-465<x<-353 and 435<y<564):
            tree(x,y,h,'grove')
    for poly in surroundings['woods']:
        if len(poly)<3:continue
        xx,yy=zip(*poly)
        for j in range(min(1400,int((max(xx)-min(xx))*(max(yy)-min(yy))/120))):
            x=rr.uniform(min(xx),max(xx));y=rr.uniform(min(yy),max(yy))
            if sum(1 for (x0,y0),(x1,y1) in segments(poly) if (y0>y)!=(y1>y) and x0+(x1-x0)*(y-y0)/(y1-y0)>x)%2:
                addtree(x,y,rr.uniform(10.2,23.5))
    for i,p in data['lakes']:
        if i!=303332048:continue
        for A,B in segments(ccw(p)):
            dx=B[0]-A[0];dy=B[1]-A[1];L=hypot(dx,dy)
            if L<.12:continue
            for j in range(ceil(L/10)):
                a=(j+.35)/ceil(L/10);w=rr.uniform(2.1,6.9)
                x=A[0]+a*dx+dy/L*w;y=A[1]+a*dy-dx/L*w
                if clear(x,y):tree(x,y,rr.uniform(7.3,14.6),'tree' if j%4 else 'palm')
    for i,k,p in data['roads']:
        if k in ('footway','steps','path') or min(v[1] for v in p)<780:continue
        for A,B in zip(p,p[1:]):
            dx=B[0]-A[0];dy=B[1]-A[1];L=hypot(dx,dy)
            if L<5:continue
            for j in range(ceil(L/16)):
                a=(j+.23)/ceil(L/16)
                for s in (-1,1):
                    w=rr.uniform(5.5,8.4)*s
                    x=A[0]+a*dx+dy/L*w;y=A[1]+a*dy-dx/L*w
                    if clear(x,y) and rr.random()<.79:tree(x,y,rr.uniform(10.6,17.4))
    for j in range(5100):
        x=rr.uniform(-897,479);y=rr.uniform(817,2184)
        if clear(x,y) and (x<-130 or y>1350):
            if rr.random()<.25:tree(x,y,rr.uniform(10,19))
            else:addtree(x,y,rr.uniform(11.5,21.6))
    for j in range(2650):
        x=rr.uniform(-920,560);y=rr.uniform(-442,829)
        if (x<-536 or y<-170 or x>300):addtree(x,y,rr.uniform(11.5,20.1))
    for j in range(3100):
        x0=rr.uniform(-1770,1640);y0=rr.uniform(-940,2805)
        if -784<x0<460 and -245<y0<1996:continue
        size=rr.uniform(18.,38.)
        for k in range(rr.randint(4,10)):
            x=x0+rr.gauss(0,size);y=y0+rr.gauss(0,size)
            addtree(x,y,rr.uniform(15,27))

    for a,x0,x1,y0,y1 in [(6050,-790,434,-243,811),(2150,-746,370,811,2003),(730,-581,178,267,709),(440,-260,244,-109,332)]:
        for j in range(a):
            x=rng.uniform(x0,x1);y=rng.uniform(y0,y1)
            if clear(x,y):
                tree(x,y,rng.uniform(7.6,18.6),'palm' if rng.random()<.083 else 'tree')
    for x0 in (-105,108,-117,121,-174,169):
        for j in range(32):
            x=x0+rng.uniform(-.45,.45);y=172+j*10+rng.uniform(-.5,.5)
            if clear(x,y):tree(x,y,rng.uniform(9.5,15))
    for j in range(27):
        x=-159+j*12.1
        for y in (171,156):
            if abs(x)>19 and clear(x,y): tree(x,y,rng.uniform(10,16))
    for x in (-24,22):
        for j in range(13):
            y=9+11.4*j
            if clear(x,y):tree(x,y,rng.uniform(13,18))
    # Mixed-height planting on both sides of the east-lake lawn. Leave a
    # continuous view from the south bank through the central portal.
    for s in (-1,1):
        for j in range(12):
            y=581+7.31*j
            x=2.5+s*(33.3+rng.uniform(-1,1))
            if j%3!=1:
                tree(x,y,rng.uniform(9,16))
            for k in range(5):
                tree(x+rng.uniform(-1.45,1.45),y+1.45*k,rng.uniform(1.15,2.36),'bush')
        for j in range(8):
            x=2.5+s*rng.uniform(19.6,24.3)
            y=591+j*4.83
            if j in (1,5,7):tree(x,y,rng.uniform(8.8,12.8))
        for j in range(12):
            tree(2.5+s*(14.5+.84*j),628,rng.uniform(.71,1.32),'bush')
        for j in range(35):
            x=2.5+s*rng.uniform(46.8,156)
            y=rng.uniform(570,707)
            if clear(x,y):tree(x,y,rng.uniform(11.5,20.5))
        for j in range(21):
            x=2.5+s*rng.uniform(16,93)
            y=rng.uniform(745,785)
            if clear(x,y):tree(x,y,rng.uniform(15,26))
        for j in range(34):
            x=2.5+s*(15.9+j*4.14)
            tree(x,548.85+1.14*sin(j),rng.uniform(1.16,2.62),'bush')
        for j in range(4):
            x=2.5+s*(14+3.95*j)
            line((x,635),(x,668),.095,.049,.003,slate)
    for j in range(31):
        x=rng.uniform(-440,-431)
        y=rng.uniform(460,550)
        if clear(x,y):
            tree(x,y,rng.uniform(5.2,14.5))
    for j in range(62):
        x=rng.uniform(-440,-426)
        y=rng.uniform(487,550)
        if clear(x,y):tree(x,y,rng.uniform(1.2,3.4),'bush')
