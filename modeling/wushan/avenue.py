from math import *
from random import Random
def build(g):
    import zhongshan_garden
    r=Random(1934);u=r.uniform; m=g.mat;b=g.box;c=g.cyl
    asphalt=m('沥青 · 中山路','#595957'); cur=m('侧石','#c0b9aa'); tile=m('广场·花岗砖','#bbb6aa')
    joint=m('条带石','#827e76');grass=m('grass · 草坪','#778c45')
    mark=m('反光路漆','#dad7c3');iron=m('铸铁','#304045',.35,.66);alu=m('铝','#adb0a6',.28,.7)
    wood=m('木条','#965734');glow=m('乳白灯罩','#ffedc8',.4,.1,.4);gold=m('黄线','#e9b45b');rub=m('轮胎','#181d21')
    colors=[m('车架'+str(j),a,.35,.2) for j,a in enumerate(['#eaaa21','#2a99b9','#4c9c82','#963924','#313a39'])]
    rnd=Random(5507)
    reflect=m('车灯反光片','#cb4822',.29,.21)
    blue=m('导向牌 · 墨绿','#11504c',.57,.23)
    lines=m('停车线 · 旧漆','#ddd8be')
    storm=m('雨水篦子','#495454',.65,.47)
    coal=m('暗格','#151f21')
    patina=m('旧铸铁','#6a6258',.67,.36)
    bark=m('木座 · 端面','#603a27')
    def lamp(x,y,s):
        c((x,y,0),(x,y,6.9),.107,iron,10,.056)
        c((x,y,0),(x,y,.6),.206,iron,10,.13)
        c((x,y,6.5),(x-1.3*s,y,7.19),.047,iron)
        b((x-1.43*s,y,7.22),(.86,.34,.12),iron)
        b((x-1.48*s,y,7.15),(.7,.29,.04),glow)
        for z in (1.1,1.23):c((x,y,z),(x,y,z+.066),.109,gold)
        b((x,y,.16),(.48,.48,.09),joint)
        for dx in (-.17,.17):
            for dy in (-.17,.17):
                c((x+dx,y+dy,.193),(x+dx,y+dy,.239),.03,alu,6)
        b((x,y-.1,.798),(.119,.014,.325),storm)
        for z in (.67,.91):c((x,y-.107,z),(x,y-.116,z),.013,alu,6)
        c((x,y,6.95),(x-.71*s,y,6.87),.035,iron,6)
        c((x,y,6.97),(x,y,7.055),.087,alu,8,.042)
    def bike(x,y,a,paint):
        if y<160 and ((x>0 and (22<=y<25.0 or 54<=y<58.38 or 95<=y<97.5)) or (x<0 and (54<=y<57.42 or 127<=y<130.0))):
            rnd.uniform(.056,.142);rnd.uniform(0,pi)
            return
        floor=.113 if y<160 else .006
        lean=rnd.uniform(.056,.142)
        def p(t,z,j=0):
            j+=z*lean
            return x+t*cos(a)-j*sin(a),y+t*sin(a)+j*cos(a),z+floor
        def bar(A,B,rad=.019,mt=paint):c(p(*A),p(*B),rad,mt,6)
        for i in (-.53,.53):
            for k in range(28):
                def w(k):return i+.326*cos(k*pi/14),.347+.326*sin(k*pi/14)
                bar(w(k),w(k+1),.023,rub)
                if k%2==0:bar(w(k),(i,.347),.004,alu)
        for A,B in [((-.53,.347),(-.24,.774)),((-.53,.347),(-.055,.3)),((-.055,.3),(-.24,.82)),((-.055,.3),(.38,.692)),((-.202,.651),(.4,.612)),((.53,.347),(.34,.85))]:bar(A,B,.024)
        bar((.34,.85),(.29,1),.02,alu);bar((.29,1,-.27),(.29,1,.27),.02,rub)
        bar((-.065,.30),(-.155,0,.163),.013,iron)
        g.ball(p(-.24,.846),(.126,.101,.041),rub,8)
        # Hubs, curved rear guard, chain and pedals in different positions.
        for i in (-.53,.53):
            bar((i,.347,-.056),(i,.347,.056),.041,alu)
        bar((-.055,.30,-.071),(-.055,.30,.071),.079,iron)
        bar((-.055,.30,-.074),(-.055,.30,-.071),.057,alu)
        phase=rnd.uniform(0,pi)
        for s in (-1,1):
            bar((-.53,.347+s*.037,-.056),(-.055,.3+s*.077,-.056),.009,rub)
            v=-.055+s*.144*cos(phase);h=.3+s*.144*sin(phase)
            bar((-.055,.3,s*.072),(v,h,s*.072),.014,alu)
            b(p(v,h,s*.121),(.07,.098,.033),rub,rot=(0,0,a))
            bar((.29,1,s*.157),(.23,.982,s*.28),.022,rub)
            bar((.25,.999,s*.173),(.296,.937,s*.215),.009,alu)
            bar((.43,.673,s*.145),(.53,.347,s*.045),.009,iron)
        bar((.32,.83),(.43,.83),.014,iron)
        for i in range(12):
            def fender(i,j):
                t=.72+i*.187
                return p(-.53+.374*cos(t),.347+.374*sin(t),j)
            g.face([fender(i,-.031),fender(i+1,-.031),fender(i+1,.031),fender(i,.031)],paint)
        b(p(-.873,.506),(.021,.064,.055),reflect,rot=(0,.45,a))
        if y>160:return
        for j in range(12):
            def rim(j,h):
                t=tau*j/12
                return p(.53+h*cos(t),.347+h*sin(t))
            g.face([rim(j,.296),rim(j+1,.296),rim(j+1,.308),rim(j,.308)],alu)
        bar((.407,.695,-.157),(.407,.695,.157),.013,iron)
        for z in (.681,.902):
            for j in (-.161,.161):
                bar((.419,z,j),(.724,z,j),.011,iron)
            for t in (.419,.724):bar((t,z,-.161),(t,z,.161),.011,iron)
        for t in (.419,.52,.617,.724):
            for j in (-.161,.161):bar((t,.681,j),(t,.902,j),.008,iron)
        for j in (-.103,-.052,0,.052,.103):
            bar((.724,.681,j),(.724,.902,j),.006,iron)
            bar((.419,.681,j),(.724,.681,j),.006,iron)
        b(p(.73,.804),(.01,.131,.068),paint,rot=(0,0,a))
        b(p(.74,.804),(.009,.055,.023),mark,rot=(0,0,a))
    def bench(x,y,s):
        for i in range(5):
            b((x+s*i*.101,y,.548),(.091,1.93,.05),wood)
        for i in range(4):b((x+s*(.47+.026*i),y,.667+.11*i),(.05,1.93,.094),wood)
        for j in (y-.73,y+.73):
            b((x+.21*s,j,.32),(.39,.061,.406),iron)
            c((x+.4*s,j,.43),(x+.545*s,j,.992),.026,iron)
            b((x+.21*s,j,.133),(.465,.141,.045),iron)
            for t in (.0,.4):
                c((x+s*t,j,.57),(x+s*t,j,.586),.014,alu,6)
            c((x+.045*s,j,.559),(x+.045*s,j,.777),.021,iron,8)
            b((x+.267*s,j,.786),(.483,.064,.054),bark)
    def bin_pair(x,y):
        b((x,y,.171),(.538,1.105,.107),storm)
        for s,coat in ((-1,colors[1]),(1,colors[2])):
            v=y+.262*s
            b((x,v,.521),(.437,.49,.62),iron)
            b((x,v,.854),(.49,.511,.098),coat)
            b((x,v,.905),(.349,.37,.018),coal)
            for t in (-1,1):
                b((x+.218*t,v,.548),(.014,.405,.397),storm)
                for j in range(5):
                    b((x+.233*t,v+.077*(j-2),.548),(.016,.055,.373),wood)
            b((x,v+s*.232,.98),(.101,.041,.312),iron)
        b((x,y,1.15),(.592,1.12,.089),iron)
        b((x,y,1.194),(.554,1.06,.02),alu)
    def drain(x,y):
        b((x,y,.007),(.415,.816,.006),patina)
        b((x,y,.011),(.35,.751,.003),coal)
        for i in range(13):b((x,y+(i-6)*.058,.014),(.355,.027,.004),storm)
        b((x,y,.017),(.029,.765,.004),patina)
    def lid(x,y):
        for rad,z,ma in ((.398,.008,storm),(.355,.011,coal),(.342,.014,patina),(.27,.016,storm)):
            c((x,y,z-.004),(x,y,z),rad,ma,36)
        for i in range(14):
            a=i*pi/7
            b((x+.304*cos(a),y+.304*sin(a),.016),(.034,.079,.005),iron,rot=(0,0,a))
        for i in range(-3,4):
            for j in range(-3,4):
                if i*i+j*j<=11:b((x+i*.073,y+j*.073,.018),(.054,.014,.005),patina,rot=(0,0,.7854*(-1)**j))
    for s in (-1,1):
        for y in range(7,150,12):drain(7.33*s,y+.43*s)
        for y in (16.,49.,83.,115.):bin_pair(s*14.54,y+1.91)
        for y in (22.2,54.6,95.1,127.5):
            for t in (-1,1):
                b((12.56*s+t*1.029,y+2.03,.115),(.059,5.14,.005),lines)
                b((12.56*s,y+2.03+t*2.57,.115),(2.12,.059,.005),lines)
    for x,y in ((-4.87,-8.4),(3.38,6.64),(5.61,46.53),(6.39,62.4),(-4.25,86.4),(2.02,118.06)):lid(x,y)
    # Small bilingual direction blades by the library, outside the road edge.
    x=8.81;y=67.9
    c((x,y,.125),(x,y,2.97),.067,iron,12)
    c((x,y,.115),(x,y,.492),.157,storm,10,.095)
    for z,txt,eng,dx,dy in [(2.68,'一号楼','Block 1',0,1),(2.19,'图书馆','Library',1,0)]:
        b((x,y-.113,z),(1.49,.109,.473),alu)
        b((x,y-.175,z),(1.467,.017,.447),blue)
        g.text(txt,(x-.133,y-.1838,z+.068),.222,mark,.006,style="bold")
        g.text(eng,(x-.133,y-.1838,z-.117),.103,mark,.004,style="sans")
        def pt(h,w):return (x+.496+h*dx-w*dy,y-.191,z+h*dy+w*dx)
        g.face([pt(a,w) for a,w in ((-.12,-.024),(.014,-.024),(.014,-.084),(.132,0),(.014,.084),(.014,.024),(-.12,.024))],mark)
    b((0,-15.45,-.056),(60,31.1,.113),tile)
    b((0,79.5,-.046),(16,159,.1),asphalt)
    b((0,229,-.046),(223,120,.097),tile)
    for i in range(7,159,6):b((0,i,.006),(.115,2.5,.003),gold)
    for y in (11,151):
        for i in range(-10,11):b((i*.72,y,.009),(.385,3.2,.006),mark)
    for s in (-1,1):
        for i in range(4):
            x=s*(14.4+i*4.1)
            for y in range(-55,-5,9):
                # Keep all later avenue placements on the same random sequence.
                tx,ty,h=x+u(-1,1),y+u(-1,1),u(9.6,14.4)
                if y>-31:g.tree(tx,ty,.05,h,'flower' if i==0 and y%2 else 'palm' if i==1 else 'tree')
                for j in range(6):
                    tx,h=x+u(-1,1),u(.8,1.45)
                    if y>-31:g.tree(tx,y+j*1.5,0,h,'bush')
        b((s*21,-16.75,.047),(17.5,28.5,.09),grass)
        b((s*7.63,79.5,.007),(.11,159,.004),mark)
        b((s*12.6,79.5,.03),(9.2,159,.162),tile)
        b((s*9.78,80,.118),(3.45,156,.018),grass)
        for i in range(157):b((s*8.05,1.5+i,.078),(.178,.982,.158),cur)
        for j in range(19):
            y=6+8.1*j
            g.tree(s*u(9.34,10.4),y,.114,u(11.8,16.6),'tree' if j%3 else 'palm')
            g.tree(s*16.4,y+1.2,.114,u(9,14.8)) if j%4!=2 else None
            if j%3==0:lamp(s*8.48,y+3.2,s)
            if j%4==1:bench(s*14.15,y+3,s)
            if j in (2,6,11,15):
                for i in range(r.randint(3,6)):bike(s*12.53,y+i*.83,u(-.52,.67)+(pi if s==1 else 0),r.choice(colors))
            for i in range(6):g.tree(s*9.47,y+1.24*i,.11,u(.68,1.22),'bush')
        for i in range(6):b((s*(9+i*3),-15.5,.002),(.126,31,.002),joint)
        for x,w,y,d in [(s*14,23,199,56),(s*54,31,199,55),(s*91,37,223,104),(s*14,19.8,248,18.7)]:
            if w!=23:
                b((x,y,.083),(w,d,.166),cur);b((x,y,.148),(w-.35,d-.35,.12),grass)
            if y==248:
                for j in range(40):
                    for k in (-1,1):
                        g.tree(x+k*9.5,y-8.94+j*.455,.21,u(.56,.72),'bush')
                        g.tree(x-9.5+j*.49,y+k*8.95,.21,u(.56,.72),'bush')
            else:
                for a in range(round(w/9)):
                    for j in range(round(d/10)):
                        dx,dy,h=u(-1,1),u(-1,1),u(10,17)
                        if w==23: zhongshan_garden.tree(g,s,a,j,dx,dy,h)
                        else: g.tree(x-w/2+5+a*9+dx,y-d/2+4.5+j*10+dy,.21,h,'palm' if a==0 else 'tree')
        for j in range(9):
            g.tree(s*26.9,174+6.4*j,0,u(11,15),'palm')
        for y in range(175,276,20):lamp(s*37.7,y,s)
        for i in range(3):
            for j in range(5):bike(s*(46.8+7*i),265+j*.75,u(-.32,.32),r.choice(colors))
    for y in range(171,284,6):b((0,y,.004),(146,.19,.003),joint)
    for x in range(-66,67,6):b((x,227,.005),(.163,116,.003),joint)
    for i in range(4):b((-1,248,.09+i*.178),(9.1-i*.48,5-i*.45,.18),joint if i==3 else cur)
    for x in (-3.6,-1,1.6):
        h=18 if x==-1 else 15.5
        c((x,248,.71),(x,248,h),.109,alu,16,.054);g.ball((x,248,h),(.115,)*3,gold)
    flag=m('织物·迎风','#ce2225'); star=m('织物·星','#ffdb42')
    def fp(x,z):return (-.915+x,248+.17*x*sin(x*3.45+z*.68),17.76-z-.055*x)
    for i in range(144):
        for j in range(40):
            g.face([fp(k*.064/3,l*.0512) for k,l in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]],flag)
    def dep(a):
        xx,yy,zz=fp(*a)
        return xx,yy-.005,zz
    def divide(A,B,C,n):
        if n==0:
            g.face([dep(A),dep(B),dep(C)],star);return
        def mid(t,v):return ((t[0]+v[0])*.5,(t[1]+v[1])*.5)
        ab=mid(A,B);bc=mid(B,C);ca=mid(C,A)
        for x,y,z in [(A,ab,ca),(ab,B,bc),(ca,bc,C),(ab,bc,ca)]:divide(x,y,z,n-1)
    for x,z,R in [(.512,.512,.3072),(1.024,.2048,.1024),(1.2288,.4096,.1024),(1.2288,.7168,.1024),(1.024,.9216,.1024)]:
        a=0 if x==.512 else atan2(.512-x,z-.512)
        def pt(j):
            t=pi*j/5+a;q=R if j%2==0 else .382*R
            return x+sin(t)*q,z-cos(t)*q
        for j in range(10):divide((x,z),pt(j),pt(j+1),4 if R>.2 else 3)
    leaves=[m('落叶'+str(i),a) for i,a in enumerate(['#ba742e','#a18434','#88762e','#735331','#7c6c38'])]
    sedge=[m('叶片·沿阶草'+str(i),a) for i,a in enumerate(('#476132','#72833e','#809b52','#2e5029'))]
    # Individual arching blades at the kerb. Keep the grilles clear.
    for j in range(490):
        x=rnd.uniform(8.24,8.77);y=rnd.uniform(40,84)
        for k in range(rnd.randint(8,13)):
            a=k*2.4+rnd.uniform(-.25,.25)
            dx,dy=cos(a),sin(a)
            ht=rnd.uniform(.095,.38);d=rnd.uniform(.04,.183);w=rnd.uniform(.006,.014)
            g.face([(x-.018*dx,y-.018*dy,.125),
                    (x+d*.35*dx-w*dy,y+d*.35*dy+w*dx,.126+ht*.83),
                    (x+d*dx,y+d*dy,.125+ht*rnd.uniform(.59,1.16)),
                    (x+d*.35*dx+w*dy,y+d*.35*dy-w*dx,.126+ht*.83)],rnd.choice(sedge))
    for y0 in (43.43,55.43,67.43,79.43):
        for j in range(35):
            x=rnd.uniform(7.738,7.94);y=y0+rnd.gauss(.045,.645)
            a=rnd.gauss(1.2,.72);l=rnd.uniform(.043,.084)
            g.face([(x+l*(k*cos(a)-u0*sin(a)),y+l*(k*sin(a)+u0*cos(a)),.009+z)
                    for k,u0,z in ((-1,0,.005),(0,.29,.019),(1,0,.001),(0,-.3,.004))],rnd.choice(leaves))
    for i in range(8800):
        x=u(-15,15);y=u(-55,152)
        if y<-31 or (y>0 and abs(x)<5 and r.random()<.81):continue
        z=.013 if abs(x)<8 or y<0 else .136
        t=u(0,6.28);l=u(.044,.117)
        g.face([(x+cos(t)*l*a-sin(t)*l*k,y+sin(t)*l*a+cos(t)*l*k,z+h) for a,k,h in [(-1,0,0),(0,.35,.006),(1,0,.012),(0,-.35,0)]],r.choice(leaves))

    # 一号楼前两侧花坛，参照市住建局综合教学楼南面照片。
    lettering=m('校训 · 暖白字','#f7efdc',.46,.12)
    board=m('校训 · 绛红底','#762b33',.62)
    for s,txt in [(-1,'博學慎思'),(1,'明辨篤行')]:
        x=3+s*19.5
        b((x,272.3,.182),(14.8,3.15,.365),joint)
        b((x,272.3,.436),(14.6,3.03,.24),grass)
        for j in range(24):
            for k in range(3):g.tree(x+(j-11.5)*.586,271.2+k*.91,.5,u(.44,.68) if k==0 else u(1.44,1.84),'bush')
        for i,char in enumerate(txt):
            xx=x+(i-1.5)*3.26
            # Inclined faces and the short plinths visible in the frontal photograph.
            tilt=-.46
            b((xx,270.69,.369),(2.09,1.62,.57),board)
            b((xx,270.69,.688),(2.07,1.56,.123),joint)
            b((xx,270.69,1.55),(2.09,.19,1.87),board,rot=(tilt,0,0))
            for side in (-.81,.81):
                c((xx+side,271.25,.52),(xx+side,270.99,1.91),.067,iron)
            strokes=type(g)()
            strokes.text(char,(0,-.095,0),1.49,lettering,.031,style='motto')
            for mtl,(verts,faces) in strokes.buf.items():
                g.mesh([(xx+a,270.69+d*cos(tilt)-h*sin(tilt),1.55+d*sin(tilt)+h*cos(tilt)) for a,d,h in verts],faces,mtl)

    # 励吾楼前新校训石，外轮廓与字位参照 Tim Wu 的 SCUT New Motto Stone.jpg。
    # 图片坐标换算为同一石面上的位置，确保题字边缘和落款也贴在石面上。
    profile=[(1190,2060),(2580,2060),(2880,2020),(3040,1910),(3010,1710),
             (2940,1440),(2850,1300),(2720,1190),(2570,1120),(2390,1080),
             (2250,1095),(2050,1055),(1850,1060),(1650,1130),(1510,1170),
             (1320,1280),(1120,1365),(1040,1430),(978,1520),(989,1770),(1090,1940)]
    scale=.00348
    def rock(u,v,d=0,s=1):
        return 2.5+(u-2000)*scale*s,583.70+d,.087+(2045-v)*scale*s
    rings=[(0,.975),(.076,.985),(.31,.997),(.77,1),(1.86,.966),(2.52,.83),(2.66,.69)]
    verts=[rock(u,v,d,s) for d,s in rings for u,v in profile]
    n=len(profile)
    faces=[tuple(range(n)),tuple(reversed(range(len(verts)-n,len(verts))))]
    for i in range(len(rings)-1):
        for j in range(n):
            a=i*n+j; k=i*n+(j+1)%n
            faces.append((k,a,a+n,k+n))
    g.mesh(verts,faces,m('校训石 · 黄蜡花岗岩','#8f775d',.92))
    ink=m('校训石 · 墨色','#392d37',.81)
    for char,u,v,h in [('博',2638,1362,219),('學',2668,1654,233),
                       ('慎',2403,1366,214),('思',2437,1656,213),
                       ('明',2113,1370,208),('辨',2151,1664,236),
                       ('篤',1891,1364,202),('行',1913,1660,223),
                       ('款',1673,1542,485),('署',1532,1551,302),
                       ('年',1437,1653,231),('印',1536,1759,48)]:
        g.text(char,rock(u,v),scale*h,ink,.005,style='motto')
    zhongshan_garden.build(g)
