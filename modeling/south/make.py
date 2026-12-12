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
def sports(cx,cy,scale=1,yaw=0,stand=False):
    # Local +Y follows the pitch, yaw clockwise from the campus axis.
    c=cos(yaw);sn=sin(yaw)
    def p(u,v,z):return (cx+c*u+sn*v,cy-sn*u+c*v,z)
    def box(u,v,z,w,d,h,m):b(*p(u,v,z),w,d,h,m,-yaw)
    def bar(A,B,r,m):beam(p(*A),p(*B),r,m)
    def post(u,v,h,r,m=metal):pole(*p(u,v,0)[:2],h,r,m)
    def surface(vertices,m):g.face([p(*v) for v in vertices],m)
    def flat(points,z,m):surface([(u,v,z) for u,v in points],m)
    def stripe(u,v,w,d,z,m):pad(*p(u,v,0)[:2],w,d,z,m,-yaw)
    x=y=0
    # World Athletics 400 m geometry. Only the subsidiary grounds are scaled.
    half=42.195;lane=1.22
    pitches.append((cx,cy,51*scale,91*scale,c,sn))
    # Round ends keep the grass verge clear of the perimeter streets.
    verge=[p(50.5*scale*cos(j*pi/48),scale*(sign*half+50.5*sin(j*pi/48)),.033)
           for sign,start in ((1,0),(-1,48)) for j in range(start,start+49)]
    g.face(verge,grass)
    block([(a,b_) for a,b_,_ in verge],False)
    for r,m,z in [(46.85,sand,.088),(36.5,grass,.095)]:
        pts=[(x+scale*r*cos(i*pi/48),y+scale*(s*half+r*sin(i*pi/48))) for s,start in [(1,0),(-1,48)] for i in range(start,start+49)]
        flat(pts,z,m)
    for j in range(9):
        r=36.5+lane*j
        for s in (-1,1):
            box(x+s*r*scale,y,.102,.054,2*half*scale,.008,line)
            for i in range(48):
                flat([(x+scale*t*cos(k*pi/48),y+scale*s*(half+t*sin(k*pi/48))) for t,k in [(r,i),(r+.055,i),(r+.055,i+1),(r,i+1)]],.103,line)
    for side in [-1,1]:
        box(x+41.38*side*scale,y-34*scale,.111,9.76*scale,.085,.012,white)
        for i in range(8):
            lane_x=x+side*(36.5+lane*(i+.5))*scale
            for j in range(3):box(lane_x,y+(31+j*.34)*scale,.11,.4*scale,.085,.01,gold)
    for j in range(7):stripe(x,y+(j-3)*14*scale,63*scale,7*scale,.104,lawn)
    for s in (-1,1):
        for q in [-1,1]:
            X=x+54*s*scale;Y=y+63*q*scale
            post(X,Y,24,.19);box(X,Y,24,5,.5,2.5,steel)
            for i in range(6):
                for j in range(3):box(X+i*.79-1.98,Y-.27,23.22+j*.79,.68,.15,.63,white)
            post(x+3.66*q*scale,y+49*s*scale,2.44,.07,white)
        box(x+s*31.5*scale,y,.117,.15,98*scale,.02,line)
        box(x,y+s*49*scale,.117,63*scale,.15,.02,line)
        box(x,y+s*49*scale,2.44,7.4*scale,.13,.13,white)
        box(x,y+s*33*scale,.117,40*scale,.15,.02,line)
        for k in [-1,1]:box(x+k*20*scale,y+s*41*scale,.117,.15,16*scale,.02,line)
        # Tapered nets, rear supports and base rails.
        def net(q,z):return x+q*scale,y+s*(50.96-.50*z)*scale,z+.117
        for q in (-3.66,3.66):
            bar(net(q,0),net(q,2.31),.036,white)
            for j in range(12):
                z=j*.21;bar(net(q,z),(x+q*scale,y+s*49*scale,z+.117),.011,white)
        for i in range(33):
            q=-3.66+7.32*i/32
            bar(net(q,0),net(q,2.31),.009,white)
        for j in range(12):bar(net(-3.66,j*.21),net(3.66,j*.21),.009,white)
        for q in [-1,1]:
            post(x+q*31.5*scale,y+s*49*scale,1.67,.026,white)
            surface([(x+q*31.5*scale,y+s*49*scale,h) for h in (1.33,1.68)]+[(x+q*31.5*scale+.45,y+s*49*scale+.1,1.48)],red)
    box(x,y,.117,63*scale,.15,.02,line);ring(cx,cy,9.15*scale,.13,.123,line)
    if not stand:return
    # West-side spectator shelter and six terraced rows aligned with lane eight.
    stripe(-55,0,14.3,86,.042,stone)
    for i in range(6):
        u=-52.6-1.08*i;z=.44*(i+1)
        box(u,0,z/2,1.09,74,z,stone)
        for j in range(6):
            v=(j-2.5)*11.65
            box(u+.13,v,z+.11,.42,10.65,.18,jade if i%2 else metal)
            box(u-.15,v,z+.32,.09,10.65,.36,jade)
    rock(*p(-55.3,0,0)[:2],6.56,74,-yaw)
    for j in range(9):
        v=-36+9*j
        post(-59.1,v,7,.19,white)
        bar((-59.1,v,5.1),(-52.15,v,7.65),.109,white)
        bar((-60.1,v,6.86),(-49.1,v,7.88),.17,steel)
        rock(*p(-59.1,v,0)[:2],.5,.5)
    surface([(-60.1,-37,7),(-49.1,-37,8),(-49.1,37,8),(-60.1,37,7)],metal)
    for j in range(6):
        u=-60.1+2.2*j;z=7.04+.2*j
        bar((u,-37,z),(u,37,z),.082,white)
def gym(x,y,width=84,depth=119):
    group(x,y,width,depth,4,0,'',2)
    panel=(width+6)/12
    front=y-depth/2
    for j in range(12):
        X=x+(j-5.5)*panel
        for k in range(16):
            def pt(i):return X,y+(i-8)*(depth+9)/16,18+8*cos((i-8)*pi/16)
            P=pt(k);Q=pt(k+1)
            g.face([(X+a,Y,Z) for a,(_,Y,Z) in [(-panel/2,P),(panel/2,P),(panel/2,Q),(-panel/2,Q)]],metal)
            beam(P,Q,.15,white)
    # Close the side reveals.
    for side in (-1,1):
        u=x+side*(width*.5+.71)
        for j in range(16):
            y1=y+(j-8)*(depth+9)/16;y2=y1+(depth+9)/16
            h1=18+8*cos((j-8)*pi/16);h2=18+8*cos((j-7)*pi/16)
            g.face([(u,y1,17),(u,y2,17),(u,y2,h2),(u,y1,h1)],metal)
            b(u,y1,8.67,.68,.38,17.34,white)
    b(x,front-.84,5,31,5,.36,white)
    b(x,front-.86,5.29,31.8,5.2,.23,steel)
    b(x,front-.51,12.9,10,.34,2.1,steel)
    for j,t in enumerate('体育馆'):text(t,x+2.1*(j-1),front-.681,12.9,1.37,white,style='bold')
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

def town_plaza():
    # Tim Wu's 2022 plaza view shows the circular lawn, sculpture and three poles.
    pad(0,193,164,171,.046)
    terracotta=mat('广场 · 花岗砖 · 桃砂','c49981')
    granite=mat('广场 · 花岗砖 · 暖灰','a7a29c')
    slate=mat('广场 · 花岗砖 · 青灰','788183')
    joint=mat('广场 · 灰色嵌条','c4c3b8')
    turf=mat('grass · 中心圆坪','537637')
    rose=mat('中心广场 · 红心','cc1d34')
    # Alternating fan-shaped paving courses; no duplicate coplanar surfaces.
    def p(r,a,z):return r*cos(a),193+r*sin(a),z
    radii=[0,13.2,14.05,16.2,28.3,31.5,41.6,44.4,56.3,58.1,67.8,70.2,79.4]
    colors=[turf,white,terracotta,granite,terracotta,slate,terracotta,granite,
            terracotta,slate,terracotta,granite]
    def span(r,R,a,t,z,m):
        g.face([p(r,a,z),p(R,a,z),p(R,t,z),p(r,t,z)],m)
    disc(0,193,13.2,.162,turf,180)
    for j in range(180):
        a=j*tau/180;t=(j+1)*tau/180
        for i in range(1,len(colors)):
            ri,ro=radii[i:i+2]
            span(ri,ro,a,t,.175 if i==1 else .07,colors[i])
        g.face([p(14.05,a,.075),p(14.05,t,.075),p(14.05,t,.175),p(14.05,a,.175)],stone)
    for i in (2,3,4,5,6,7,8,9,10,11):
        ring(0,193,radii[i]-.052,.104,.084,dark,180)
    for i in range(24):
        a=tau*i/24
        for ri,ro in [(16.25,28.2),(31.57,41.54),(44.45,56.23),(58.15,67.73),(70.25,79.37)]:
            half=.28 if i%3 else .48
            g.face([p(r,a+s*half/r,.09) for r,s in [(ri,-1),(ro,-1),(ro,1),(ri,1)]],joint)
            g.face([p(r,a+s*.027/r,.093) for r,s in [(ri,-1),(ro,-1),(ro,1),(ri,1)]],dark)
    # Modest freestanding I-heart-SCUT sign, including the back and returns.
    y=192.6
    b(0,y,.225,8.52,.68,.135,steel)
    b(-3.83,y,1.04,.36,.42,1.51,white)
    g.text('SCUT',(1.404,y+.21,1.04),1.76,white,.42,style='latin')
    points=[]
    for i in range(96):
        a=tau*i/96
        points.append((-2.48+.057*16*sin(a)**3,1.23+.055*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))))
    heart=[(x,y+d,z) for d in (-.21,.21) for x,z in points]
    faces=[tuple(reversed(range(96))),tuple(range(96,192))]
    faces.extend((i,(i+1)%96,(i+1)%96+96,i+96) for i in range(96))
    g.mesh(heart,faces,rose)
    b(-2.48,y,.347,.18,.27,.24,rose)
    rock(0,y,8.52,.66)
    # One bank of flagpoles on the approach, south of the lawn.
    for j in range(3):b(0,151,.124+j*.103,13-j*.77,3.65-j*.67,.108,stone if j<2 else white)
    flags(0,151)
    for x in (-4.4,0,4.4):
        pole(x,151,.28,.31,metal,.38)
        pole(x,151,.084,.34,steel,.655)
    # Planter rows are staggered to preserve the view to the west inscription.
    for side in [-1,1]:
        for i in range(-6,7):
            a=i*.205;x=side*72*cos(a);y=193+72*sin(a)
            if x<0 and abs(x+53.5)<9 and y>222:continue
            b(x,y,.24,4.8,4.8,.43,dark,a*side)
            b(x,y,.475,5.05,5.05,.11,stone,a*side)
            b(x,y,.55,4.43,4.43,.12,grass,a*side)
            rock(x,y,4.85,4.85,a*side)
            tree(x,y,u(8,12),'tree',.61)
            for j in range(14):
                tree(x+1.76*cos(tau*j/14),y+1.76*sin(tau*j/14),u(.60,1.04),'bush',.61)
        for x,y in [(48,150),(54,167),(57,185),(57,203),(53,221),(46,236)]:
            X=side*x
            b(X,y,.34,3.6,3.6,.58,stone);b(X,y,.71,3.24,3.24,.34,grass)
            rock(X,y,3.6,3.6)
            tree(X,y,u(5.4,7.1),'tree',.88)
        streetlife(side*34,249,side,4)
        streetlife(side*42,142,side)
        for i in range(7):
            x=side*(9+i*2.5)
            pole(x,225,.72,.105,steel);pole(x,225,.055,.111,gold,.62);rock(x,225,.22,.22)

