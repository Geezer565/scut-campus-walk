from math import *
from random import Random
def build(g):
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
        floor=.078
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
        b((x,y,0.08),(.415,.816,.006),patina)
        b((x,y,0.084),(.35,.751,.003),coal)
        for i in range(13):b((x,y+(i-6)*.058,0.087),(.355,.027,.004),storm)
        b((x,y,0.09),(.029,.765,.004),patina)
    def lid(x,y):
        for rad,z,ma in ((.398,.008,storm),(.355,.011,coal),(.342,.014,patina),(.27,.016,storm)):
            c((x,y,z+.069),(x,y,z+.073),rad,ma,36)
        for i in range(14):
            a=i*pi/7
            b((x+.304*cos(a),y+.304*sin(a),.089),(.034,.079,.005),iron,rot=(0,0,a))
        for i in range(-3,4):
            for j in range(-3,4):
                if i*i+j*j<=11:b((x+i*.073,y+j*.073,.091),(.054,.014,.005),patina,rot=(0,0,.7854*(-1)**j))
    return lamp,bike,bench,bin_pair,drain,lid,colors
