from pathlib import Path
from base import *
from PIL import Image,ImageDraw,ImageFilter
from pack import pack
import street, json
os.chdir(Path(__file__).resolve().parent)
name=sys.argv[1]
if name not in ('town','gzic'):raise SystemExit('Specify town or gzic')
gz=name=='gzic'
title='广州国际校区' if gz else '大学城校区'
out=Path('../../build')
out.mkdir(exist_ok=True)
R=random.Random(431);u=R.uniform
g=G()
def mat(n,c):return g.mat(n,c)
brick=mat('陶土红砖','9d4832');ochre=mat('赭红面砖','bb7153');pale=mat('米黄面砖','d9c6ae')
stone=mat('浅灰花岗砖','c9c5b7');dark=mat('灰色花岗砖','8b908c');white=mat('白砂岩','f2ecdb')
glass=mat('玻璃·蓝绿','29414a');sky=mat('玻璃·浅蓝','45606a');steel=mat('深色金属','344349')
black=mat('窗缝','1f282b');gold=mat('铜字','ffda74');red=mat('陶板','aa4025');metal=mat('拉丝不锈钢','b5bab6')
water=mat('water','347c82');lawn=mat('grass','839657');grass=mat('grass · 荫','657d40');roadm=mat('沥青','525456')
wood=mat('柚木','985d39');leaf=mat('叶片 · 睡莲','578042');pink=mat('花瓣','ffd5cd')
line=mat('线漆','fcf5d9');jade=mat('绿釉','245c55');sand=mat('跑道','af4e35')
def flush(n):
    global g
    g.flush(n);g=G()