def wing():
    # Main elevation and asymmetric wings from the plaza and side photographs.
    pad(0,302,180,90,.048)
    sandstone=mat('图书馆 · 暖赭石','ba8069')
    reveal=mat('图书馆 · 阴影石材','704738')
    pane=mat('图书馆 · 阴影玻璃','192937')
    lintel=mat('图书馆 · 砂岩侧面','c7967f')
    ash=mat('图书馆 · 铝镁板','bdc7cb')
    def pt(t,r,z):return (r*sin(t),193+r*cos(t),z)
    def strip(t,T,r,R,z,Z,m):
        g.face([pt(t,r,z),pt(T,r,z),pt(T,R,Z),pt(t,R,Z)],m)
    def jamb(t,r,R,z,Z,m):
        g.face([pt(t,r,z),pt(t,R,z),pt(t,R,Z),pt(t,r,Z)],m)
    # Five courses of deeply recessed slit windows. A double-height recess
    # replaces four bays at the east end of the curve.
    for j in range(-20,25):
        t=j*.023;T=t+.023;mid=t+.0115
        block([pt(t,108,0)[:2],pt(T,108,0)[:2],pt(T,137,0)[:2],pt(t,137,0)[:2]])
        strip(t,T,108,108,.05,35,glass)
        strip(t,T,137,137,.05,35,sandstone)
        strip(t,T,99.8,138,35.7,35.7,white)
        strip(t,T,99.8,99.8,34.88,35.71,sandstone)
        strip(t,T,99.8,138,34.88,34.88,white)
        strip(t,T,138,138,34.88,35.7,metal)
        strip(t,T,101,108,6.85,6.85,white)
        strip(t,T,101,108,30.12,30.12,stone)
        if abs(j+.5)>7:
            strip(t,T,107.95,107.95,.4,6.84,sky if j%4 else pane)
            strip(t,T,107.88,107.88,.05,.46,dark)
            b(*pt(t,107.84,3.6),.12,.25,6.4,metal,-t)
            strip(t,T,107.76,107.76,3.86,4.03,metal)
            if j%3==0:
                X,Y,_=pt(t,102.1,0)
                pole(X,Y,6.9,.49,white);pole(X,Y,.32,.63,stone)
                rock(X,Y,1.03,1.03)
        if j%3==0:
            pole(*pt(t,102,0)[:2],4.83,.51,white,30.1)
            b(*pt(t,107.7,32.5),.083,.35,4.8,steel,-t)
        for f in range(5):
            z=6.86+4.65*f
            strip(t,T,137.1,137.1,z+.72,z+3.64,sky)
            b(*pt(t,137.19,z+2.16),.24,.29,3.02,white,-t)
            if abs(j+.5)<7 and f<2:continue
            if 19<=j<23 and f>=3:
                strip(t,T,104,104,z,z+4.65,pane)
                b(*pt(t,103.89,z+2.32),.14,.22,4.65,metal,-t)
                strip(t,T,103.86,103.86,z+2.29,z+2.41,steel)
                if j==19:jamb(t,101,104,z,z+4.65,lintel)
                if j==22:jamb(T,101,104,z,z+4.65,lintel)
                if f==3:
                    strip(t,T,101,104,z+.17,z+.17,white)
                    strip(t,T,101,101,z,z+.17,sandstone)
                if f==4:strip(t,T,101,104,z+4.65,z+4.65,white)
                continue
            strip(t,T,101,101,z,z+1.44,sandstone)
            strip(t,T,101,101,z+4.34,z+4.65,sandstone)
            strip(t,t+.0066,101,101,z+1.44,z+4.34,sandstone)
            strip(T-.0066,T,101,101,z+1.44,z+4.34,sandstone)
            jamb(t+.0066,101,102.52,z+1.44,z+4.34,lintel)
            jamb(T-.0066,101,102.52,z+1.44,z+4.34,reveal)
            strip(t+.0066,T-.0066,101,102.52,z+1.44,z+1.44,white)
            strip(t+.0066,T-.0066,101,102.52,z+4.34,z+4.34,reveal)
            strip(t,T,102.49,102.49,z+1.44,z+4.34,glass if (3*f+j)%5==1 else pane)
            strip(t,T,102.37,102.37,z+3.36,z+3.45,metal)
            b(*pt(t,100.987,z+2.325),.026,.039,4.65,reveal,-t)
            strip(t,T,100.98,100.98,z+.51,z+.54,reveal)
            strip(t,T,100.98,100.98,z+1.22,z+1.25,reveal)
        pole(*pt(t,101.16,0)[:2],1.13,.036,metal,30.12)
        for z in (30.42,30.78,31.21):strip(t,T,101.16,101.16,z,z+.051,metal)
        strip(t,T,99.79,99.79,35.01,35.10,reveal)
    # The white-banded west wing returns around the inscription.
    for X,w,Y,d in [(-74,22,291,35),(-47.8,7.9,299,29)]:
        rock(X,Y+4,w-3,d-7)
        b(X,Y+4,3.07,w-3,d-7,6.12,glass)
        b(X,Y,15.56,w,d,19.2,pane)
        for j in range(5):
            z=6.21+4.73*j
            b(X,Y,z,w+.62,d+.62,1.26,white)
            b(X,Y,z+.72,w+.4,d+.4,.19,metal)
            b(X,Y,z-.58,w+.82,d+.82,.123,ash)
        for j in range(11):
            b(X-w/2+(j+.5)*w/11,Y-d/2-.07,15.5,.114,.14,18,metal)
            b(X-w/2-.065,Y-d/2+(j+.5)*d/11,15.5,.14,.141,18,metal)
        for s in (-1,1):
            pole(X+s*(w*.5-1),Y-d/2+.49,5.92,.44,white)
            rock(X+s*(w*.5-1),Y-d/2+.49,.88,.88)
    b(-56,295,31.97,23,28,6.06,glass)
    b(-56,295,35.34,23.6,29,.86,sandstone)
    # East reading room; alternating horizontal glazing and thin outer fins.
    t=.575
    jamb(t,101,137,0,35.6,sandstone)
    for f in range(5):
        z=7.7+4.62*f
        jamb(t+.001,105,131,z,z+3.83,pane)
        jamb(t+.002,105,131,z+1.83,z+2,ash)
        for i in range(12):b(*pt(t+.002,105+i*2.31,z+1.9),.18,.1,3.82,metal,-t)
    for i in range(10):b(*pt(t+.006,132+i*.55,18),1.24,.17,33,lintel,-t)
    jamb(-.46,101,137,0,35.62,sandstone)
    # Dark glazed storey above the floating eaves, set back from the courtyard.
    b(0,309,38.56,78,17,5.68,pane)
    b(0,309,41.57,78.75,17.5,.34,ash)
    b(0,309,35.96,78.4,17.4,.68,metal)
    for j in range(43):
        for s in [-1,1]:b((j-21)*1.84,309+s*8.56,38.8,.082,.14,5.2,steel)
    for z in (37.04,39.23):b(0,309,z,78.3,17.2,.094,metal)
    for i in range(6):
        b(-31+i*12.4,312,42.18,5.4,4.2,1.04,white)
        for j in range(5):b(-31+i*12.4,310.5+j*.75,42.75,5.06,.44,.13,steel)
    # Four columns support the entry canopy. The centre stair passage stays open.
    for s in [-1,1]:
        b(s*16.63,288,7.96,1.14,21,15.92,sandstone)
        rock(s*16.63,288,1.14,21)
        for dx in [4.72,13.4]:
            X=s*dx
            pole(X,279.2,15.35,.57,white)
            pole(X,279.2,.35,.72,metal,1.47 if dx<10 else 3.18)
            pole(X,279.2,.29,.64,metal,14.96)
            rock(X,279.2,1.19,1.19)
        for z in range(1,16):b(s*16.63,277.47,z,1.13,.07,.034,reveal)
        for X,Y in [(21,269),(29,266),(37,263),(45,258),(53,254)]:
            if s<0 and X>37:continue
            b(s*X,Y,.22,3.86,3.86,.37,stone)
            b(s*X,Y,.44,3.51,3.51,.16,grass)
            rock(s*X,Y,3.86,3.86)
            tree(s*X,Y,7+X%4,'tree',.52)
        bed(s*18,265,7.8,2.44)
    b(0,287.54,15.53,35.2,22.8,1.06,sandstone)
    b(0,287.54,14.92,33.2,22.6,.19,white)
    for i in range(-5,6):
        b(i*3.35,287.6,16.33,.23,21.9,.64,ash)
        b(i*3.35,287.6,14.67,.12,21.9,.28,metal)
    for j in range(6):b(0,277.25+j*4.02,16.27,33.76,.21,.43,metal)
    for j in range(-13,14):b(j*1.28,276.127,15.53,.034,.05,1.06,reveal)
    b(0,296,1.59,32.1,12,3.18,stone)
    rock(0,296,32.1,12)
    doors(0,290,3.18,12);steps(271,290,3.18,23)
    b(0,290.21,11.01,32.1,.32,7.36,pane)
    for side in (-1,1):
        b(side*12.65,290.24,5.28,6.84,.36,4.21,sky)
        for j in range(6):
            X=side*(9.23+j*1.36)
            b(X,290,5.3,.13,.23,4.21,metal)
        for j in range(10):pole(side*12.07,271.07+j*2.08,1.12,.045,metal,3.18)
        for z in (3.54,3.86,4.27):beam((side*12.07,271.07,z),(side*12.07,290,z),.042,metal)
        b(side*13.8,280.5,1.59,4.6,19,3.18,dark)
        rock(side*13.8,280.5,4.6,19)
    for j in range(-10,11):b(j*1.54,289.98,11.01,.103,.23,7.36,metal)
    for z in (7.37,9.14,11.0,12.8):b(0,289.97,z,32.05,.22,.12,metal)
    for i in range(22):
        y=271+19*i/22
        b(0,y+.092,.154+i*3.18/22,22.84,.115,.018,pale)
    for s in (-1,1):
        for j in range(5):
            for i in range(6):pole(s*(8+j*1.5),266+i*.3,.026,.043,gold,.065)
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
    ox=mat('斜格栅 · 赤陶铝板','b45439')
    cap=mat('格栅侧板','873624')
    lightcap=mat('格栅压边','d78b63')
    darkpane=mat('玻璃 · 中庭反光','203338')
    atrium=mat('玻璃 · 中庭高窗','48707a')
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
                bays=22 if not east else 21
                gap=(44-edge)/bays
                for j in range(bays):
                    x=signum*(edge+j*gap);end=x+signum*gap
                    for k in range(4):
                        z=z0+rise*k/4;Z=z+rise/4
                        sloped(x,end,z,Z,0,[darkpane,glass,pane,sky][k])
                        mid=(x+end)/2
                        sloped(mid-.025,mid+.025,z,Z,.06,steel)
                        sloped(x,end,z,z+.53,.045,steel)
                        sloped(x,end,z+.53,z+.68,.052,metal)
                        sloped(x,end,Z-.17,Z,.05,steel)
                    def fin(z,l=0,d=0):return P(x+signum*spread*(z-z0)+l,z,d)
                    # A deep return gives each terracotta blade a dark edge in profile.
                    for l in (-.245,.245):
                        g.face([fin(z,l,d) for z,d in [(z0,0),(zt,0),(zt,1.47),(z0,1.47)]],slat if l*signum>0 else cap)
                    for l,r,m in [(-.245,.193,ox),(.193,.245,lightcap)]:
                        g.face([fin(z,w,1.47) for z,w in [(z0,l),(zt,l),(zt,r),(z0,r)]],m)
                    for h in (z0,zt):
                        g.face([fin(h,l,d) for l,d in [(-.245,0),(.245,0),(.245,1.47),(-.245,1.47)]],cap)
                    for jh in range(1,10):
                        h=z0+rise*jh/10
                        g.face([fin(z,l,1.478) for z,l in [(h,-.243),(h,.243),(h+.027,.243),(h+.027,-.243)]],steel)
                # Mitred corners and boxed returns along the central recess.
                for a in (44,5.3):
                    def jamb(h,d):
                        return P(signum*(a+spread*(h-z0)),h,d)
                    if a==44:
                        beam(jamb(z0,.1),jamb(zt,.1),.25,ox)
                    else:
                        g.face([jamb(h,d) for h,d in [(z0,1.47),(zt,1.47),(zt,-spread*rise),(z0,0)]],steel)
                        beam(jamb(z0,1.45),jamb(zt,1.45),.23,metal)
            # Atrium and side windows have dark reveals, slender vertical joins
            # and a sky-reflecting upper zone instead of projecting balconies.
            def window(x,z,w,h,d,m,th=.065):
                if east:b(side*(44+d),Y+x,z,th,w,h,m)
                else:b(x,Y+side*(44+d),z,w,th,h,m)
            for j in range(4):
                lo=z0+j*rise/4;cell=rise/4
                window(0,lo+cell/2,35,cell,.18,darkpane)
                for col in range(-11,11):
                    X=(col+.5)*1.55
                    tint=(glass,pane,atrium,pane)[j] if abs(X)<5.1+j*1.35 else darkpane
                    window(X,lo+cell*.51,1.52,cell*.92,.245,tint)
                for h,w,m in [(0,.24,steel),(.44,.066,black),(.92,.071,metal)]:
                    window(0,lo+h*cell,35,w,.31,m)
            for j in range(-11,12):
                window(j*1.55,z0+rise*.5,.068,rise,.373,steel,.115)
    # Photographs from above show an inset roof, equipment wells, photovoltaic
    # racks on both flanks and a central 32.2 m strip of 27 steel beams.
    b(0,Y,zt-1.87,109.8,109.8,.46,dark)
    b(0,Y,zt-.49,32.2,93,.18,pane)
    for j in range(27):
        y=Y+(j-13)*3.52
        b(0,y,zt-.25,32.2,.26,.47,steel)
        b(0,y+.12,zt,32.2,.48,.07,metal)
    for i in range(-5,6):b(i*3.19,Y,zt-.36,.09,94,.16,steel)
    for s in (-1,1):
        b(0,Y+s*57,zt+.05,115,1.1,.66,ox)
        b(s*57,Y,zt+.05,1.1,114,.66,ox)
        b(0,Y+s*55.63,zt-.45,112,1.8,.39,metal)
        b(0,Y+s*54.66,zt-.91,111,4.49,.30,dark)
        b(s*54.66,Y,zt-.91,4.49,105,.30,dark)
        b(s*55.63,Y,zt-.45,1.8,112,.39,metal)
        b(0,Y+s*50.79,zt-.26,35,10.18,.55,metal)
        for i in range(-11,12):
            b(i*1.52,Y+s*50.8,zt-.58,.078,10.2,.109,steel)
        for x in (16.57,49.5):
            b(x*s,Y,zt-.85,.65,97,1.7,white)
        for j in range(7):
            yy=Y+(j-3)*13.7
            b(s*39.2,yy,zt-1.14,15,11.42,1.14,stone)
            for k in range(5):
                for t in (-1,1):
                    X=s*(33.6+2.78*k)
                    b(X,yy+t*2.73,zt-.36,2.65,5.2,.49,glass)
                    b(X,yy+t*2.73,zt-.104,.047,5.18,.027,metal)
            # Alternating service cabinets and fan decks along the atrium.
            X=24*s
            b(X,yy,zt-.815,10.1,8.95,1.67,metal)
            if j%2:
                for k in range(11):b(X+(.81*k-4.05),yy,zt+.12,.51,7.84,.18,steel)
            else:
                for d in (-2.35,2.35):
                    for t in (-2.15,2.15):
                        pole(X+d,yy+t,.28,1.72,white,zt)
                        pole(X+d,yy+t,.068,1.52,steel,zt+.277)
                        for i in range(5):
                            b(X+d,yy+t,zt+.362,2.98,.074,.05,metal,pi*i/5)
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
        # The pairs of flag platforms sit on one transverse strip across the lawn.
        pad(s*22,184,18.4,3.6,.098,stone)
        b(s*22,184,.169,15.5,2.43,.14,white)
        flags(22*s,184)
        bed(33*s,215,11,2.4)
    # Doorway width follows the lower corners of the inverted trapezoid.
    # Keep the ramp endpoints and width shared with the walk surface.
    steps(222,265.6,5.64,25.75)
    doors(0,265.68,5.64,6)
    b(0,265.19,9.78,12.21,2.08,.43,white)
    b(0,264.14,9.78,12.24,.083,.27,metal)
    b(0,265.08,9.52,10.72,1.77,.15,steel)
    for i in range(-4,5):b(i*1.17,265.06,9.423,.086,1.42,.051,white)
    for s in (-1,1):
        b(5.28*s,265.28,7.6,.91,1.19,4,metal)
        b(5.28*s,264.677,7.6,.73,.044,4,stone)
        b(8.73*s,265.71,7.59,5.84,.083,3.9,pane)
        for z in (5.76,8.53,9.32):b(8.72*s,265.63,z,5.84,.09,.083,metal)
        for j in range(4):b((5.83+j*1.87)*s,265.6,7.6,.086,.14,4.01,steel)
        for j in range(38):
            y=222+j*43.6/38;h=(j+1)*5.64/38
            b(6.4*s,y+.093,h+.005,12.76,.037,.012,dark)
        for i in range(17):
            a=i/17;c=(i+1)/17
            g.face([(s*x,222+43.6*q,5.64*q+.226) for q,x in ((a,12.86),(a,13.16),(c,13.16),(c,12.86))],white)
    for x in (-3.08,0,3.08):
        b(x,265.36,8.68,.38,.13,.086,steel)
        b(x,265.34,6.67,2.94,.04,.054,white)
    # E3 has an unlettered canopy and a narrow blue directory beside the doors.
    b(11.55,265.32,6.91,1.06,.2,2.54,steel)
    b(11.55,265.21,6.97,.92,.032,2.27,mat('E3 · 导览蓝','215992'))
    text('E3',11.55,265.193,7.71,.36,white,style='latin')
    text('图书馆',11.55,265.193,7.31,.216,white,style='bold')
    text('LIBRARY',11.55,265.193,7.07,.091,white,style='latin')
    for z in (6.68,6.54,6.40,6.26):
        b(11.55,265.19,z,.64,.013,.022,white)

# Map vectors are in the same gate-centred frame as the model. Keep concave
# coves, inner courtyards and the island as holes, including in the walk mask.
survey=json.loads(Path(name+'-map.json').read_text('utf8'))
def mapped_surface(feature,z,material):
    loops=[q[:-1] for q in [feature['xy']]+feature.get('holes',[])]
    points=np.array([p for q in loops for p in q],dtype='float64')
    faces=typework.earcut(points,np.cumsum([len(q) for q in loops],dtype=np.uint32)).reshape(-1,3)
    g.mesh([(x,y,z) for x,y in points],faces.tolist(),material)
    block(loops[0])
    for q in loops[1:]:clear(q)

def transverse(q):
    # Offset from a polyline along its mitred normals, also at the sharp
    # corners of the three-span bridge. Keep the interior deck seamless.
    normals=[]
    for (x,y),(X,Y) in zip(q,q[1:]):
        L=hypot(X-x,Y-y)
        normals.append(((y-Y)/L,(X-x)/L))
    closed=q[0]==q[-1]
    for i,(x,y) in enumerate(q):
        a,b=normals[i-1 if i or closed else 0]
        c,d=normals[i if i<len(normals) else 0 if closed else -1]
        scale=max(.56,1+a*c+b*d)
        yield (x,y,(a+c)/scale,(b+d)/scale)