def b(x,y,z,w,d,h,m,a=0):g.box((x,y,z),(w,d,h),m,(0,0,a))
def pole(x,y,h,r=.08,m=metal,z=0):g.cyl((x,y,z),(x,y,z+h),r,m,12)
def beam(A,B,r=.045,m=steel):g.cyl(A,B,r,m,7)
def text(t,x,y,z,h,m=white,style=None):g.text(t,(x,y,z),h,m,min(.04,.036*h),style=style)
def emblem(x,y,z,d,mat):g.text('校徽',(x,y,z),d,mat,.023,style='badge')
def face(q,z,m):g.face([(x,y,z) for x,y in q],m)
def rect(x,y,w,d,a=0):
    return [(x+i*w*.5*cos(a)-j*d*.5*sin(a),y+i*w*.5*sin(a)+j*d*.5*cos(a)) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
def disc(x,y,r,z,m,n=96,k=1):
    face([(x+r*cos(t*tau/n),y+k*r*sin(t*tau/n)) for t in range(n)],z,m)
def ring(x,y,r,w,z,m,n=112):
    for j in range(n):
        face([(x+h*cos(t*tau/n),y+h*sin(t*tau/n)) for h,t in [(r,j),(r+w,j),(r+w,j+1),(r,j+1)]],z,m)
grid=Image.new('L',(4800,4000));pen=ImageDraw.Draw(grid)
avoid=Image.new('L',grid.size);brush=ImageDraw.Draw(avoid)
def xy(p):return (round((p[0]+1200)*2),round((p[1]+500)*2))
def block(Q,solid=True):
    pts=list(map(xy,Q));brush.polygon(pts,fill=255)
    if solid:pen.polygon(pts,fill=255)
def clear(Q):pen.polygon(list(map(xy,Q)),fill=0)
def rock(x,y,w,d,a=0):block(rect(x,y,w,d,a))
def pad(x,y,w,d,z=.05,m=stone,a=0):
    q=rect(x,y,w,d,a);face(q,z,m);block(q,False)
def tree(x,y,h=10,k='tree',z=.015):
    if h>4 and abs(x)<48 and ((-58<y<1 or (abs(x)<19 and 134<y<152)) if gz else -238<y<-188):return
    if h>4 and not gz and 115<x<167 and 104<y<155:return
    g.tree(x,y,z,h,k)
def path(Q,w=7,auto=False,row=False,z=None):
    if z==None:z=.026 if auto else .042
    for l,(P,T) in enumerate(zip(Q,Q[1:])):
        x,y=P;X,Y=T;L=hypot(X-x,Y-y);c=(X-x)/L;s=(Y-y)/L;a=atan2(s,c)
        def pt(t,d):return (x+c*t-s*d,y+s*t+c*d)
        def strip(w,d,h,m,l=L,o=L/2):face(rect(*pt(o,d),l,w,a),h,m)
        strip(w+2.4,0,z-.005,dark if auto else stone)
        strip(w,0,z,roadm if auto else dark)
        block(rect(*pt(L/2,0),L+5,w+7,a),False)
        if l:disc(x,y,w/2,z+.001,roadm if auto else dark,20)
        for i in [-1,1]:
            strip(.12,i*(w*.5-.35),z+.006,line)
            if row:
                for t in range(6,int(L)-3,11):tree(*pt(t,i*(w*.5+2.6)),u(8,13))
        if auto:
            for t in range(4,int(L)-3,9):strip(.16,0,z+.007,line,3,t)
def group(x,y,w,d,n,a=0,code='',style=0,detail=False):
    # Facades are built in local coordinates, including both short ends.
    h=n*3.8+1.1
    def point(i,j):return x+i*cos(a)-j*sin(a),y+i*sin(a)+j*cos(a)
    def B(i,j,z,W,D,H,m,t=0):b(*point(i,j),z,W,D,H,m,a+t)
    wall=[brick,ochre,pale,white][style]
    rock(x,y,w+1,d+1,a);pad(x,y,w+8,d+9,.035,stone,a)
    B(0,0,h/2,w,d,h,wall)
    B(0,0,h+.23,w+1.8,d+1.8,.52,white)
    B(0,0,h+.54,w-1,d-1,.22,metal)
    for sign in [-1,1]:
        B(0,sign*(d/2-.26),h+.86,w,.36,.86,wall)
        B(sign*(w/2-.26),0,h+.86,.36,d,.86,wall)
    for j in [-.3,.23]:
        B(j*w,0,h+2,7,6,3,wall);B(j*w,0,h+3.55,7.6,6.6,.24,white)
        for i in range(4):B(j*w-2+i*1.45,-3.1,h+1.86,1.1,.3,1.5,steel)
    for j in range(4):
        B(-w*.12+2.7*j,d*.24,h+1.01,2,2.4,.85,white)
        pole(*point(-w*.12+2.7*j,d*.24),.1,.83,steel,h+1.45)
    for k in range(4):
        t=k*pi/2;W,D=(w,d) if not k%2 else (d,w)
        def F(i,j,z,ww,dd,hh,m):
            v=-D/2-j
            B(i*cos(t)-v*sin(t),i*sin(t)+v*cos(t),z,ww,dd,hh,m,t)
        bays=max(3,int(W/3.9));step=(W-3)/bays
        F(0,.02,h*.5,W-3,.12,h-.85,glass)
        for f in range(n):
            z=3.8*f
            F(0,.15,z+.58,W,.43,1.28,wall)
            F(0,.35,z+1.18,W+.22,.63,.16,white)
            if detail or (style==3 and not k%2):
                F(0,.13,z+3.21,W-2,.11,.105,metal)
                if style==3:
                    F(0,.65,z+.25,W,1.35,.23,white)
                    for q in range(3):F(0,1.24,z+.68+.28*q,W,.06,.065,steel)
        for j in range(bays+1):
            i=(j-bays/2)*step
            F(i,.27,h*.5,.52 if j%3 else .86,.68,h,white if style==2 or (gz and j%3==0) else wall)
            if j==bays:continue
            F(i+step/2,.12,h*.5,.09,.18,h-.4,metal)
            if detail:
                for f in range(n):
                    F(i+step*.5,.085,3.8*f+2.43,step-.6,.035,2.31,R.choice([sky,glass,glass,black]))
                    F(i+step*.25,.122,3.8*f+2.47,.07,.1,2.4,steel)
                    if style==3:
                        F(i+1,.58,3.8*f+1.6,.95,.5,.68,white)
                        F(i+1,.84,3.8*f+1.6,.7,.03,.55,steel)
        if not k:
            if detail:
                # Alternating sunshades and sliding panes on the courtyard side.
                for j in range(bays):
                    u0=(j+.5-bays/2)*step
                    for f in range(1,n):
                        if (j*7+f*5+int(x))%9==1:
                            for m in range(5):
                                F(u0,.31,3.8*f+3.66-m*.148,step-.74,.11,.11,pale)
                        if (j+f)%3==0:
                            F(u0+.69,.32,3.8*f+2.23,.11,.3,2.19,white)
            F(0,1.7,4.05,12,4,.44,white)
            F(0,1.7,4.35,12.3,4.3,.19,steel)
            F(0,.7,1.98,9,.16,3.87,glass)
            for i in range(-4,5):F(i,.8,1.85,.088,.17,3.72,metal)
            for i in [-5,5]:
                X,Y=point(i,-d/2-3.35)
                pole(X,Y,4,.24,white);rock(X,Y,.54,.54)
            if detail:
                for i in [-3,-1,1,3]:
                    F(i,.92,1.35,.042,.105,.88,metal)
                    F(i+.12,.92,1.35,.042,.105,.88,metal)
                for i in range(-4,5):F(i,1.92,3.81,.39,1.98,.06,metal)
    if code and a==0:
        depth=1.38 if style==3 else .92
        b(x-w/2+3.1,y-d/2-depth*.5,h-4.6,6,depth,6.5,wall)
        text(code,x-w/2+3.1,y-d/2-depth-.001,h-4.6,1.68,steel if style>=2 else white,style='latin')
def blocks(cells):
    for cell in cells:group(*cell)
def flags(x,y,count=3):
    for i in range(count):
        X=x+4.4*(i-count//2);h=17+(i==count//2)*2
        pole(X,y,h,.098);pole(X,y,.44,.32,stone);g.ball((X,y,h),(.16,)*3,gold)
        def pt(k,j):return (X-.28*k,y+.24*sin(.93*k+j*.24),h-.44-j*1.74-.047*k+.13*sin(.43*k+j*.34))
        for k in range(10):g.face([pt(k,0),pt(k+1,0),pt(k+1,1),pt(k,1)],red if i==count//2 else white)
        rock(X,y,.66,.66)
def fence(Q):
    for (x,y),(X,Y) in zip(Q,Q[1:]):
        n=ceil(hypot(x-X,y-Y)/2.3)
        for i in range(n+1):pole(x+(X-x)*i/n,y+(Y-y)*i/n,1.19,.046,steel)
        for z in (.32,.62,.92,1.18):beam((x,y,z),(X,Y,z),.047 if z>1 else .02,wood if z>1 else steel)
        pen.line([xy((x,y)),xy((X,Y))],fill=255,width=2)
def streetlife(x,y,s,cycles=0):
    lamp,bike,bench,bin_pair,drain,lid,colors=street.build(g)
    if not (y==233.5 and x in (191,217)):pad(x,y+2,3.6,13.5,.073,stone)
    lamp(x,y,s);bench(x,y-3,s);bin_pair(x,y+2)
    rock(x+.18*s,y-1,1.08,7)
    lid(x-s*1.33,y+1);drain(x-s*.83,y-2)
    if cycles:
        for t in [-1,1]:
            b(x+t*1.14,y+4.5+cycles*.416,.078,.064,cycles*.83+.23,.009,line)
        for i in range(cycles+1):b(x,y+4.54+i*.83,.078,2.32,.061,.009,line)
    for k in range(cycles):
        bike(x,y+5+k*.83,u(-.25,.32),colors[k%5]);rock(x,y+5+k*.83,2,.71)
def bed(x,y,w,d):
    b(x,y,.23,w,d,.45,stone);b(x,y,.47,w-.37,d-.37,.11,grass);rock(x,y,w,d)
    for j in range(int(w*d*1.4)):
        tree(x+u(.32-w/2,w/2-.32),y+u(.32-d/2,d/2-.32),u(.4,.76),'flower' if j%3 else 'bush',.51)
def sign(x,y,t,label):
    pole(x,y,3.05,.074,steel);rock(x,y,.24,.24)
    for j,s in enumerate((t,label)):
        z=2.74-j*.63
        b(x,y-.14,z,2.8,.14,.59,jade);b(x,y-.215,z-.267,2.77,.03,.028,gold)
        arrow=s[-1] if s[-1] in '↑→' else ''
        label=s[:-1].rstrip() if arrow else s
        text(label,x-(.21 if arrow else 0),y-.2102,z+.016,.335,white,style='latin' if label.isascii() else 'bold')
        if arrow:
            shape=[(-.156,-.032),(.023,-.032),(.023,-.106),(.168,0),(.023,.106),(.023,.032),(-.156,.032)]
            g.face([(x+.91+(dx if arrow=='→' else -dz),y-.212,z+.016+(dz if arrow=='→' else dx)) for dx,dz in shape],white)
def gate(y):
    pad(0,y,89,38,.062)
    for s in [-1,1]:
        for i in range(5):
            x=(7+i*3)*s;pole(x,y,.93,.135,steel);pole(x,y,.09,.14,gold,.73);rock(x,y,.31,.31)
        x=30*s
        b(x,y,1.64,17,5.2,3.28,glass)
        b(x,y,3.64,21,8,.72,white);b(x,y,4.1,21.5,8.5,.21,brick)
        rock(x,y,17,5.2)
        for j in range(-4,5):b(x+j*2,y-2.63,1.62,.17,.17,3.3,metal)
        for j in [-1,1]:b(x+j*8.54,y,1.72,.88,6,3.44,brick)
        bed(x,y-8,21,2.4)
        for i in range(7):tree(s*(43+i*6),y,u(9,12),'palm')
    front=y-6.285
    if gz:
        b(-29,y-5.7,1.31,23,1.17,2.62,mat('南门 · 赭石','80412d'))
        b(-29,y-5.7,2.69,23.04,1.19,.14,stone)
        rock(-29,y-5.7,23,1.17)
        silver=mat('南门 · 银字','e0e5e4')
        emblem(-38.88,front,1.80,1.03,silver)
        text('华南理工大学广州国际校区',-32.27,front,1.80,.94,silver,'bold')
        text('GUANGZHOU INTERNATIONAL CAMPUS,',-26.10+typework.width('GUANGZHOU INTERNATIONAL CAMPUS,',.308,'sans')/2,front,2.009,.308,silver,'sans')
        text('SOUTH CHINA UNIVERSITY OF TECHNOLOGY',-26.10+typework.width('SOUTH CHINA UNIVERSITY OF TECHNOLOGY',.308,'sans')/2,front,1.59,.308,silver,'sans')
    else:
        # Pale name stone, with a flat inscription face and tapering shoulders.
        outline=[(-3.85,.12),(3.82,.12),(4.16,1.10),(4.08,2.87),(3.64,3.24),
                 (2.04,3.86),(.41,4.23),(-1.14,4.12),(-2.59,3.74),(-3.84,3.17),(-4.15,2.56),(-4.08,1.21)]
        n=len(outline)
        verts=[(-29+x*s,front+d,2.12+(z-2.12)*s) for d,s in [(0,1),(.55,1.08),(1.85,.82)] for x,z in outline]
        sides=[(a+i,a+n+i,a+n+(i+1)%n,a+(i+1)%n) for a in (0,n) for i in range(n)]
        g.mesh(verts,[tuple(range(n)),tuple(reversed(range(2*n,3*n)))]+sides,mat('南门 · 黄蜡石','cdbba4'))
        rock(-29,y-5.37,9,1.9)
        text('华南理工大学',-29,front,2.17,1.13,mat('南门 · 朱红题字','d2261b'))
    pad(0,y-25,98,30,.058,stone)
    for i in [-1,1]:
        for j in range(6):b(i*(8+j*2),y-22,.067,.84,6,.013,white)
    sign(6.2,y+7.8,'图书馆 ↑','礼仪广场 ↑' if gz else '中心广场 ↑')
pitches=[]
def sports(x,y,scale=1):
    # World Athletics 400 m track. The measuring line sits 0.30 m off the kerb.
    pitches.append((x,y,50*scale,90*scale))
    half=42.195
    lane=1.22
    pad(x,y,101*scale,181*scale,.033,grass)
    for r,m,z in [(46.85,sand,.088),(36.5,grass,.095)]:
        pts=[(x+scale*r*cos(i*pi/48),y+scale*(s*half+r*sin(i*pi/48))) for s,start in [(1,0),(-1,48)] for i in range(start,start+49)]
        face(pts,z,m)
    for j in range(9):
        r=36.5+lane*j
        for s in (-1,1):
            b(x+s*r*scale,y,.102,.054,2*half*scale,.008,line)
            for i in range(48):
                face([(x+scale*t*cos(k*pi/48),y+scale*s*(half+t*sin(k*pi/48))) for t,k in [(r,i),(r+.055,i),(r+.055,i+1),(r,i+1)]],.103,line)
    for side in [-1,1]:
        b(x+41.38*side*scale,y-34*scale,.111,9.76*scale,.085,.012,white)
        for i in range(8):
            lane_x=x+side*(36.5+lane*(i+.5))*scale
            for j in range(3):b(lane_x,y+(31+j*.34)*scale,.11,.4*scale,.085,.01,gold)
    for j in range(7):pad(x,y+(j-3)*14*scale,63*scale,7*scale,.104,lawn)
    for s in (-1,1):
        for q in [-1,1]:
            X=x+54*s*scale;Y=y+63*q*scale
            pole(X,Y,24,.19);b(X,Y,24,5,.5,2.5,steel)
            for i in range(6):
                for j in range(3):b(X+i*.79-1.98,Y-.27,23.22+j*.79,.68,.15,.63,white)
            pole(x+3.66*q*scale,y+49*s*scale,2.44,.07,white)
        b(x+s*31.5*scale,y,.117,.15,98*scale,.02,line)
        b(x,y+s*49*scale,.117,63*scale,.15,.02,line)
        b(x,y+s*49*scale,2.44,7.4*scale,.13,.13,white)
        b(x,y+s*33*scale,.117,40*scale,.15,.02,line)
        for k in [-1,1]:b(x+k*20*scale,y+s*41*scale,.117,.15,16*scale,.02,line)
        # Tapered nets, rear supports and base rails.
        def net(q,z):return x+q*scale,y+s*(50.96-.50*z)*scale,z+.117
        for q in (-3.66,3.66):
            beam(net(q,0),net(q,2.31),.036,white)
            for j in range(12):
                z=j*.21;beam(net(q,z),(x+q*scale,y+s*49*scale,z+.117),.011,white)
        for i in range(33):
            q=-3.66+7.32*i/32
            beam(net(q,0),net(q,2.31),.009,white)
        for j in range(12):beam(net(-3.66,j*.21),net(3.66,j*.21),.009,white)
        for q in [-1,1]:
            pole(x+q*31.5*scale,y+s*49*scale,1.67,.026,white)
            g.face([(x+q*31.5*scale,y+s*49*scale,h) for h in (1.33,1.68)]+[(x+q*31.5*scale+.45,y+s*49*scale+.1,1.48)],red)
    b(x,y,.117,63*scale,.15,.02,line);ring(x,y,9.15*scale,.13,.123,line)
def gym(x,y):
    group(x,y,84,119,4,0,'',2)
    for j in range(12):
        X=x+(j-5.5)*7.5
        for k in range(16):
            def pt(i):return X,y+(i-8)*8,18+8*cos((i-8)*pi/16)
            P=pt(k);Q=pt(k+1)
            g.face([(X+a,Y,Z) for a,(_,Y,Z) in [(-3.76,P),(3.76,P),(3.76,Q),(-3.76,Q)]],metal)
            beam(P,Q,.15,white)
    b(x,y-60.01,12.9,10,.34,2.1,steel)
    for j,t in enumerate('体育馆'):text(t,x+2.1*(j-1),y-60.181,12.9,1.37,white,style='bold')
def steps(y0,y1,h,w):
    n=ceil(h/.15)
    for j in range(n):
        l=y0+(y1-y0)*j/n
        b(0,(l+y1)/2,(j+1)*h/n-.077,w,y1-l,.154,stone if j%4 else white)
    for i in [-1,1]:
        x=i*w/2
        for j in range(16):
            t=j/15;pole(x,y0+t*(y1-y0),1.03,.046,steel,t*h)
        for z in [.42,.72,1.03]:beam((x,y0,z),(x,y1,h+z),.052,metal)
        pen.line([xy((x,y0)),xy((x,y1))],fill=255,width=2)
    rock(0,y1+.2,w,.4)
def doors(x,y,z,n):
    b(x,y,z+2.1,n*1.54,.19,4.2,glass)
    for i in range(n+1):
        X=x+(i-n/2)*1.54
        b(X,y-.12,z+2.1,.095,.17,4.2,metal)
        if i<n:
            X+=.23 if i%2 else 1.31
            pole(X,y-.31,1,.034,metal,z+1)
            for h in (1.12,1.88):beam((X,y-.13,z+h),(X,y-.32,z+h),.028,metal)
    b(x,y-.14,z+3.2,n*1.54,.12,.11,metal)

def wing():
    # Continuous curved gallery. Radius measured in the model plane.
    pad(0,297,187,100,.047)
    sandstone=mat('图书馆 · 暖赭石','bf8568')
    reveal=mat('图书馆 · 阴影石材','85503e')
    def pt(t,r,z):return (r*sin(t),165+r*cos(t),z)
    def strip(t,T,r,R,z,Z,m):
        g.face([pt(t,r,z),pt(T,r,z),pt(T,R,Z),pt(t,R,Z)],m)
    for j in range(-40,40):
        t=j*.017;T=t+.017
        block([pt(t,137,0)[:2],pt(T,137,0)[:2],pt(T,163,0)[:2],pt(t,163,0)[:2]])
        strip(t,T,137,137,0,35,glass)
        # Glazed apron and projected mullions beneath the curved reading rooms.
        if abs(j+.5)>=10:
            strip(t,T,136.88,136.88,.29,5.85,sky if j%6 else glass)
            strip(t,T,136.63,136.63,.08,.35,stone)
            strip(t,T,136.69,136.69,3.72,3.84,metal)
            b(*pt(t,136.7,3),.14,.41,6,steel,-t)
            b(*pt(t+.0085,136.7,3),.062,.28,5.86,metal,-t)
        strip(t,T,163,163,0,35,pale)
        strip(t,T,127,164,35,35,white);strip(t,T,127,127,34.1,35.45,ochre)
        strip(t,T,127,164,34.1,34.1,white)
        strip(t,T,129,137,6,6,white)
        if j%4==0 and abs(j)>=12:
            X,Y=pt(t,130,0)[:2]
            pole(X,Y,34,.58,white);rock(X,Y,1.16,1.16)
            pole(*pt(t,130,0)[:2],.5,.76,stone)
        if j%4==0 and abs(j)<12:pole(*pt(t,130,0)[:2],4.28,.58,white,30)
        for f in range(7):
            z=6+4*f
            strip(t,T,162.8,163.5,z,z,stone);strip(t,T,163.1,163.1,z+.2,z+2.94,sky)
            if f==6 or (abs(j+.5)<8 and f<2):continue
            strip(t,T,131,131,z,z+4,sky if j%4 else glass)
            strip(t,T,129,129,z,z+1.34,sandstone)
            b(*pt(t+.008,128.98,z+2),.033,.062,3.97,reveal,-t)
            strip(t+.008,T,128.9,130.99,z+1.39,z+1.39,pale)
            strip(t+.008,T,130.81,130.81,z+3.34,z+3.43,metal)
            strip(t,T,129,131,z+1.34,z+1.34,white)
            strip(t,T,129,131,z,z,pale)
            strip(t,t+.008,129,129,z+1.33,z+4.01,sandstone)
            for q in (t,t+.008):
                g.face([pt(q,r,h) for r,h in [(129,z+1.33),(131,z+1.33),(131,z+4),(129,z+4)]],pale)
            b(*pt(t+.012,130.84,z+2.7),.12,.3,2.69,metal,-t)
            strip(t,T,128.97,128.97,z+.69,z+.72,brick)
        if j%2==0:pole(*pt(t,129.4,0)[:2],1.12,.038,metal,30)
        for z in (30.34,30.72,31.12):
            strip(t,T,129.4,129.4,z,z+.056,metal)
        strip(t,T,127,127,34.19,34.28,reveal)
        if j%8==0:
            b(*pt(t,150,36.7),7.4,9,3.4,white,-t)
            for i in range(6):b(*pt(t,150+i-2.5,38.5),6.9,.55,.31,steel,-t)
    for s in [-1,1]:
        b(*pt(s*.68,146,17.45),3,36,35,ochre,-s*.68)
        b(*pt(s*.64,147,5.61),13,30,.75,ochre,-s*.64)
        for j in range(4):
            pole(*pt(s*(.6+j*.026),130,0)[:2],5.5,.39,white)
        b(21*s,289,7.7,2.7,24,15.4,ochre);rock(21*s,289,2.7,24)
        for dy in (279,290,297):pole(14*s,dy,15,.68,white)
        bed(s*17,270,9,3)
        for j in range(6):
            if s<0 and j in (3,4):continue
            X=s*(28+j*9);Y=279-j*j*1.12
            tree(X,Y,10+j%3)
            b(X,Y,.19,3.9,3.9,.36,stone);b(X,Y,.39,3.55,3.55,.08,grass)
    b(0,289,15.45,45,26,1.18,ochre)
    b(0,288,14.78,40,24,.24,white)
    for x in range(-18,19,2):b(x,288,14.6,.12,22,.23,metal)
    b(0,296,1.59,39,12,3.18,stone);doors(0,290,3.18,14)
    rock(0,296,39,12)
    steps(271,290,3.18,23)
    # The tall lobby used to open into a void above the doors.
    b(0,290.21,11.01,39.2,.32,7.36,glass)
    for side in (-1,1):
        b(side*15.2,290.24,5.28,8.84,.36,4.21,sky)
        for j in range(7):
            X=side*(11.0+j*1.38)
            b(X,290,5.3,.13,.23,4.21,metal)
        for j in range(10):
            pole(side*12.6,270.7+j*2.1,1.12,.045,metal,3.18)
        for z in (3.54,3.86,4.27):beam((side*12.6,270.6,z),(side*12.6,290,z),.042,metal)
        for j in range(14):
            z=1.03+j*1.02
            b(side*21,276.95,z,2.7,.11,.029,reveal)
    for j in range(-12,13):b(j*1.54,289.98,11.01,.103,.23,7.36,metal)
    for z in (7.37,9.14,11.0,12.8):b(0,289.97,z,39.21,.22,.12,metal)
    for i in range(-16,17):b(i*1.31,275.98,15.45,.028,.06,1.17,reveal)
    # The glazed entrance is unlettered in the university's front elevation photo.
    for i in range(22):
        y=271+19*i/22
        b(0,y+.092,.154+i*3.18/22,22.84,.115,.018,pale)
    for s in (-1,1):
        for j in range(5):
            X=s*(8+j*1.5)
            for i in range(6):pole(X,266+i*.3,.026,.043,gold,.065)
    for s in [-1,1]:
        b(s*16,280,1.59,7,20,3.18,dark);rock(s*16,280,7,20)
    b(-57,284,17.86,12,22,35.72,sandstone);rock(-57,284,12,22)
    # Custom cast 圖書館 on the west tower, traced in a square grid from the
    # SCUT University Town photo b4875d4c-f39a-4fa6-a996-20bdcb830451.jpg.
    cr=bpy.data.curves.new('大学城 · 圖書館','CURVE')
    cr.dimensions='2D';cr.fill_mode='BOTH';cr.extrude=.065;cr.bevel_depth=.008;cr.bevel_resolution=1
    def stroke(row,*paths):
        for path in paths:
            sp=cr.splines.new('POLY');sp.points.add(len(path)//2-1);sp.use_cyclic_u=True
            for p,x,y in zip(sp.points,path[::2],path[1::2]):p.co=((x-50)*.028,31.13-row*3.59+(50-y)*.028,0,1)
    def counter(x,y,X,Y):return (x,y,x,Y,X,Y,X,y)
    stroke(0,(0,0,100,0,100,94,99,97,96,99,93,100,0,100),counter(17,10,83,90))
    stroke(0,(22,15,78,15,78,26,77,29,74,31,59,31,59,36,78,36,78,42,59,42,59,47,
              78,47,78,79,77,82,74,84,22,84,22,47,41,47,41,42,22,42,22,36,41,36,41,31,22,31),
           counter(39,20,61,26),counter(36,53,64,78))
    stroke(0,(40,59,60,59,60,70,59,72,57,73,40,73),counter(47,64,53,68))
    stroke(1,(4,3,41,3,41,0,59,0,59,3,97,3,97,15,100,15,100,22,97,22,97,29,96,32,93,34,
              59,34,59,39,98,39,98,46,59,46,59,51,100,51,100,58,0,58,0,51,41,51,41,46,
              2,46,2,39,41,39,41,34,4,34,4,27,41,27,41,22,0,22,0,15,41,15,41,10,4,10),
           counter(59,10,80,15),counter(59,22,80,27))
    stroke(1,(1,64,99,64,99,94,98,97,95,99,92,100,1,100),counter(19,71,81,78),counter(19,85,81,93))
    stroke(2,(5,0,40,0,42,14,46,20,46,31,42,31,42,69,41,72,38,74,17,74,17,87,26,87,26,80,
              42,80,42,93,41,97,38,99,34,100,1,100,1,31,0,31,0,20,3,14),
           counter(17,11,28,17),counter(14,27,31,33),counter(17,43,27,49),counter(17,58,27,64))
    stroke(2,(49,5,66,5,66,0,83,0,83,5,100,5,100,22,83,22,83,17,66,17,66,22,49,22))
    stroke(2,(51,27,97,27,97,53,96,56,93,58,67,58,67,67,97,67,97,94,96,97,93,99,90,100,51,100),
           counter(67,38,81,47),counter(67,78,81,88))
    ob=bpy.data.objects.new('西塔题字',cr);sc.collection.objects.link(ob);bpy.context.view_layer.update()
    me=ob.to_mesh()
    g.mesh([(-57+v.co.x,272.965-v.co.z,v.co.y) for v in me.vertices],[tuple(p.vertices) for p in me.polygons],gold)
    ob.to_mesh_clear();bpy.data.objects.remove(ob,do_unlink=True);bpy.data.curves.remove(cr)
    for i in range(17):b(-57,272.978,1+i*2,12,.05,.04,brick)
    for i in range(9):b(-62+i*1.25,272.98,17.85,.037,.05,35.7,brick)
    for x in (-9,9):
        for y in [278,285]:b(x,y,14.4,2,1,.16,gold)
def crown():
    # The steel facade inclines 29 degrees from vertical on all four sides.
    # Keep the pedestrian entrance at y=266 and the first landing at 5.64 m.
    # Construction report: https://news.scut.edu.cn/2023/1211/c160a48064/page.htm
    Y=310
    z0=9.94;rise=21.75;zt=z0+rise;spread=tan(radians(29))
    half=44+spread*rise
    pad(0,Y,135,132,.047)
    b(0,Y,z0/2,88,88,z0,steel);rock(0,Y,88,88)
    # Lower windows, recessed foyers and a continuous narrow fascia.
    for s in (-1,1):
        b(0,Y+s*44.09,7.65,88,.16,4.6,glass)
        b(s*44.09,Y,5,0.16,88,9.94,glass)
        for i in range(-22,23):
            if abs(i)>6:b(i*2,Y+s*44.21,7.72,.095,.13,4.46,metal)
            b(s*44.21,Y+i*2,5,.13,.115,9.94,metal)
        for z in (4.15,5.62,9.73):b(s*44.23,Y,z,.24,88,.24,metal)
        b(0,Y+s*44.23,9.73,88,.24,.24,metal)
        b(0,Y+s*44.21,2.71,87,.18,5.42,dark)
        if s==1:
            for x in (-28,0,28):
                b(x,Y+44.37,2.1,13,.28,4.2,glass)
                for j in range(9):b(x+(j-4)*1.52,Y+44.56,2.09,.11,.16,4.18,metal)
                b(x,Y+46,4.53,15,4,.36,white)
    # Paired curtain wall wings. Glass, joints and shading fins share a slope.
    ox=mat('斜格栅 · 赤陶铝板','b1492a')
    slat=mat('斜格栅 · 背面','7d3320')
    pane=mat('玻璃 · 反射','385662')
    for side in (-1,1):
        for east in (False,True):
            def P(x,z,d=0):
                r=side*(44+spread*(z-z0)+d)
                return (r,Y+x,z) if east else (x,Y+r,z)
            def sloped(a,c,h,H,d,m):
                g.face([P(x+spread*(z-z0)*(1 if x>=0 else -1),z,d)
                        for x,z in ((a,h),(c,h),(c,H),(a,H))],m)
            for signum in (-1,1):
                # Grid of split glazing covers the zones between the fins.
                edge=5.3
                bays=17 if not east else 19
                gap=(44-edge)/bays
                for j in range(bays):
                    x=signum*(edge+j*gap);end=x+signum*gap
                    for k in range(4):
                        z=z0+rise*k/4;Z=z+rise/4
                        sloped(x,end,z,Z,0,[glass,pane,glass,sky][(j+3*k)%4])
                        sloped(x,end,z,z+.53,.045,steel)
                        sloped(x,end,z+.53,z+.68,.052,metal)
                        sloped(x,end,Z-.17,Z,.05,steel)
                    def fin(z,l=0,d=0):return P(x+signum*spread*(z-z0)+l,z,d)
                    for l in (-.225,.225):
                        g.face([fin(z,l,d) for z,d in [(z0,0),(zt,0),(zt,1.24),(z0,1.24)]],slat)
                    g.face([fin(z,l,1.24) for z,l in [(z0,-.225),(zt,-.225),(zt,.225),(z0,.225)]],ox)
                    for jh in range(1,10):
                        h=z0+rise*jh/10
                        beam(fin(h,-.23,1.25),fin(h,.23,1.25),.013,steel)
                # Close the corner where perpendicular facades meet.
                for dz in (0,.135):
                    beam(P(44*signum,z0,dz),P(half*signum,zt,dz),.25,ox)
            # Recessed central glazing. Dark floor tracery and slender mullions.
            for j in range(-11,12):
                X=j*1.52
                if east:b(side*44.38,Y+X,(zt+z0)/2,.14,.067,rise,metal)
                else:b(X,Y+side*44.38,(zt+z0)/2,.067,.14,rise,metal)
            for j in range(4):
                z=z0+(j+.5)*rise/4
                gl=glass if j%2 else pane
                for h,H,m in ((z,rise/4,gl),(z+rise/4,.48,steel),(z+rise/4+.32,.10,metal),(z-rise/8,rise/4-.06,sky)):
                    back=44.23 if m==gl else 44.31
                    if east:b(side*back,Y,h,.067,35,H,m)
                    else:b(0,Y+side*back,h,35,.067,H,m)
                if east:b(side*44.15,Y,z,.055,35,rise/4*2,glass)
                else:b(0,Y+side*44.15,z,35,.055,rise/4*2,glass)
                if not east:
                    b(0,Y+side*(44+spread*(z-z0)*.5),z+.5,10+2*spread*(z-z0),spread*(z-z0),.51,steel)
                    b(0,Y+side*(44+spread*(z-z0)),z+.45,10+2*spread*(z-z0),.31,.22,metal)
            if not east:
                for a in (-1,1):
                    beam(P(5.1*a,z0,1.22),P((5.1+spread*rise)*a,zt,1.22),.23,white)
    # 32.2 m glazed clerestory with 27 steel cross beams and standing seams.
    b(0,Y,zt+.04,114,114,.62,white)
    b(0,Y,zt+.49,32.2,94,.18,sky)
    for i in range(27):
        y=Y+(i-13)*3.59
        b(0,y,zt+.73,32.2,.26,.47,metal)
        b(0,y+.12,zt+.96,32.2,.48,.07,white)
    for i in range(-5,6):b(i*3.19,Y,zt+.68,.09,94,.16,steel)
    for s in (-1,1):
        b(0,Y+s*57,zt+.17,115,1.1,1.27,ox)
        b(s*57,Y,zt+.17,1.1,114,1.27,ox)
        for k in range(10):
            for j in range(19):
                X=s*(18.99+k*3.77);yy=Y+(j-9)*5.65
                b(X,yy,zt+.64,3.47,5.33,.29,glass)
                b(X,yy,zt+.79,.047,5.33,.027,metal)
        # Continuous planted embankment, set back from the sloped handrail.
        ya=222.;yb=265.84
        def bank(x,y):return (x*s,y,.037+5.603*(y-ya)/(yb-ya))
        for j in range(8):
            x=13.04+j*4.9
            g.face([bank(X,y) for X,y in [(x,ya),(x+4.9,ya),(x+4.9,yb),(x,yb)]],grass if j%2 else lawn)
            if j and j%2==0:
                for y in (229+3*(j%3),244+j,260):
                    X,Y0,z=bank(x+.73*sin(y),y)
                    tree(X,Y0,u(3.5,6.3),'tree',z)
                    for a in range(6):
                        X,Y0,z=bank(x+1.8*cos(a),y+1.46*sin(a));tree(X,Y0,.97,'bush',z)
        for x in (13.04,52.24):
            g.face([bank(x,ya),bank(x,yb),(s*x,yb,0)],stone)
        b(32.64*s,265.91,2.82,39.2,.22,5.64,stone)
        rock(32.64*s,244,39.2,44)
        b(48.1*s,266.1,2.82,8.2,.4,5.64,dark)
        for i in range(10):
            pole(s*(13.2+3.4*i),yb,1.09,.041,metal,5.64)
        for z in (5.96,6.33,6.73):beam((s*13.2,yb,z),(s*43.8,yb,z),.044,metal)
        flags(23*s,190)
        bed(33*s,215,11,2.4)
    doors(0,265.68,5.64,16);steps(222,265.6,5.64,25.75)
    b(0,265.51,9.86,26,.66,.73,steel)
    # E3 has an unlettered canopy and a narrow blue directory beside the doors.
    b(11.55,265.32,6.91,1.06,.2,2.54,steel)
    b(11.55,265.21,6.97,.92,.032,2.27,mat('E3 · 导览蓝','215992'))
    text('E3',11.55,265.193,7.71,.36,white,style='latin')
    text('图书馆',11.55,265.193,7.31,.216,white,style='bold')
    text('LIBRARY',11.55,265.193,7.07,.091,white,style='latin')
    for i in range(-11,12):
        b(i,265.47,6.93,.054,.023,.095,pale)
def waterway():
    def ctr(x):return 475+9*sin(x/69)+13*sin(x/149)
    def hw(x):return 25+27*exp(-((x+287)/85)**2)+5*cos(x/74)
    def bank(x,s,d=0):return (x,ctr(x)+s*(hw(x)+d))
    for x in range(-633,449,6):
        Q=[bank(x,-1),bank(x+6,-1),bank(x+6,1),bank(x,1)]
        face(Q,.066,water);block(Q)
        for s in (-1,1):
            q=[bank(i,s,d) for i,d in [(x,0),(x+6,0),(x+6,8),(x,8)]]
            face(q,.083,stone);block(q,False)
            if min(abs(x-t) for t in [-449,-231,0,232])<14:continue
            if x%12==-3%12:tree(*bank(x,s,12),u(7,13))
            if abs(x)<175:
                for j in range(6):
                    X,Y=bank(x+j,s,-u(.1,1.4))
                    for k in range(7):beam((X,Y,.052),(X+u(-.35,.35),Y+u(-.35,.35),u(.3,1.18)),.022,grass)
    for X in [-449,-231,0,232]:
        y=ctr(X);d=hw(X)+8;w=15 if X==0 else 13
        pad(X,y,w,d*2,.186,wood if X==0 else dark);clear(rect(X,y,w-1,d*2))
        for j in [-1,1]:
            x=X+j*w/2;fence([(x,y-d),(x,y+d)])
            b(x,y,.178,.34,d*2,.33,white)
            for k in range(-3,4):
                pole(x,y+k*d/4,1.64,.153,stone);pole(x,y+k*d/4,.16,.18,gold,1.64)
        if X==0:
            for i in range(int(d*6)):b(0,y-d+i/3,.187,14.9,.014,.005,steel)
            for s in [-1,1]:streetlife(s*10,y-d-3,s)
    for s in (-1,1):
        for k in range(7):
            x=s*(26+k*12)
            for edge in (-1,1):
                X,y=bank(x,edge,6.92)
                pole(X,y,1.12,.083,steel)
                pole(X,y,.14,.088,gold,1.12)
                rock(X,y,.23,.23)
        for j in range(17):
            x=s*(15+7*j)
            if j%3==0:tree(x,ctr(x)-hw(x)-15,9,'palm')
    lilies([(t,ctr(t)-hw(t)+u(2,7)) for t in range(-49,50) if abs(t)>11])
def lilies(Q):
    for x,y in Q:
        for j in range(4):
            X=x+u(-.76,.76);Y=y+u(-.67,.67)
            disc(X,Y,u(.13,.29),.081+j*.002,leaf,11,.86)
        if u(0,1)<.42:
            pole(x,y,.22,.018,grass)
            for j in range(10):
                a=tau*j/10
                g.face([(x,y,.21),(x+.08*cos(a-.46),y+.08*sin(a-.46),.25),(x+.15*cos(a),y+.15*sin(a),.36),(x+.08*cos(a+.46),y+.08*sin(a+.46),.25)],pink)
def pond():
    # Irregular elongated lake beside the A teaching blocks.
    Q=[]
    for j in range(144):
        t=tau*j/144;v=51*cos(t)*(1+.12*sin(t*5));w=118*sin(t)
        Q.append((280+v*.54+w*.84,285-v*.84+w*.54))
    face(Q,.067,water);block(Q)
    for j,(x,y) in enumerate(Q):
        X,Y=Q[j-1];V=(280+(x-280)*1.079,285+(y-285)*1.079);W=(280+(X-280)*1.079,285+(Y-285)*1.079)
        face([(x,y),(X,Y),W,V],.083,stone)
        if j%4==0:
            X=280+(x-280)*1.19;Y=285+(y-285)*1.19
            if not (X<200 and (Y<216 or 228<Y<245)):tree(X,Y,u(7,12))
        for i in range(4):
            A=x+(X-x)*i/4;B=y+(Y-y)*i/4
            for k in range(5):beam((A,B,.063),(A+u(-.4,.4),B+u(-.35,.35),u(.36,1.26)),.018,grass)
    lilies([(i,257+u(-8,9)) for i in range(208,245)])
    pad(205,237,34,15,.156,wood);clear(rect(205,237,34,15))
    # Connect the previously isolated deck to the shore at x=177.
    pad(164,237,41,6,.091,stone)
    pad(178,237,21,4.8,.156,wood)
    clear(rect(177,237,24,4.8))
    for side in (-1,1):
        fence([(168,237+side*2.4),(188,237+side*2.4),(188,237+side*7.5),(222,237+side*7.5)])
        for i in range(6):
            x=168+i*4
            b(x,237+side*2.39,.68,.19,.21,1.36,wood)
            b(x,237+side*2.39,1.38,.25,.25,.06,metal)
    for i in range(50):b(168+i*.4,237,.159,.017,4.8,.007,steel)
    fence([(222,229.5),(222,244.5)])
    for i in range(82):b(188+i*.41,237,.159,.017,15,.007,steel)
    for x in (191,217):streetlife(x,233.5,1)
    for x in (194,214):
        b(x,241,.545,3.18,.68,.14,wood)
        for dx in (-1.1,1.1):
            b(x+dx,241,.32,.18,.53,.35,steel)
            for dy in (-.22,.22):pole(x+dx,241+dy,.02,.02,metal,.615)
        rock(x,241,3.18,.68)
    sign(163,241,'人工湖 →','教学楼 ↑')
    for x in (175,182,191,204,216):
        for y in (232,242) if x>183 else (235,239):
            for j in range(5):
                X=x+j*.37
                pole(X,y,.02,.026,metal,.16)
def avenue(y1,y2):
    pad(0,(y1+y2)*.5,13,y2-y1,.075,stone)
    for s in (-1,1):
        X=s*7
        b(X,(y1+y2)/2,.071,1.1,y2-y1,.038,dark)
        for i in range(y1+4,y2,10):
            tree(s*12,i,u(9,13),'palm')
            for j in range(5):tree(s*10.4,i-4.5+1.95*j,u(.7,1.4),'bush')
        for y in range(y1+12,y2-6,28):streetlife(s*8.7,y,s,4 if y==y1+12 else 0)
        for i in range(y1+2,y2,5):
            b(s*6.1,i,.077,.16,4.83,.01,white)
            b(s*6.1,i,.082,.45,.18,.01,white)
        for i in range(320):
            x=u(4.2,7.2)*s;y=u(y1,y2);a=u(0,tau)
            face(rect(x,y,u(.06,.18),.043,a),.1,R.choice([lawn,wood,ochre]))
def grounds():
    # A low, tree-framed horizon beyond the walkable area.
    face(rect(0,400,6600,6200),-.044,grass)
    face(boundary,.001,lawn)
    for i in range(370):
        a=u(0,tau);r=u(920,1860)
        x=cx+cos(a)*r;y=cy+sin(a)*r;h=u(14,92)
        if not gz and -445<y<-262:continue
        w=u(22,61);d=u(20,46);b(x,y,h/2,w,d,h,R.choice([pale,metal,white,dark]))
        b(x,y,h+.44,w+1,d+1,.91,stone)
        for j in range(3,int(h),5):b(x,y,j,w+.26,d+.26,1.7,sky)
    path(boundary+[boundary[0]],12,True,True)

def international():
    grounds()
    for y,L in [(142,-792),(403,-605),(557,-530),(796,-377)]:
        path([(L,y),(362,y)],12,True,True)
    for x,y1,y2 in [(-676,5,185),(-550,7,326),(-426,5,391),(-253,5,402),(-112,5,405),(114,5,405),(237,6,404),(-229,563,795),(-98,558,957),(91,558,956),(226,567,957)]:
        path([(x,y1),(x,y2)],11,True,True)
    for x in (-449,-231,232):
        path([(x,402),(x,557)],10,True,False)
    for y in (236,325):path([(-415,y),(-107,y)],5)
    for y in (245,328):path([(111,y),(354,y)],5)
    gate(0);avenue(20,132)
    for s in [-1,1]:
        for x in (32,77):
            for y in (43,98,187):pad(s*x,y,38,45,.023,grass)
            path([(s*x,7),(s*x,229)],3)
        for y in (69,119,164,210):path([(0,y),(s*112,y)],4,z=.048)
        for y in range(30,220,10):tree(89*s,y,u(9,14))
        for y in range(28,202,24):tree(s*62,y,u(8,11),'palm')
        path([(s*73,209),(s*73,388),(0,388)],6)
    # Connect the library's north forecourt to the central river crossing.
    pad(0,398,16,86,.069)
    for s in (-1,1):
        pad(s*30,370,60,9,.058,stone)
        for y in range(373,401,9):tree(s*11,y,9,'palm')
        for y in range(371,430,6):
            if 395<y<414:continue
            b(6.63*s,y,.42,.17,.17,.74,steel)
            b(6.63*s,y,.8,.18,.18,.08,gold)
        pad(s*59,316,9,134,.062,stone)
        pad(s*32,381,63,10,.061,dark)
        pad(s*58,239,9,63,.062,stone)
    pad(0,178,24,90,.07)
    for s in (-1,1):
        for j in range(26):
            X=s*(6+j%2*3);y=158+j*2.4
            b(X,y,.078,.108,2.16,.016,dark)
        for j in range(9):
            for t in (-1,1):
                b(s*17+t*1.6,158+j*7,.12,2.97,6.78,.24,grass)
        for j in range(8):
            b(s*57,165+j*7,.152,1.4,6.61,.304,stone)
            tree(s*57,165+j*7,u(7.1,9.9))
        for i in range(11):
            b(s*5.2,161+i*5.5,.34,.22,.22,.61,steel)
            b(s*5.2,161+i*5.5,.66,.22,.22,.08,gold)
            rock(s*5.2,161+i*5.5,.28,.28)
    pad(0,152,184,9,.072)
    disc(0,153,18,.076,stone);ring(0,153,15,.75,.078,dark)
    for s in [-1,1]:
        streetlife(43*s,192,s)
    flush('校园 · 礼仪广场与南门')
    crown();flush('图书馆 · 知识之冠')
    waterway();flush('水岸 · 曲水与步桥')
    for side in [-1,1]:
        L='D' if side<0 else 'F'
        for i in [0,1]:
            x=side*(145+i*62)
            group(x,75,49,98,7,0,L+'1' if not i else '',0,True)
            for j in range(3):group(x,190+j*88,50,47,6 if j!=2 else 5,0,L+('2' if not j else '3') if not i else '',0,True)
            for y in (234,322):
                b(x,y,7.7,7,42,3.8,glass);b(x,y,9.68,7.5,42,.38,white)
                for j in (-1,1):
                    for k in range(-8,9):
                        b(x+j*3.52,y+k*2.38,7.65,.12,.12,3.77,metal)
                    b(x+j*3.52,y,6.43,.21,42,.13,white)
        for y in (190,278,366):
            b(176*side,y,11,14,5,4.5,glass)
            b(176*side,y,13.42,14,5.5,.38,white)
            b(176*side,y,8.66,14,5.5,.36,pale)
            for j in range(7):
                for s in (-1,1):
                    b((170+j*2)*side,y+s*2.53,11,.14,.14,4.6,white)
        for i in range(3):streetlife(side*131,155+88*i,side,3 if i==1 else 0)
    sign(-126,252,'公共实验楼','D3 ↑')
    for s in (-1,1):
        for j in range(3):
            pad(s*177,159+j*88,111,12,.056,stone)
            for i in range(10):
                X=s*(123+11*i);y=156+j*88
                b(X,y,.065,.25,11,.023,dark)
        pad(s*176,280,10,229,.066,stone)
    # Open brick arcades with recessed soffits, between the teaching blocks.
    for s in (-1,1):
        X=176*s
        for Y in (186,274,362):
            for t in (-1,1):
                x=X+t*4.72
                for j in range(7):
                    y=Y-21+j*7
                    b(x,y,2.87,1.01,1.17,5.74,brick)
                    b(x,y,.43,1.31,1.52,.86,pale);rock(x,y,1.24,1.43)
                    b(x,y,4.27,1.25,1.45,.23,white)
                    if j==6:continue
                    for k in range(14):
                        def A(i,side):
                            a=i*pi/14
                            return (x+side*.52,y+3.5+2.95*cos(a),4.24+2.2*sin(a))
                        for side in [-1,1]:
                            P=A(k,side);Q=A(k+1,side)
                            g.face([P,Q,(*Q[:2],6.69),(*P[:2],6.69)],brick)
                            beam(P,Q,.086,pale)
                        g.face([A(k,-1),A(k+1,-1),A(k+1,1),A(k,1)],pale)
                    b(X,y+3.5,6.82,11,7,.29,white)
                    b(X,y+3.5,6.57,.56,1.66,.24,gold)
                b(x,Y,7.23,1.25,43,.57,brick)
                b(x,Y,7.57,1.35,43,.13,pale)

    flush('校园 · 公共教学与实验楼')
    for i,x in enumerate([-732,-614,-488,-382,-295,299]):
        code=['A2','B1','B1','C1','C1','G1'][i]
        for j in range(2):group(x,38+j*62,68 if i!=5 else 94,39,6+i%3,0,code if j==0 else '',i%3)
    for i in range(3):
        for j,x in enumerate([-382,-300,298]):
            group(x,189+87*i,66 if j<2 else 98,48,6+i,0,('C' if j<2 else 'G')+str(2+i),j,False)
    sports(-481,266,.98);sports(-606,283,.72)
    gym(-173,885);sports(-40,887)
    for x in [-334,-261,-169,146,284]:
        for j in range(3):
            group(x,595+j*78,57 if x<0 else 64 if x!=284 else 83,35,10+j,0,('D5' if x<0 else 'F5') if not j else '',3,j==0)
    for x in [153,286]:
        for j in range(2):group(x,839+78*j,79,44,6,0,'F6' if not j else '',1)
    group(0,742,143,46,6,0,'E5',0,True)
    for s in [-1,1]:
        group(56*s,654,31,118,6,0,'',0,True)
        path([(s*33,560),(s*33,714)],5,False,True)
        for i in range(9):pole(s*18,584+i*5,8,.48,white)
        b(s*18,604,8,3.5,46,.46,white)
        bed(s*24,582,7,3)
    # Recessed arch in front of the innovation courtyard.
    for s in (-1,1):
        b(s*13,714,14.8,9,11,29.6,brick);rock(s*13,714,9,11)
        for j in range(3):b(s*(10.6+j*2.54),708.43,14,1.41,.28,23,glass)
        b(13*s,708.21,27.6,9,.4,.48,white)
    for j in range(40):
        def arch(k,y,r=8.5):return (r*cos(k*pi/40),y,12+r*sin(k*pi/40))
        P=arch(j,708.5);Q=arch(j+1,708.5)
        g.face([P,Q,(*Q[:2],29.6),(*P[:2],29.6)],brick)
        g.face([P,Q,arch(j+1,719),arch(j,719)],pale)
        g.face([arch(j,708.44),arch(j+1,708.44),arch(j+1,708.44,9.25),arch(j,708.44,9.25)],ochre)
        beam(arch(j,708.38,9.31),arch(j+1,708.38,9.31),.15,white)
    b(0,714,29.83,36,13,.55,white)
    # The centre is a venue inside E5. Keep its name at visitor level.
    b(9.26,708.36,1.85,1.42,.30,3.7,steel)
    text('E5',9.26,708.209,3.08,.49,white,style='latin')
    text('双创中心',9.26,708.209,2.46,.269,white,style='bold')
    pad(0,634,70,164,.052);disc(0,640,28,.061,grass);ring(0,640,28,1,.062,white)
    path([(0,515),(0,717)],8,z=.069)
    for i in range(16):tree(26*cos(i*pi/8+.16),640+26*sin(i*pi/8+.16),8,'palm')
    for i in range(4):group(-466+i*17,584+i*54,50,27,9,0,'A4' if not i else '',3)
    flush('校园 · 学院街区与北岸书院')
def town():
    grounds()
    face(rect(0,-370,3600,144),.037,water);block(rect(0,-370,3600,144))
    streets=[
        [(-348,-216),(-348,7),(-243,206),(-244,444),(-244,505)],
        [(-201,-216),(-201,125),(-201,206)],
        [(-59,-216),(-59,30),(-62,90),(-98,157),(-100,353),(-100,443)],
        [(69,-216),(69,83),(96,148),(96,213),(96,245)],
        [(-243,205),(-98,205)],
        [(-348,125),(-81,125)],
        [(69,127),(97,127),(204,127),(205,180),(270,186),(392,217),(468,253),(585,292),(715,329)],
        [(206,126),(207,32)],
        [(96,225),(140,225),(153,227)],
        [(-244,443),(-100,443),(-22,385),(90,382),(97,462),(97,539)],
        [(97,539),(223,539),(237,550),(344,550),(405,506),(405,458),(498,458),(535,423),(547,326)],
        [(224,540),(224,453),(269,443),(327,454),(405,458)],
        [(247,443),(243,400),(282,383),(402,382),(468,382),(535,423)],
        [(-334,504),(-244,504),(-110,512),(87,539),(97,539)],
        [(-320,504),(-319,792),(3,793),(386,767),(513,753)],
        [(-319,654),(1,654)], [(-120,513),(-120,790)],
        [(-20,523),(-20,792)],[(0,793),(0,587),(126,587),(128,792)],
        [(128,652),(335,653),(422,679),(541,703)],
        [(335,653),(335,556)],[(224,653),(224,772)],[(417,677),(417,742)],
        [(-318,834),(262,834),(398,797)]
    ]
    for Q in streets:path(Q,10,True,False)
    for y in [-98,-20,58]:
        path([(-245,y),(-60,y)],6,True)
        path([(70,y),(203,y)],6,True)
    for y in (-178,-102,-24,54):
        path([(-196,y),(-58,y)],3)
        path([(67,y),(205,y)],3)
    # The boulevard crosses the blocks without crossing the circular forecourt.
    for x,y0,y1 in [(-236,224,425),(-107,231,394),(102,397,524),(121,598,773),
                    (-311,515,780),(-13,555,777),(-194,-187,116)]:
        for y in range(y0,y1,12):tree(x,y,u(8,12))
    for y in (500,546):
        for x in range(-212,80,14):tree(x,y,u(8,13))
    gate(-188);avenue(-167,103)
    for s in [-1,1]:
        for y in range(-155,108,46):path([(s*15,y),(s*60,y)],4)
        path([(31*s,-171),(31*s,121)],5,False,True)
    pad(0,193,167,174,.047)
    disc(0,193,86,.057,stone)
    for j,r in enumerate((16,17,31,46,62,63,74,80,85)):ring(0,193,r,.52,.062+j*.0004,dark)
    for i in range(48):
        a=tau*i/48
        face([(r*cos(t),193+r*sin(t)) for t,r in [(a,17),(a,85),(a+.004,85),(a+.004,17)]],.069,dark)
    disc(0,193,15.9,.07,dark);disc(0,193,14.4,.075,stone)
    for s in [-1,1]:
        for i in range(11):
            t=(i-5)*.162;X=79*s*cos(t);Y=193+79*sin(t)
            tree(X,Y,u(9,14))
            if i%2==0:bed(X,Y,5,3)
        flags(s*23.5,238);streetlife(s*26,254,s,4);streetlife(s*44,147,s)
        for i in range(9):pole(s*(8+i*2),228,.7,.13,metal)
    flush('校园 · 正南门与中心广场')
    wing();flush('图书馆 · 弧廊与门庭')
    pond();flush('人工湖 · 亲水木台')
    # The teaching axis turns away from the river at the circular plaza.
    a=.59
    for i in range(3):
        x=131+68*i;y=308+46*i
        group(x,y,64,30,5,a,'',2,True)
        X=x+12;Y=y-18
        b(X,Y,5,5,3,10,ochre);rock(X,Y,5,3)
        text('A'+str(i+1),X,Y-1.501,7.8,1.58,white,style='latin')
        streetlife(X-11,Y-8,1,5)
        if i<2:
            b(x+34,y+23,7.7,28,6,4.4,glass,a)
            b(x+34,y+23,10,28,6.5,.36,white,a)
    path([(89,228),(105,251),(144,277),(203,316),(255,350),(296,378),(334,388)],5,z=.059)
    path([(136,268),(149,252),(153,237)],4,z=.061)
    path([(95,352),(169,396),(223,425)],4,z=.061)
    for i in range(3):
        X=131+68*i;Y=308+46*i
        pad(X+12,Y-19,69,16,.055,stone,.59)
        for j in range(-4,5):
            x=X+j*6.6*cos(.59)+11;y=Y+j*6.6*sin(.59)-17
            pole(x,y,4.12,.27,white)
            b(x,y,4.26,6.64,7,.39,white,.59)
            for k in range(8):b(x+(k-3.5)*.67*cos(.59),y+(k-3.5)*.67*sin(.59),4.64,.24,7.1,.42,wood,.59)
    sign(128,260,'A1 教学楼','人工湖 →')
    for x in (-10,10):
        for y in (128,162,219):
            for j in range(8):
                pole(x+j*.16,y,.031,.03,gold,.077)
    for s in (-1,1):
        for y in (-115,-69,-23,23,69):
            for j in range(8):
                pole(12*s,y+j*.36,.017,.064,metal,.069)
    for i in range(2):group(374+i*82,428,63,33,6,0,'A'+str(4+i),2,True)
    group(148,182,77,53,3,0,'',1,True)
    b(149,181,13.45,84,59,.9,white)
    # 2014 SCUT Alumni and Foundation's Publication, no. 4, back cover.
    pad(148,137,48,35,.051)
    b(158.28,153.15,9.05,3.84,4.9,18.1,ochre);rock(158.28,153.15,3.84,4.9)
    b(157.45,150.65,16.67,2.16,.14,.63,glass)
    for j,t in enumerate('學術大講堂'):text(t,157.65,150.699,14.59-j*1.065,.945,white,style='bold')
    for s in (-1,1):
        for i in range(7):
            x=148+s*(8+4.5*i)
            b(x,154.47,6.7,.66,2.25,13.4,white)
            rock(x,154.47,.72,2.3)
            b(x,153.17,5.96,.44,.42,11.92,ochre)
        for i in range(3):bed(148+s*(14+8*i),148,6,1.8)
    for i in range(4):
        for j in range(2):
            x=(-123 if j else 136)+u(-4,4);y=-148+78*i
            group(x,y,86,36,5+i%2,0,'B'+str(i*2+j+1),1 if j else 2,i>=2)
            for k in (-1,1):group(x+34*k,y+28,17,21,5+i%2,0,'',1 if j else 2)
    for i in range(3):group(290+i*114,139+i*37,88,35,5,0,'B'+str(9+i),2,True)
    group(-279,-66,87,65,7,0,'B12',1)
    for x in (-275,-243):
        path([(x,-115),(x,-99)],5)
    for x in (-190,190):
        for y in [-142,-64,14,92]:
            tree(x,y,10,'palm')
    flush('校园 · 教学长廊与学院')
    sports(-170,332);sports(62,687,.82)
    gym(158,458)
    pad(278,510,70,58,.05,stone)
    for i in range(2):
        x=261+i*34;pad(x,510,26,50,.068,water);rock(x,510,26,50)
        for k in range(9):b(x-10+k*2.5,510,.08,.08,50,.045,white)
    for i in range(4):
        for j in range(4):
            x=[-267,-175,-68,53][i];y=568+58*j
            if i==3 and j>=1:continue
            if i==3:y=561
            group(x,y,64,23,7,0,'C'+str(i*4+j+1),3,j==0)
    for i in range(4):
        for j in range(2):group(175+i*94,710+j*86,65,31,6+i%3,0,'',3)
    for i in range(6):group(-258+i*90,871,68,36,7,0,'',3)
    # Stepped seating, shelter, white court fencing and a pool deck.
    for i in range(6):
        x=-226-i*1.08
        b(x,333,.22*(i+1),1.09,74,.44*(i+1),stone)
        for j in range(6):b(x+.13,304+j*11.6,.44*(i+1)+.11,.41,10.7,.18,jade if i%2 else metal)
    rock(-228.7,333,6.6,74)
    for j in range(9):
        y=297+9*j
        pole(-232,y,7,.19,white);beam((-232,y,5.1),(-225,y,7.63),.109,white)
        beam((-233,y,6.86),(-222,y,7.88),.17,steel)
    g.face([(x,y,z) for x,z,y in [(-233,7,296),(-222,8,296),(-222,8,370),(-233,7,370)]],metal)
    for x in [261,295]:
        for j in range(10):
            X=x+(j-4.5)*2.5
            for y in (484,536):
                b(X,y,.23,.37,.37,.47,white);b(X,y,.51,.57,.57,.11,sky)
            for yy in range(486,535,4):beam((X-1.25,yy,.11),(X-1.25,yy+4,.11),.048,line if yy%8==2 else red)
    for y in (477,543):
        path([(226,y),(336,y)],3)
    group(584,664,80,40,9,0,'',2)
    for x,y in [(514,569),(637,430)]:
        for j in range(19):
            r=87-j*4.1
            disc(x,y,r,1+j*1.2,grass,42,.81)
            g.cyl((x,y,-.2),(x,y,.98+j*1.2),r,lawn,42)
            for k in range(16):
                t=u(0,tau);tree(x+cos(t)*(r-2),y+sin(t)*(r-2),u(8,15),'tree',.95+j*1.2)
        rock(x,y,174,174)
    flush('校园 · 体育馆与生活区')
if gz:
    cx,cy=-190,455
    boundary=[(-842,-10),(378,-10),(378,990),(-202,987),(-368,875),(-559,480),(-840,12)]
    international()
else:
    cx,cy=95,381
    boundary=[(-416,-216),(224,-216),(227,41),(563,153),(790,385),(790,551),(626,727),(387,914),(-273,954),(-409,763)]
    town()
# Keep the trees outside paths, structures and water.
# Remove street trees through buildings, sidewalks on bridges and playing fields.
keepout=grid.filter(ImageFilter.MaxFilter(5))
def planted(t):
    x,y,z,h,k,*_=t
    if z>.30 or h<3:return True
    if any(abs(x-X)<W and abs(y-Y)<D for X,Y,W,D in pitches):return False
    return not keepout.getpixel(xy((x,y)))
trees[:]=[t for t in trees if planted(t)]
forbidden=avoid.filter(ImageFilter.MaxFilter(9))
for i in range(16500):
    x=u(cx-910,cx+910);y=u(cy-748,cy+746)
    if not gz and (y< -270 or abs(x)<99 and 99<y<342):continue
    if gz and (abs(x)<82 and 0<y<415 or abs(x)<36 and 400<y<760):continue
    if forbidden.getpixel(xy((x,y))):continue
    tree(x,y,u(7,16),'grove')
for i in range(7):
    key='grove' if i<3 else 'tree' if i<6 else 'palm'
    seed=i%3
    trees.append((cx-794,cy+45*i,0,11,key,seed,0))
for x,y,z,h,*_ in trees:
    if h>4: rock(x,y,.56,.56)
variants={};coords={}
for kind,seed in sorted(set((t[4],t[5]) for t in trees)):
    for lod in ([2] if kind=='grove' else [0,1,2]):
        key=kind+str(seed)+str(lod);o=G();forest.build(o,kind,seed,lod)
        variants[key]=o.flush(key,isTree=True)
co=collection('岭南草木')
for x,y,z,h,kind,seed,a in trees:
    lod=2 if kind=='grove' or abs(x)>320 else 0 if abs(x)<34 and y<300 else 1
    key=kind+str(seed);ob=bpy.data.objects.new(key,variants[key+str(lod)])
    co.objects.link(ob);ob.location=(x,y,z);ob.scale=(h/10,)*3;ob.rotation_euler.z=a
    coords.setdefault(key,[]).append((x,y,z,h/10,cos(a),sin(a)))
for key,ls in coords.items():data['pos'+key]=np.asarray(ls,'f')
places=([['礼仪广场',0,131,0,.112],['南门',-19,-31,-.38,.015],['E3 图书馆',0,184,0,.178],['红砖拱廊',-176,167,.052,.115],['曲水步桥',0,428,0,.025],['滨水花园',-16,441,-1.24,.035],['双创中心',0,606,0,.115],['运动场',-81,850,.105,.012],['全校鸟瞰',-190,-339,0,-1.035,1200]] if gz else
 [['中心广场',0,185,0,.146],['正南门',-21,-214,-.38,.038],['棕榈大道',0,-133,0,.07],['图书馆',0,238,0,.226],['A1 教学楼',121,259,.28,.19],['人工湖',204,235,.82,.045],['学术大讲堂',142,117,.15,.147],['运动场',-209,282,.17,.023],['全校鸟瞰',107,-415,0,-1.043,1240]])
co=collection('漫游机位')
for i,(label,x,y,a,t,*height) in enumerate(places):
    cd=bpy.data.cameras.new(label);cam=bpy.data.objects.new(label,cd);co.objects.link(cam)
    cam.location=(x,y,height[0] if height else 1.84)
    cam.rotation_euler=Vector((sin(a)*cos(t),cos(a)*cos(t),sin(t))).to_track_quat('-Z','Y').to_euler()
    cd.clip_end=6500;cd.lens=20 if height else 21
    if not i:sc.camera=cam
    sc.timeline_markers.new(label,frame=i+1).camera=cam
sc.frame_end=len(places)
bpy.data.texts.new('About').write('Unofficial SCUT campus walk | Geezer565 · CC BY 4.0 for original art. Interpretive exterior model.')
for f in list(bpy.data.fonts):
    if f.users==0 and f.filepath and f.filepath!='<builtin>':bpy.data.fonts.remove(f)
for f in list(bpy.data.fonts):
    if f.filepath and f.filepath!='<builtin>':bpy.data.fonts.remove(f,do_unlink=True)
typework.cameras(name,bpy,collection,Vector)
bpy.context.preferences.filepaths.file_preview_type="NONE"
sc.frame_set(1)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            sp=area.spaces.active;sp.clip_end=6500;sp.region_3d.view_perspective='CAMERA';sp.overlay.show_overlays=False;sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO';sp.shading.show_cavity=True
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str((out/(name+'.blend')).resolve()),compress=True)
print('Saved',len(trees),flush=True)
grid=grid.filter(ImageFilter.MaxFilter(3))
for label,x,y,*_ in places:print(label,grid.getpixel(xy((x,y))))
(out/(name+'-places.json')).write_text(json.dumps([[name+str(i),*p] for i,p in enumerate(places)],ensure_ascii=False),'utf8')
pack(data,boundary,grid,name)