def edge(point,t):
    x,y,dx,dy=point
    return (x+t*dx,y+t*dy)

def walk_strip(N,left,right,z,material,open_path=False):
    for p,r in zip(N,N[1:]):
        q=[edge(p,left),edge(r,left),edge(r,right),edge(p,right)]
        face(q,z,material);block(q,False)
        if open_path:clear(q)

def bank(feature,trail=False):
    mapped_surface(feature,.067,water)
    green=mat('grass · 临水芦苇','6b8744')
    track=mat('水岸跑道','a35640')
    sr=random.Random(384)
    for q in [feature['xy']]+feature.get('holes',[]):
        N=list(transverse(q))
        # Outer and inner rings have opposite land sides.
        signed=sum(x*Y-X*y for (x,y),(X,Y) in zip(q,q[1:]))
        s=(-1 if signed>0 else 1)*(1 if q is feature['xy'] else -1)
        walk_strip(N,-.08*s,.38*s,.099,dark)
        walk_strip(N,.38*s,1.05*s,.093,stone)
        if trail:
            walk_strip(N,s*1.05,s*4.4,.091,track)
            walk_strip(N,s*1.27,s*1.35,.096,line)
            walk_strip(N,s*4.09,s*4.17,.096,line)
        for p,r in zip(N,N[1:]):
            x,y=p[:2];X,Y=r[:2];L=hypot(X-x,Y-y)
            if L<.05:continue
            def pt(t,d):return x+(X-x)*t-s*(Y-y)/L*d,y+(Y-y)*t+s*(X-x)/L*d
            for j in range(ceil(L/3)):
                t=(j+.5)/ceil(L/3)
                if sr.random()>.44:continue
                a,c=pt(t,-.43)
                if not gz and (225<a<233 and 324<c<334 or 233<a<244 and 281<c<289):continue
                for k in range(12):
                    dx=sr.uniform(-.6,.6);dy=sr.uniform(-.6,.6)
                    height=sr.uniform(.36,.98)
                    # Folded blades at the waterline.
                    g.face([(a+dx-.045,c+dy,.06),(a+dx+.045,c+dy,.06),(a+1.45*dx,c+1.45*dy,height)],green if k%2 else grass)
            if trail and L>9:
                for j in range(int(L/8)):
                    a,c=pt((j+.5)/int(L/8),4.86)
                    if min(abs(a-t) for t in (-563,-505,-432,-356,-184,-60,63,175,240))<6:continue
                    pole(a,c,.7,.095,steel);pole(a,c,.118,.083,white,.7)
                    if j%2==0 and abs(a)>92:tree(*pt((j+.5)/int(L/8),8.1),9+j%3)

def crossing(key,width,road=False,wooden=False):
    q=survey['roads']['way/'+key]['xy']
    n=list(transverse(q));h=width/2
    walk_strip(n,-h,h,.169,wood if wooden else roadm if road else stone,True)
    for side in (-1,1):
        walk_strip(n,side*(h-.38),side*h,.188,white)
        if road:walk_strip(n,side*(h-1.35),side*(h-1.25),.18,line)
        rail=[edge(pt,side*(h-.16)) for pt in n]
        fence(rail)
        for x,y in rail:
            b(x,y,.756,.32,.32,1.43,stone);b(x,y,1.504,.395,.395,.1,white)
        for p,r in zip(rail,rail[1:]):
            X,Y=r[0]-p[0],r[1]-p[1];l=hypot(X,Y)
            a=atan2(Y,X)
            b((p[0]+r[0])/2,(p[1]+r[1])/2,.134,l,.42,.25,dark,a)
            beam((*p,1.29),(*r,1.29),.069,wood if wooden else metal)
            for k in range(1,ceil(l/.31)):
                t=k/ceil(l/.31);x=p[0]+t*X;y=p[1]+t*Y
                pole(x,y,.98,.018,steel,.21)
            for k in range(1,ceil(l/8)):
                t=k/ceil(l/8);x=p[0]+t*X;y=p[1]+t*Y
                pole(x,y,1.28,.105,white,.08);pole(x,y,.1,.135,metal,1.36)
                pole(x,y,.15,.103,gold,1.46)
    for p,r in zip(n,n[1:]):
        if road:continue
        l=hypot(p[0]-r[0],p[1]-r[1]);count=ceil(l/(.23 if wooden else 1.36))
        for k in range(count):
            t=k/count
            linept=[a+(v-a)*t for a,v in zip(p,r)]
            beam((*edge(linept,-h+.29),.17),(*edge(linept,h-.29),.17),.012,dark if not wooden else steel)

def waterway():
    bank(survey['water']['way/1165135830'],True)
    # Seven pedestrian links and the two vehicular crossings. Keep the open
    # view from the centre of the library axis to E5 between the paired bridges.
    for key,f in survey['roads'].items():
        motor=f['type']=='unclassified'
        crossing(key[4:],13.4 if motor else 6.4 if key[-4:] in ('5034','5035') else 4.6,motor,key.endswith('5034'))
    for x,end in [(-60.22,435),(63,433)]:
        pad(x,410,7,56,.099,stone)
        path([(0,421),(x,421),(x,end+1)],5,z=.103)
        path([(x,482),(x,490),(x*.63,494),(0,490)],5,z=.102)
        for j in (-1,1):
            for y in (428,490):pole(x+4*j,y,3.4,.068,steel);pole(x+4*j,y,.23,.19,white,3.4)
    for a,c in [(-443,394),(240,392),(-189,426),(165,422),(-369,441),(-516,407),(-568,447)]:
        path([(a,c),(a,387 if c<414 else 405)],4,z=.081)
    path([(-420,436),(-426,474),(-426,534)],9,True,z=.078)
    path([(241,462),(241,511),(226,557)],9,True,z=.078)
    # Low terraces, steps and a continuous edge in front of the water.
    pad(0,426,62,12,.11,stone)
    for side in (-1,1):
        for i in range(3):
            b(side*22,429-i*1.15,.18+i*.13,14,1.15,.35+i*.26,stone)
            b(side*22,429-i*1.15,.372+i*.26,14,1.1,.045,wood)
        rock(side*22,427.85,14,3.5)
        streetlife(35*side,411,side)
    fence([(-14,434.7),(14,434.7)])
    lilies([(t,440+u(0,3.1)) for t in range(-19,22,2)])
    lilies([(t,466+u(-2,0)) for t in range(-41,-17,2)])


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
    bank(survey['water']['way/307102540'])
    bank(survey['water']['relation/4100850'])
    # The academic waterfront and the three short spans of Boxue Bridge.
    N=list(transverse([(106,258),(130,275),(212,332),(226,341),(310,394),(333,395)]))
    walk_strip(N,-4.3,4.3,.094,stone)
    for off in [-3.86,0,3.77]:walk_strip(N,off,off+.11,.10,dark)
    for j in range(4,31):
        x=106+j*6.47;y=258+(x-106)*.676
        if 204<x<243 or 115<x<151:continue
        pole(x+2.2,y-3.25,4.7,.075,steel);pole(x+2.2,y-3.25,.28,.23,white,4.71)
    for key in ['308238855','308238856','398813239']:
        path(survey['roads']['way/'+key]['xy'],3.35,z=.093)
    path([(83,242),(103,252),(131,287),(178,317),(216.56,347.39),(287,389)],4,z=.097)
    path([(343,394),(376,338),(447,356),(476,351),(515,315)],3.1,z=.102)
    path([(468,350),(457,370),(444,395),(456,423),(471,429),(500,420)],3.2,z=.086)
    path([(335,312),(381,337),(399,327),(435,350)],3.4,z=.089)
    path([(408,333),(401,273),(376,249)],3.2,z=.09)
    # Flagstone landing, dark coping, slatted seats and water's edge planting.
    pad(221,335,29,12,.12,stone,.57)
    for i in range(16):
        t=i*1.72-13
        b(221+t*cos(.57),335+t*sin(.57),.124,.062,11.94,.008,dark,.57)
    crossing('308238864',4.6)
    sign(215,338,'博学桥','韵湖')
    for x,y in [(195,319),(281,373),(471,351),(453,369),(517,311),(319,394)]:
        for j in (-1,1):pole(x+1.29*j,y,.46,.105,steel)
        for j in range(5):b(x,y+(j-2)*.111,.51,3.06,.102,.08,wood)
        rock(x,y,3.12,.61)
    for j in range(18):
        x=128+j*10;y=266+(x-128)*.669
        if 195<x<247:continue
        tree(x-4.6,y+14,u(7.6,11.2))
    for j in range(21):
        x=205+j*6.6;y=270+max(0,x-238)*.46
        tree(x,y,u(7,11))
    for x,y in [(532,303),(558,312),(562,320),(576,308),(542,306)]:
        tree(x,y,u(7.4,11.8))
    for j in range(8):
        tree(460+j*5,344+3.2*sin(j),u(6,9))
    lilies([(i,288+u(0,4.3)) for i in range(206,227,2)])
    lilies([(i,319+u(-1.4,1.7)) for i in range(246,267,2)])
    lilies([(i,363+u(-1.4,2.4)) for i in range(481,493)])

def lakeside_faculties():
    # Actual B9–B11 exterior and courtyard footprints, approximate storeys.
    for number,way in enumerate(['4116319','4116320','4116322'],9):
        groupdata=survey['buildings']['relation/'+way]
        n=5 if number!=10 else 6
        cladding=[ochre,brick,pale][number-9]
        H=3.9*n+.92
        mapped_surface(groupdata,H,metal)
        for q in [groupdata['xy']]+groupdata['holes']:
            for (x,y),(X,Y) in zip(q,q[1:]):
                L=hypot(X-x,Y-y);a=atan2(Y-y,X-x)
                def wall(z,w,d,h,mt,t=.5):
                    b(x+(X-x)*t,y+(Y-y)*t,z,w,d,h,mt,a)
                wall(H/2,L,.38,H,cladding)
                wall(H+.15,L+.24,.75,.36,white)
                wall(.25,L,.5,.46,dark)
                if L<3.9:continue
                count=round(L/3.52)
                for k in range(n):
                    z=3.9*k
                    wall(z+2.3,L-.27,.425,2.25,glass if k%3 else sky)
                    wall(z+1.12,L,.82,.19,white)
                    wall(z+3.07,L,.47,.079,metal)
                    if number==11:wall(z+3.55,L,1.07,.21,pale)
                for j in range(count+1):
                    wall(H/2,.53 if j%3 else .86,.73,H,cladding,j/count)
                    if j<count:wall(H/2,.091,.50,H-.3,white,(j+.5)/count)
                if L>=18:
                    wall(H+.84,4,3.55,1.56,cladding)
                    wall(H+1.7,4.42,3.8,.18,white)
        # Freestanding faculty number panels face the lake paths.
        x,y=[(211,249),(316,296),(397,311)][number-9]
        b(x,y,1.55,2.24,.37,3.1,steel)
        b(x,y-.188,1.40,2.08,.04,.045,gold)
        text('B'+str(number),x,y-.193,2.18,.76,white,'latin')
        rock(x,y,2.28,.4)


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
    for y,L in [(142,-792)]:
        path([(L,y),(362,y)],12,True,True)
    for x,y1,y2 in [(-676,5,185),(-550,7,326),(-426,5,391),(-253,5,402),(-112,5,405),(114,5,405),(237,6,404),(-229,563,795),(-98,558,747),(91,558,956),(226,567,957)]:
        path([(x,y1),(x,y2)],11,True,True)
    # Wrap the through road around D6, clear of the running lanes and stands.
    path([(-377,796),(-224,796),(-224,748),(-97,748),(-48,762),(-9,769),(91,796),(362,796)],11,True,False)
    path([(-9,769),(-9,970)],10,True,False)
    pad(-171.09,755,41,12,.055,stone)
    path([(-131,750),(-131,955)],4)
    path([(-580,380),(-415,378),(-330,405),(-107,405),(132,405),(253,388),(336,373)],10,True)
    path([(-500,536),(-249,535),(-98,524),(-79,524)],11,True)
    path([(72,524),(210,513),(359,515)],11,True)
    for x in (-229,-98,91,226):path([(x,515),(x,565)],8,True)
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
    pad(0,393,16,76,.069)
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
    # Keep the ceremonial axis clear. A central walk and paired lawns span
    # the space between the two flag groups. Sidewalks converge at the steps.
    trees[:]=[t for t in trees if not (abs(t[0])<19 and 123<t[1]<153)]
    pad(0,140.5,17,19,.079,stone)
    pad(0,151,178,7,.083,stone)
    pad(0,188,6.1,68,.082,dark)
    pad(0,188,5.59,68,.088,stone)
    pad(0,184,95,2.91,.091,stone)
    for s in (-1,1):
        for ya,yb in [(154.53,182.47),(185.53,209.9)]:
            for i in range(8):
                x=s*(3.1+(i+.5)*4.43)
                pad(x,(ya+yb)/2,4.43,yb-ya,.066,lawn if i%2 else grass)
        # Smoothly widen the central walk to the stair footprint.
        face([(s*2.83,197),(s*3.11,197),(s*12.88,222),(s*2.83,222)],.094,stone)
        face([(s*3.11,197),(s*3.43,197),(s*13.2,222),(s*12.88,222)],.097,dark)
        for i in range(8):
            y=157.6+5.9*i
            b(s*3.54,y,.349,.201,.201,.586,steel)
            b(s*3.54,y,.625,.202,.202,.088,line)
            b(s*3.54,y,.704,.226,.226,.082,steel)
            b(s*3.54,y,.111,.294,.294,.092,metal)
            rock(s*3.54,y,.27,.27)
        pad(s*42.3,188,8.4,67.8,.072,stone)
        for i in range(7):
            y=157+i*9.43
            if abs(y-184)<2:continue
            tree(s*49.4,y,6.7+i%3)
            for side in (-1,1):tree(s*(49.4+side*1.57),y,1.28,'bush')
        streetlife(43*s,192,s)
    for i in range(17):
        y=155.1+i*3.94
        b(0,y,.095,5.44,.053,.01,dark)
    flush('校园 · 礼仪广场与南门')
    crown();flush('图书馆 · 知识之冠')
    waterway();flush('水岸 · 曲水与步桥')
    tile=mat('学院 · 孔雀绿瓦','29605a')
    seam=mat('学院 · 屋面铜条','508476')
    def hipped_roof(cx,cy,w,d,z,slope):
        outer=rect(cx,cy,w,d);inner=rect(cx,cy,w-2*slope,d-2*slope)
        def point(k,a):
            P=outer[k];Q=inner[k]
            return (*[P[t]+a*(Q[t]-P[t]) for t in (0,1)],z+a*slope*.55)
        for k in range(4):
            g.face([point(i,h) for i,h in ((k-1,0),(k,0),(k,1),(k-1,1))],tile)
            beam(point(k,0),point(k,1),.137,seam)
            for j in range(1,9):
                a=j/9
                beam(point(k-1,a),point(k,a),.042,seam)
        face(inner,z+slope*.55,steel)
        b(cx,cy,z-.135,w,d,.27,jade)
    def tower(s):
        # The front-facing and inner faces of the clock have a common axle.
        x=s*124.46;y=341.9
        b(x,y,14.66,8.28,8.68,29.32,brick);rock(x,y,8.28,8.68)
        b(x,y,29.58,8.8,9.03,.59,stone)
        for i in (-1,1):
            for k in (-1,1):b(x+i*3.42,y+k*3.59,32.84,1.15,1.13,6.2,brick)
            for j in (-1,0,1):
                b(x+i*4.16,y+1.42*j,12.3,.16,.53,14.11,glass)
                b(x+1.42*j,y+i*4.36,12.3,.53,.16,14.11,glass)
            b(x+i*3.91,y,32.48,.17,5.88,4.98,steel)
            b(x,y+i*4.04,32.48,5.88,.19,4.98,steel)
            for j in range(13):
                b(x+i*4.05,y,30.35+j*.36,.3,5.99,.143,metal)
                b(x,y+i*4.19,30.35+j*.36,5.99,.31,.143,metal)
        for side in range(4):
            a=side*pi/2;v=(cos(a),sin(a))
            def p(d,u=0,h=0):
                return x+v[0]*d-v[1]*u,y+v[1]*d+v[0]*u,25.4+h
            for d,r,m in ((4.39,2.31,steel),(4.50,2.15,pale),(4.54,2.02,white)):
                g.cyl(p(d-.33),p(d),r,m,44)
            for j in range(12):
                t=tau*j/12
                beam(p(4.59,1.62*sin(t),1.62*cos(t)),p(4.59,1.94*sin(t),1.94*cos(t)),.057,steel)
            beam(p(4.63),p(4.63,1.34,.84),.083,steel)
            beam(p(4.67),p(4.67,-.96,.55),.115,steel)
            g.cyl(p(4.68),p(4.77),.18,metal,16)
        b(x,y,35.87,8.82,9.04,.39,white)
        top=(x,y,42.25)
        rim=rect(x,y,9.7,9.9)
        for i,(X,W) in enumerate(rim):
            g.face([(*rim[i-1],36),(X,W,36),top],tile)
            beam((X,W,36),top,.137,seam)
        pole(x,y,1.3,.082,metal,42.21)
    for side in [-1,1]:
        tower(side)
        L='D' if side<0 else 'F'
        for i in [0,1]:
            x=side*(145+i*62)
            group(x,75,49,98,7,0,L+'1' if not i else '',0,True)
            for j in range(3):
                floors=6 if j!=2 else 5
                group(x,190+j*88,50,47,floors,0,L+('2' if not j else '3') if not i else '',0,True)
                hipped_roof(x,190+j*88,53,50,3.8*floors+2.62,5.22)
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
        for t in (-1,1):
            b(s*176+t*3.61,280,.071,.29,229,.012,dark)
            b(s*176+t*3.29,280,.074,.076,229,.014,white)
        for k in range(33):
            y=165+7*k
            b(s*176,y,.079,7.18,.17,.018,dark)
            b(s*176,y,.092,.68,.68,.016,pale,pi/4)
            b(s*176,y,.103,.41,.41,.012,dark,pi/4)
    # Open brick arcades with recessed soffits, between the teaching blocks.
    for s in (-1,1):
        X=176*s
        for Y in (186,274,362):
            for t in (-1,1):
                x=X+t*4.72
                for j in range(7):
                    y=Y-21+j*7
                    b(x,y,.89,1.5,1.69,.17,stone)
                    b(x,y,.14,1.55,1.81,.21,stone)
                    for h in (3.95,4.09):b(x,y,h,1.17,1.38,.089,ochre)
                    if j%2==1:
                        # Bronze lanterns attached to the inner pier, above head height.
                        lamp_x=x-t*.87
                        b(x-t*.66,y,3.45,.55,.097,.098,steel)
                        b(lamp_x,y,3.12,.252,.337,.61,line)
                        for k in (-1,1):
                            b(lamp_x,y,3.12+k*.325,.354,.442,.075,steel)
                            for l in (-1,1):b(lamp_x+.13*k,y+.173*l,3.12,.032,.032,.65,steel)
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
                            a0=k*pi/14;a1=(k+1)*pi/14
                            def trim(a):
                                return (x+side*.54,y+3.5+3.23*cos(a),4.24+2.41*sin(a))
                            g.face([P,Q,trim(a1),trim(a0)],ochre if k%2 else brick)
                            beam(P,Q,.061,pale)
                            beam(P,trim(a0),.019,pale)
                        g.face([A(k,-1),A(k+1,-1),A(k+1,1),A(k,1)],pale)
                    if t==1:
                        b(X,y+3.5,6.82,11,7,.29,white)
                        b(X,y,6.48,9,.42,.47,pale)
                        b(X,y+3.5,6.47,1.2,1.96,.29,steel)
                        b(X,y+3.5,6.261,.94,1.68,.145,line)
                        for h in (-1,1):
                            b(X+h*3.94,y+3.5,6.38,.47,7,.7,stone)
                            b(X+h*2.44,y+3.5,6.64,.12,7,.11,dark)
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
    # D6 stadium and hall, OSM relation 18050150 and ways 1315833140, 1165135829.
    gym(-171.09,853.22,74,182.8)
    sports(-74.39,859.28,yaw=atan2(.62,112.83))
    for x in [-334,-261,-169,146,284]:
        for j in range(3):
            y=[591,656,721][j] if x==-169 else 595+j*78
            group(x,y,57 if x<0 else 64 if x!=284 else 83,35,10+j,0,('D5' if x<0 else 'F5') if not j else '',3,j==0)
    for x in [153,286]:
        for j in range(2):group(x,839+78*j,79,44,6,0,'F6' if not j else '',1)
    # E5, SCUT Architectural Design & Research Institute. See SOURCES.md.
    # Local south and north edges follow OSM way 1099795532. Keep the
    # through route at x=0 open beneath the upper halls and the gallery.
    def e5():
        porcelain=mat('E5 · 白色预制板','e3e3df')
        rim=mat('E5 · 白铝压条','faf9ef')
        silk=mat('E5 · 丝印玻璃','a9c5c1')
        tint=mat('E5 · 内廊玻璃','699095')
        shade=mat('E5 · 檐底','9ca39d')
        patio=mat('E5 · 水磨石路面','b7b5aa')
        block(rect(-5,608.5,149,243),False)
        pad(-5,617,119,159,.084,patio)
        pad(0,608.5,8,243,.089)
        pad(-5,541,122,15,.085)
        pad(-5,695,120,11,.085)
        for y in (541,595,632,695):
            pad(-5,y,146,5,.087)
        # The two bridge landings flank the fan of grass terraces.
        for s,X in ((-1,-60),(1,63)):
            pad(X,489,7.4,4,.079)
            path([(X,490),(s*49,519),(s*36,538)],5,z=.078)
            path([(X,490),(s*28,513),(s*7,537)],3.8,z=.081)
            for i in range(5):
                tree(s*(15+7*i),515+4*sin(i*1.5),7+i%3)
                tree(s*55,521+i*5,7.8+i%3)
            for k in range(6):
                for j in range(15):
                    def edge(a,r):
                        x=5+2.48*a
                        return (s*x,491+k*3.85+.009*x*x+r)
                    face([edge(j,0),edge(j+1,0),edge(j+1,.43),edge(j,.43)],.064,white)
            for j in range(10):
                x=s*(6+j*5.3)
                b(x,541,.09,.135,14.8,.012,dark)
            for x in (s*13,s*35):
                bed(x,532,6.4,1.5)
                b(x,531.12,.43,6.5,.46,.13,wood)
        for x in (-46,-21,16,39):
            b(x,708,.22,11,6,.42,stone)
            b(x,708,.54,10.6,5.6,.29,grass)
            rock(x,708,11,6)
            for i in (-3,3):tree(x+i,708,8.8,'tree',.5)
            for i in range(-4,5):tree(x+i,706,.85,'bush',.64)
        # A thin perimeter box with fritted panes, dark fins and continuous
        # white reveals. Its soffit is clear of the walks at ground level.
        for x,y,L,a in [(-5,551.5,112,0),(48,618,127,pi/2),
                        (-5,684.5,112,pi),(-58,618,127,-pi/2)]:
            def bar(t,v,z,w,d,h,m):
                b(x+t*cos(a)-v*sin(a),y+t*sin(a)+v*cos(a),z,w,d,h,m,a)
            bar(0,0,8.5,L,5.78,6.54,silk)
            for z in (5.12,11.86):
                bar(0,0,z,L,6,.36,rim)
            bar(0,-2.919,8.3,L,.075,2.21,tint)
            bar(0,-2.968,8.4,L,.05,.52,sky)
            bar(0,-2.94,12.35,L,.13,.79,porcelain)
            bar(0,2.915,8.5,L,.075,5.91,tint)
            for z in (5.52,11.48):
                bar(0,-2.93,z,L,.08,.08,metal)
            N=round(L/1.75)
            for i in range(N+1):
                k=(i/N-.5)*L
                bar(k,-3.04,8.5,.112,.38,6.38,steel)
                bar(k,2.98,8.5,.105,.2,6.38,metal)
                if i%2==0:bar(k,-3.243,8.5,.042,.018,6.38,rim)
        # Ground-floor lobbies are individually recessed. The passage to
        # the small north court crosses underneath the theatre.
        for x,y,w,d in [(-32,573,39,29),(-42,614,21,23),(-45,649,15,26),
                        (26,615,31,24),(24,656,30,39),(-15,657,18,33)]:
            rock(x,y,w,d)
            b(x,y,2.55,w,d,5.1,glass)
            b(x,y,.28,w+.28,d+.28,.47,dark)
            b(x,y,4.89,w+3,d+3,.52,porcelain)
            for s in (-1,1):
                for j in range(round(w/2)+1):
                    b(x+w*(j/round(w/2)-.5),y+s*d/2,2.5,.115,.35,4.57,metal)
                for j in range(round(d/3)+1):
                    b(x+s*w/2,y+d*(j/round(d/3)-.5),2.5,.35,.115,4.57,metal)
                b(x,y+s*(d/2+.11),3.52,w,.085,.11,metal)
                b(x+s*(w/2+.11),y,3.52,.085,d,.11,metal)
            for X in (x-w/2,x+w/2):
                for Y in (y-d/2,y+d/2):b(X,Y,2.5,1.25,1.25,5,porcelain)
        for x,y in [(-51,554),(-22,554),(6,556),(42,556),
                    (6,596),(42,596),(-24,634),(-51,674),(7,674),(42,674)]:
            b(x,y,2.55,.85,1.17,5.1,porcelain)
            rock(x,y,.9,1.2)
        # A named entrance on the southwest side of the complex.
        b(-18,545.36,1.85,1.42,.30,3.7,steel)
        rock(-18,545.36,1.42,.33)
        b(-18,545.192,1.91,1.07,.044,.043,gold)
        text('E5',-18,545.209,3.08,.49,white,style='latin')
        text('双创中心',-18,545.209,2.46,.269,white,style='bold')
        # Pale, upturned roofs rise to different heights on the four halls.
        # Each roof is extruded along Y with a gently parabolic X profile.
        def hall(x,y,w,d,h,bow,front):
            def top(t):return h+bow*(t*2/w)**2
            b(x,y,(h+4.98)/2,w,d,h-4.98,porcelain)
            for i in range(20):
                l,r=(i/20-.5)*w,((i+1)/20-.5)*w
                v=[(x+t,y+s*d/2,z) for s in (-1,1) for t,z in
                   ((l,h-.15),(r,h-.15),(r,top(r)),(l,top(l)))]
                g.mesh(v,[(0,1,2,3),(7,6,5,4),(3,2,6,7)],porcelain)
                if i%2==0:
                    b(x+l,y,top(l)+.022,.06,d,.046,metal)
            for s in (-1,1):
                b(x+s*w/2,y,h+bow/2,.12,d,bow+.13,rim)
                for i in range(1,round(d/3)):
                    yy=y-d/2+3*i
                    b(x+s*w/2,yy,(h+bow+12)/2,.15,.034,h+bow-12,metal)
                    if (i*3+int(y))%7<3:
                        a=.61 if i%3 else 1.36
                        b(x+s*(w/2+.09),yy+1.4,14.1+i%3,a*.27,a,a,steel)
                Y=y+s*d/2
                if s==front:
                    for i in range(round(w/2)):
                        t=(i+.5)*w/round(w/2)-w/2
                        H=top(t)-12.57
                        b(x+t,Y+s*.06,12.06+H/2,w/round(w/2),.16,H,sky if i%4 else glass)
                        b(x+t-w/round(w/2)/2,Y+s*.23,12.06+H/2,.12,.48,H,metal)
                    b(x,Y+s*.26,13.19,w,.09,.12,metal)
                else:
                    for i in range(round(w/2)-1):
                        if (i*3+int(x))%11<4:
                            a=.55 if i%4 else 1.45
                            b(x-w/2+2+2*i,Y+s*.051,14+i%3,a,.13,a,steel)
            # Recessed skylight with paired raised ribs.
            for i in range(7):
                t=(i-3)*w*.053
                b(x+t,y,top(t)+.086,w*.047,min(14,d*.5),.13,glass)
                b(x+t,y,top(t)+.18,.1,min(14,d*.5),.08,rim)
        hall(-39,594,39,55,20.5,2.75,-1)
        hall(-10,566,18,25,16.3,.8,0)
        b(-36.5,560.5,8.58,35,12,7.11,porcelain)
        b(-37,560.5,12.18,26,2.7,.18,sky)
        hall(-49,653,17,31,16.7,1.92,1)
        hall(26,615,39,32,18.82,2.15,-1)
        hall(7,656,67,39,21.8,2.9,0)
        hall(32,677,23,8,17.7,1.28,1)
        for x,y,w,d in [(-23,611,31,5),(-7,606.9,2.6,4.2),(-15,633,54,5),
                        (-39,647,7,51),(44,665,4,40),(-35,619,5,78)]:
            b(x,y,5,w,d,.56,porcelain)
            for s in (-1,1):
                if w>d:b(x,y+s*d/2,5.8,w,.14,1.12,metal)
                else:b(x+s*w/2,y,5.8,.14,d,1.12,metal)
        # The southeast court has a real opening through the roof garden.
        # A continuous white, swept rim stands above its planted slope.
        X,Y=24,575
        def circ(t,r,z):return (X+r*cos(t),Y+r*sin(t),z)
        def belt(i,r,z,R,Z,m):
            t=i*tau/80;T=(i+1)*tau/80
            g.face([circ(t,r(t),z(t)),circ(t,R(t),Z(t)),circ(T,R(T),Z(T)),circ(T,r(T),z(T))],m)
        def level(h):return lambda t:h
        def wall(t):return 15.7+2.22*cos(t+.56)
        def outer(t):return 21/max(abs(cos(t)),abs(sin(t)))
        for i in range(80):
            belt(i,level(13.7),level(4.92),level(13.7),wall,rim)
            belt(i,level(13.7),wall,level(14.12),wall,porcelain)
            belt(i,level(14.12),wall,level(14.12),level(12.1),porcelain)
            belt(i,level(14.12),lambda t:wall(t)-1.04,level(19.8),level(12.06),lawn)
            belt(i,level(19.8),level(12.06),outer,level(12.06),grass)
            belt(i,outer,level(12.06),outer,level(4.92),tint if i%3 else silk)
            belt(i,outer,level(4.92),level(13.7),level(4.92),shade)
        for s in (-1,1):
            for j in range(-20,21,2):
                b(X+j,Y+21*s,8.45,.098,.28,6.97,metal)
                b(X+21*s,Y+j,8.45,.28,.098,6.97,metal)
        disc(X,Y,13.65,.092,stone)
        for r in (7.3,11.9,13.4):ring(X,Y,r,.18,.098,white)
        for j in range(48):
            t=j*tau/48
            if j%12<3 or j%12>9:continue
            x,y,_=circ(t,12.6,.09)
            b(x,y,.28,.83,1.59,.38,dark,t)
            b(x,y,.502,.89,1.60,.10,wood,t)
            rock(x,y,.85,1.59,t)
        for j in range(16):
            x,y,_=circ(j*tau/16,16,4.87)
            pole(x,y,.061,.22,rim,4.86)
        for x,y in [(17,582),(32,568),(-32,656),(-12,616)]:
            pole(x,y,.42,2.25,stone,.08)
            pole(x,y,.09,2.09,grass,.48)
            tree(x,y,7.5,'tree',.54)
            rock(x,y,3.74,3.74)
        # Roof planting and a spiral stair facing the open central passage.
        for x in range(11,45,4):
            b(x,597.8,12.27,3.98,1.64,.43,grass)
            tree(x,597.8,2.78,'bush',12.44)
        pole(-9,604,5.44,.33,porcelain)
        rock(-9,604,5.47,5.47)
        def stair(i):
            t=tau*i/30
            return (-9+2.57*cos(t),604+2.57*sin(t),1.21+.17*i)
        for i in range(31):
            t=tau*i/30
            b(-9+1.37*cos(t),604+1.37*sin(t),.14+i*.17,2.61,.55,.17,stone,t)
            x,y,z=stair(i)
            pole(x,y,1,.045,metal,z-1)
            if i:beam(stair(i-1),stair(i),.07,wood)
    e5()

    for i in range(4):group(-466+i*17,584+i*54,50,27,9,0,'A4' if not i else '',3)
    flush('校园 · 学院街区与北岸书院')
def town():
    grounds()
    face(rect(0,-370,3600,144),.037,water);block(rect(0,-370,3600,144))
    streets=[
        [(-348,-216),(-348,7),(-243,206),(-304,219),(-301,261),(-285,351),(-249,437),(-244,443),(-244,505)],
        [(-201,-216),(-201,125),(-201,206)],
        [(-59,-216),(-59,30),(-62,90),(-98,157),(-100,353),(-100,443)],
        [(69,-216),(69,83),(96,148),(96,213),(96,245)],
        [(-243,205),(-98,205)],
        [(-348,125),(-81,125)],
        [(69,127),(96,127),(178,119),(205,92),(206,32)],
        [(96,225),(121,225),(149,254)],
        [(-244,443),(-100,443),(-22,385),(25,378),(25,495),(35,519)],
        [(74,373),(305,519),(350,525)],
        [(35,519),(35,587),(151,587),(181,601),(259,601),(335,556),(350,525)],
        [(176,126),(213,114),(259,143),(304,181),(363,209),(402,218)],
        survey['roads']['way/1492474980']['xy'],
        survey['roads']['way/255393065']['xy'],
        [(-334,504),(-244,504),(-110,512),(35,519)],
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
    for x,y0,y1 in [(-107,231,394),(121,598,773),
                    (-311,515,780),(-13,555,777),(-194,-187,116)]:
        for y in range(y0,y1,12):tree(x,y,u(8,12))
    for y in (500,546):
        for x in range(-212,80,14):tree(x,y,u(8,13))
    gate(-188);avenue(-167,103)
    for s in [-1,1]:
        for y in range(-155,108,46):path([(s*15,y),(s*60,y)],4)
        path([(31*s,-171),(31*s,121)],5,False,True)
    town_plaza()
    flush('校园 · 正南门与中心广场')
    wing();flush('图书馆 · 弧廊与门庭')
    pond();flush('水岸 · 韵湖、博学桥与琴湖')
    # OpenStreetMap contributors: relations 4116316-18 (including each court),
    # ways 308238852 / 308238913 / 308238854. Heights and details are estimates.
    def teaching_blocks():
        terra=mat('教学楼 · 釉面砖','ad6147')
        shade=mat('教学楼 · 玻璃背衬','1c3136')
        def number(label,P,a):
            # Align the raised letters and brick pier with the lake facade.
            x,y=P
            b(x,y,11.0,5.6,1.35,13.4,terra,a)
            temp=G()
            temp.text(label,(0,-.6752,9.9),1.76,white,.042,style='latin')
            for m,(verts,faces) in temp.buf.items():
                g.mesh([(x+i*cos(a)-j*sin(a),y+i*sin(a)+j*cos(a),z) for i,j,z in verts],faces,m)
        def frontage(P,Q,h,open_base=False,inner=False):
            x,y=P;dx=Q[0]-x;dy=Q[1]-y
            w=hypot(dx,dy);a=atan2(dy,dx)
            def F(i,r,z,W,D,H,m):
                b(x+i*cos(a)+r*sin(a),y+i*sin(a)-r*cos(a),z,W,D,H,m,a)
            # Deep floor edges and slender balustrades in the galleries.
            low=4.36 if open_base else .07
            F(w*.5,.05,(low+h)*.5,w-.18,.12,h-low,shade if inner else glass)
            bays=max(1,round(w/4.26));step=(w-.92)/bays
            for k in range(bays+1):
                i=.46+step*k
                F(i,.21,(low+h)*.5,.46 if inner else .84,.54,h-low,white if inner else terra)
                if k<bays:
                    F(i+step*.5,.16,(low+h)*.5,.094,.13,h-low,metal)
            for f in range(int(open_base),round(h/4.3)):
                z=f*4.3
                F(w*.5,.17,z+.43,w-.08,.38,.83,terra if not inner else stone)
                F(w*.5,.23,z+3.74,w-.39,.18,.08,metal)
                if inner and f:
                    F(w*.5,.92,z+.03,w,1.93,.27,white)
                    for v in [.48,1.18]:F(w*.5,1.75,z+v,w,.1,.09,steel)
                    for k in range(bays+1):
                        F(.46+k*step,1.75,z+.67,.095,.1,1.16,steel)
                else:
                    F(w*.5,.36,z+.86,w,.84,.17,white)
            F(w*.5,.28,h,w+.06,1.09,.43,white)
            F(w*.5,.02,h+.59,w,.32,.84,terra)
        def shelter(P,Q,depth):
            x,y=P;dx=Q[0]-x;dy=Q[1]-y
            length=hypot(dx,dy);a=atan2(dy,dx)
            def S(i,j,z,w,d,h,m):
                b(x+i*cos(a)-j*sin(a),y+i*sin(a)+j*cos(a),z,w,d,h,m,a)
            S(length*.5,0,4.18,length,depth,.32,white)
            S(length*.5,0,4.39,length,depth-.4,.11,steel)
            for j in (-1,1):
                S(length*.5,j*(depth*.5-.08),4.47,length,.16,.28,metal)
            spans=round(length/6.2)
            for k in range(spans):
                i=length*(k+.5)/spans
                S(i,0,3.94,.34,depth-.24,.27,stone)
                S(i+1.4,0,3.95,.28,1.64,.12,white)
                X=x+i*cos(a);Y=y+i*sin(a)
                pole(X,Y,4,.31,white);pole(X,Y,.43,.41,dark)
                rock(X,Y,.81,.81)
        lamp,bike,_,bin_pair,drain,lid,colors=street.build(g)
        # Centre, measured inner rectangle, front and back junctions.
        halls=[(112.535,341.305,-10.63,13.53,-20.85,17.92,(138.61,297.57),(84.08,382.27)),
               (186.715,387.39,-10.67,13.31,-19.75,18.70,(212.61,344.86),(155.49,427.63)),
               (262.74,434.22,-11.51,13.16,-20.96,16.98,(286.28,391.92),(229.29,474.50))]
        a=.553
        for num,(X,Y,left,right,front,back,lake,road) in enumerate(halls,1):
            def pt(i,j):return X+i*cos(a)-j*sin(a),Y+i*sin(a)+j*cos(a)
            def B(i,j,z,w,d,h,m):b(*pt(i,j),z,w,d,h,m,a)
            def wing_box(i,j,I,J,lo=0):
                B((i+I)/2,(j+J)/2,(lo+21.5)/2,I-i,J-j,21.5-lo,terra)
                B((i+I)/2,(j+J)/2,21.56,I-i,J-j,.25,stone)
                if not lo:rock(*pt((i+I)/2,(j+J)/2),I-i,J-j,a)
            pad(*pt(0,-2.5),70,82,.073,stone,a)
            path([lake,pt(-1,-34)],5,z=.077)
            path([road,pt(-3,34)],4,z=.078)
            for i,I in [(-30.48,left),(right,30.48)]:wing_box(i,-35.3,I,35.3)
            # Two walk-through breezeways lead from the lakeside to the road.
            for j,J in [(-35.3,front),(back,35.3)]:
                c=-3 if j>0 else 0
                wing_box(left,j,c-5.2,J);wing_box(c-5.2,j,c+5.2,J,4.33);wing_box(c+5.2,j,right,J)
                B(c,(j+J)/2,4.31,10.46,J-j,.19,white)
                for k in (-1,1):
                    B(c+k*5.16,(j+J)/2,1.95,.15,J-j-.14,3.9,glass)
                    for m in range(11):B(c+k*5.06,j+.2+(J-j-.4)*m/10,2.1,.13,.136,4.2,metal)
                    for m in (-1,1):B(c+k*4.94,(j+J)*.5+m*.19,1.41,.13,.066,1.06,metal)
                    B(c+k*3.6,(j+J)*.5,4.14,.32,J-j-1,.13,metal)
            for outline,interior in [([(-30.48,-35.3),(30.48,-35.3),(30.48,35.3),(-30.48,35.3)],False),
                                     ([(left,front),(left,back),(right,back),(right,front)],True)]:
                for (i,j),(I,J) in zip(outline,outline[1:]+outline[:1]):
                    if j!=J:frontage(pt(i,j),pt(I,J),21.5,False,interior)
                    else:
                        side=5.2 if I>i else -5.2
                        c=-3 if j>0 else 0
                        for l,r in [(i,c-side),(c-side,c+side),(c+side,I)]:
                            frontage(pt(l,j),pt(r,J),21.5,l==c-side,interior)
            number('A'+str(num),pt(-8,-35.975),a)
            for s in [-1,1]:
                shelter(pt(s*4.85,-38.04),pt(s*30.48,-38.04),5.52)
                B(s*20,-21,22.85,9,6,2.5,terra)
                B(s*20,-21,24.17,9.6,6.6,.26,white)
                for k in range(5):B(s*20,-24.05,22.24+k*.3,7,.24,.14,steel)
                for k in range(6):
                    B(s*21,5+k*3.7,22.16,5.2,2.45,.96,stone)
                    B(s*21,5+k*3.7,22.7,4.74,2.1,.15,lawn)
                for k in [-9.7,6.8]:
                    i=7.64*s
                    B(i,k,.265,3.16,8.5,.42,stone)
                    B(i,k,.495,2.74,8.01,.12,grass)
                    rock(*pt(i,k),3.16,8.5,a);tree(*pt(i,k),9.7,'tree',.55)
                    for m in range(7):
                        tree(*pt(i+s*1.16,k+(m-3)*1.1),.83,'bush',.55)
                    for m in range(4):B(i-(1.06+.16*m)*s,k,.58,.13,7.3,.08,wood)
            # Keep the centre of the column row clear at each entrance.
            B(0,-38.04,4.18,9.7,5.52,.32,white)
            B(0,-38.04,4.39,9.7,5.12,.11,steel)
            for k in range(-4,5):B(k,-38.04,3.94,.16,5.24,.23,metal)
            for k in range(6):
                i=12+k*1.04
                B(i-.51,-42.15,.082,.056,2.44,.016,white)
                if k==5:continue
                bike(*pt(i,-42.15),a+pi*.5+.12*sin(k*3),colors[k])
                rock(*pt(i,-42.15),.89,2,a)
            lamp(*pt(21,-43),1);rock(*pt(21,-43),.48,.48)
            drain(*pt(-14,-42.7));lid(*pt(-17,-42.7))
            bin_pair(*pt(-26,-41.5));rock(*pt(-26,-41.5),1.08,1.1)
            for i in [-23,24]:tree(*pt(i,-42.2),8.4,'palm')
            if num>1:
                p=pt(-30.48,-38.04)
                shelter(previous,p,5.4)
                x,y=previous
                pad((x+p[0])/2,(y+p[1])/2,hypot(p[0]-x,p[1]-y)+1,6.2,.074,stone,atan2(p[1]-y,p[0]-x))
            previous=pt(30.48,-38.04)
        sign(139.38,307.34,'A1 教学楼','韵湖 →')
        # The angular A4 wing straddles a footway. Keep a clear passage
        # between its two ground-floor sections and retain the curved annexe.
        a=.576
        def loc(i,j):return 382.95+i*cos(a)-j*sin(a),446.12+i*sin(a)+j*cos(a)
        def slab(points,z,h,m):
            face(points,h,m);face(points[::-1],z,m)
            for P,Q in zip(points,points[1:]+points[:1]):
                g.face([(*P,z),(*Q,z),(*Q,h),(*P,h)],m)
        south=[(-47.25,-4),(-39.54,-31.48),(0,-31.48),(0,-4)]
        north=[(0,4),(0,32.86),(-27.01,32.86),(-27.01,52.34),(-39.58,52.34),(-47.86,4)]
        for q in (south,north):
            pts=[loc(*p) for p in q]
            block(pts);slab(pts,.04,25.8,terra)
            for P,Q in zip(pts,pts[1:]):frontage(P,Q,25.8)
        passage=[loc(*p) for p in [(-47.25,-4),(0,-4),(0,4),(-47.86,4),(-48.49,.34)]]
        slab(passage,4.28,25.8,terra)
        frontage(passage[1],passage[2],25.8,True)
        frontage(passage[3],passage[0],25.8,True)
        for i in range(5,47,6):
            for j in [-3.45,3.45]:
                pole(*loc(-i,j),4.32,.28,white);rock(*loc(-i,j),.57,.57,a)
            b(*loc(-i,0),4.19,2.34,.44,.2,white,a)
        for i in [-31,-12]:
            for j in [-18,18]:
                b(*loc(i,j),27.05,8,6,2.5,terra,a)
                b(*loc(i,j),28.38,8.6,6.6,.23,white,a)
        number('A4',loc(-32,-32.155),a)
        annexe=[(333.71,492.86),(347.16,472.16),(367.54,485.41),(364.28,490.76),
                (359.61,494.93),(353.93,497.56),(346.77,498.39),(339.75,496.75)]
        slab(annexe,0,12.9,terra);block(annexe)
        for P,Q in zip(annexe,annexe[1:]+annexe[:1]):frontage(P,Q,12.9)
        shelter(loc(-27,47),loc(-15.84,47),4.5)
        pad(*loc(-21.42,47),11.16,5.5,.072,stone,a)
        # Offset the west branch 3.4 m to clear the projecting A4 corner.
        path([(284.79,512.45),(306.86,477.77),(339.24,418.14),(366.72,379.63),
              (382.18,389.84),(390.9,375.54),(395.92,378.54),(400.48,381.28)],3.7,z=.068)
        path([(317.34,417.17),(342.1,419.99),(382.95,446.12),(405.49,460.81),(413.87,473.86)],4.5,z=.071)
        group(411.44,395.6,30.76,33.98,6,a-pi/2,'',1,True)
        number('A5',loc(-21.29,-48.89),a-pi/2)
    teaching_blocks()
    for x in (-10,10):
        for y in (128,162,219):
            for j in range(8):
                pole(x+j*.16,y,.031,.03,gold,.077)
    for s in (-1,1):
        for y in (-115,-69,-23,23,69):
            for j in range(8):
                pole(12*s,y+j*.36,.017,.064,metal,.069)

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
    lakeside_faculties()
    group(-279,-66,87,65,7,0,'B12',1)
    for x in (-275,-243):
        path([(x,-115),(x,-99)],5)
    for x in (-190,190):
        for y in [-142,-64,14,92]:
            tree(x,y,10,'palm')
    flush('校园 · 教学长廊与学院')
    # OSM relation 4097366 and way 306848028, centre and long-axis bearing.
    sports(-193.24,341.19,yaw=atan2(80.665,78.765),stand=True)
    sports(62,687,.82)
    gym(95,500)
    pad(204,551,70,58,.05,stone)
    for i in range(2):
        x=187+i*34;pad(x,551,26,50,.068,water);rock(x,551,26,50)
        for k in range(9):b(x-10+k*2.5,551,.08,.08,50,.045,white)
    for i in range(4):
        for j in range(4):
            x=[-267,-175,-68,53][i];y=568+58*j
            if i==3:continue
            group(x,y,64,23,7,0,'C'+str(i*4+j+1),3,j==0)
    for i in range(4):
        for j in range(2):group(175+i*94,710+j*86,65,31,6+i%3,0,'',3)
    for i in range(6):group(-258+i*90,871,68,36,7,0,'',3)
    for x in [187,221]:
        for j in range(10):
            X=x+(j-4.5)*2.5
            for y in (525,577):
                b(X,y,.23,.37,.37,.47,white);b(X,y,.51,.57,.57,.11,sky)
            for yy in range(527,576,4):beam((X-1.25,yy,.11),(X-1.25,yy+4,.11),.048,line if yy%8==2 else red)
    path([(155,588),(155,518),(253,518),(253,588)],3)
    group(584,664,80,40,9,0,'',2)
    for x,y in [(514,569),(662,457)]:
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
    if any(abs((x-X)*c-(y-Y)*sn)<W and abs((x-X)*sn+(y-Y)*c)<D for X,Y,W,D,c,sn in pitches):return False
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
places=([['礼仪广场',0,131,0,.112],['南门',-19,-31,-.38,.015],['E3 图书馆',0,184,0,.178],['红砖拱廊',-176,167,.052,.115],['曲水步桥',-60.22,424,0,.026],['滨水花园',-13,432,-1.05,.025],['双创中心',0,492,-.055,.147],['运动场',-115.57,827.51,-.0545,.012],['全校鸟瞰',-190,-339,0,-1.035,1200]] if gz else
 [['中心广场',0,164,0,.115],['正南门',-21,-214,-.38,.038],['棕榈大道',0,-133,0,.07],['图书馆',0,238,0,.226],['A1 教学楼',131,287,-.06,.32],['韵湖',218,334,2.15,-.044],['学术大讲堂',142,117,.15,.147],['运动场',-246.66,346.01,.8223,.023],['全校鸟瞰',107,-415,0,-1.043,1240]])
co=collection('漫游机位')
for i,(label,x,y,a,t,*height) in enumerate(places):
    cd=bpy.data.cameras.new(label);cam=bpy.data.objects.new(label,cd);co.objects.link(cam)
    cam.location=(x,y,height[0] if height else 1.84)
    cam.rotation_euler=Vector((sin(a)*cos(t),cos(a)*cos(t),sin(t))).to_track_quat('-Z','Y').to_euler()
    cd.clip_end=6500;cd.lens=20 if height else 21
    if not i:sc.camera=cam
    sc.timeline_markers.new(label,frame=i+1).camera=cam
sc.frame_end=len(places)
bpy.data.texts.new('About').write('云游华园 · 个人作品 | Geezer565 · CC BY 4.0 for original art. Map data © OpenStreetMap contributors (https://www.openstreetmap.org/copyright), ODbL 1.0. Edited map data: https://github.com/Geezer565/scut-campus-walk/tree/main/modeling/south')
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
