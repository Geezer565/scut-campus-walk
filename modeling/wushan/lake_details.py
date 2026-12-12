"""Lake details in campus coordinates. Pavilion profile and rail colours follow
lake-ref3.jpg. Small fittings, masonry joints, planting and seating are inferred.
Bank lines © OpenStreetMap contributors, ODbL 1.0 (layout.json).
"""
from math import atan2, cos, sin, hypot, tau, pi
from pathlib import Path
from random import Random
import json


def build(g):
    rng = Random(7215)
    rand, pick = rng.uniform, rng.choice
    box, face, tube = g.box, g.face, g.cyl
    def mat(n,c,r=.69,m=0):return g.mat('湖畔 · '+n,c,r,m)
    stone=mat('湖石','#ac9d8a')
    seam=mat('石灰缝','#716d62')
    facing=[mat('砌石'+str(k),c) for k,c in enumerate(('#948675','#827664','#887c6b','#857c6f','#968b78'))]
    wet=[mat('潮湿石'+str(k),c,.41) for k,c in enumerate(('#4b503d','#615c47','#535944'))]
    cap=mat('石栏缘','#ded3bd')
    red=mat('柱头朱漆','#894930',.43)
    trim=mat('赭色压线','#c39864',.51)
    gold=mat('脊饰黄铜','#c6af79',.33,.38)
    lacquer=mat('深褐木','#5e3021',.47)
    jade=mat('翡翠釉','#507163',.3)
    tile=mat('墨绿釉','#385248',.35)
    glaze=mat('青瓦端','#687a60',.34)
    metal=mat('灰铁','#35413d',.42,.58)
    pewter=mat('白铜','#acaa95',.28,.72)
    teak=[mat('樟木'+str(i),c,.57) for i,c in enumerate(('#855333','#98633d','#926040','#9c6d46'))]
    blades=[mat('菖蒲'+str(i),c) for i,c in enumerate(('#466635','#355927','#95a451','#809847','#557534','#a39356','#657e36'))]
    pads=[mat('睡莲'+str(i),c,.38) for i,c in enumerate(('#496f43','#608755','#6d9148','#467553','#79934c','#69823f'))]
    cream=mat('玉白瓣','#fff6dc');rose=mat('粉瓣','#efb5ba');seed=mat('莲蕊','#d8a343')
    X,Y=-410,511.35
    def P(i,u,v,h):
        return X+u*cos(i*pi/2)-v*sin(i*pi/2),Y+u*sin(i*pi/2)+v*cos(i*pi/2),h
    def trimbox(i,u,v,z,w,d,h,m):box(P(i,u,v,z),(w,d,h),m,(0,0,i*pi/2))
    # Solid stone-faced plinth visible above the water in the 2024 west
    # lake photograph (section 09, https://www.sohu.com/a/799604504_121124300).
    box((X,Y,.534),(3.481,3.481,1.149),stone)
    box((X,Y,.104),(3.523,3.523,.216),wet[0])
    box((X,Y,1.037),(3.638,3.638,.161),seam)
    for u in (-5.61,-8.31):
        h=1.353+.165*(u+2.80)
        for s in (-1,1):
            box((X+u,Y+.818*s,h/2-.011),(.259,.265,h+.024),stone)
            box((X+u,Y+.818*s,.087),(.265,.27,.206),wet[1])
    lattice=mat('透花格栅','#365644')
    for i in range(4):
        # Paired pierced screens and stepped white lintel.
        for k in (-1,1):
            trimbox(i,1.975,k*.348,4.287,.103,.662,.057,cap)
            trimbox(i,1.974,k*.758,4.242,.11,.219,.075,cap)
            trimbox(i,1.966,k*.917,4.183,.108,.166,.073,cap)
            trimbox(i,1.948,k*1.33,4.119,.124,.734,.081,cap)
            for q in (-1,1):
                trimbox(i,1.949,k*.354+q*.315,4.418,.069,.047,.222,lattice)
            for j in range(4):
                v=k*.354+(j-1.5)*.151
                for a in (-1,1):
                    for t in (-1,1):
                        tube(P(i,1.948,v+t*.079,4.414),P(i,1.948,v,4.414+a*.106),.018,lattice,5)
        trimbox(i,1.755,0,.137,.021,3.12,.147,wet[i%3])
    for i in range(4):
        # Drip moulding, individual rounded ceramic ends, returning hip ridge.
        def roof(u,v,d=0):
            return P(i,u,v,5.26+2.14*(1-u/3.21)**3.5+.91*(abs(v)/3.21)**5+d)
        for j in range(32):
            l=3.21*(j/16-1);r=l+3.21/16;v=(l+r)*.5
            tube(roof(3.21,l,-.05),roof(3.21,r,-.05),.027,tile,6)
            tube(roof(3.21,l,-.131),roof(3.21,r,-.131),.025,trim,6)
            tube(roof(3.13,v,.017),roof(3.21,v,.017),.063,tile,8)
            z=roof(3.21,v,.017)[2]
            tube(P(i,3.202,v,z),P(i,3.294,v,z),.058,pick([tile,jade]),10)
            tube(P(i,3.293,v,z),P(i,3.306,v,z),.042,glaze,10)
            tube(P(i,3.305,v,z),P(i,3.311,v,z),.013,glaze,8)
            # Distinct timber ends and soffit boarding, following the upturn.
            for k in range(4):
                a=3.21-.272*k;b=a-.272
                tube(roof(a,v*a/3.21,-.156),roof(b,v*b/3.21,-.156),.032,stone,5)
        for k in range(12):
            a=3.21-.084*k;b=a-.084
            tube(roof(a,a,-.125),roof(b,b,-.125),.079,lacquer,6)
            tube(roof(a,a,-.178),roof(b,b,-.178),.038,trim,6)
        for s in [-1,1]:
            for j,z in enumerate([4.504,4.572,4.685,4.873,5.01]):
                trimbox(i,1.936,s*.848,z,.065,1.702,.028,[seam,cap,red,trim,jade][j])
            # Stepped bracket and two cheek pieces at the beam joint.
            u=s*1.82
            for j,(z,w,d,h,m) in enumerate([(4.435,.344,.34,.09,cap),(4.503,.405,.45,.063,stone),
                    (4.615,.469,.506,.066,lacquer),(4.805,.507,.614,.091,red),
                    (4.918,.51,.765,.11,jade),(4.984,.55,.73,.038,trim),(5.064,.572,.952,.117,lacquer)]):
                if s==1 or d>w+.016:trimbox(i,1.82,u,z,w,d,h,m)
            for j in [-1,1]:
                v=1.82+j*.083
                A=P(i,v,s*1.696,4.137);B=P(i,v,s*1.27,4.555)
                tube(A,B,.039,red,5)
            tube(P(i,1.925,s*1.721,4.402),P(i,1.991,s*1.721,4.402),.029,gold,9)
        # Continuous stone base and occasional dark lake stain on the columns.
        trimbox(i,1.57,1.57,.972,.465,.474,.297,seam)
        trimbox(i,1.57,1.57,.79,.536,.535,.089,stone)
        trimbox(i,1.82,1.82,1.852,.399,.398,.068,stone)
        trimbox(i,1.82,1.82,1.9,.331,.33,.033,cap)
        for j in range(8):
            v=1.57-.214+.0535*j
            face([P(i,1.787,v,.019),P(i,1.787,v+.054,.019),
                  P(i,1.787,v+.054,rand(.16,.244)),P(i,1.787,v,rand(.13,.228))],pick(wet))
        # A stone block transition below the parapet, with a narrow underside bead.
        trimbox(i,2.742,0,1.452,.105,5.56,.043,cap)
        trimbox(i,2.723,0,1.111,.127,5.442,.065,seam)
        trimbox(i,2.748,0,1.173,.099,5.495,.066,stone)
        trimbox(i,2.79,0,1.505,.078,5.622,.026,cap)
        for j in range(10):
            trimbox(i,2.764,-2.475+.55*j,1.31,.022,.54,.204,pick(facing))
        # Rail patterns in the openings. Keep the west bridge landing clear.
        spans=[(-2.64,2.64)] if i!=2 else [(-2.64,-1.04),(1.04,2.64)]
        for a,b in spans:
            n=round((b-a)/.72)
            for j in range(n):
                v=a+(j+.5)*(b-a)/n
                def ring(t):return P(i,2.65,v+.159*cos(t),1.861+.155*sin(t))
                for k in range(12):
                    tube(ring(k*tau/12),ring((k+1)*tau/12),.018,tile,5)
                for k in (-1,1):
                    trimbox(i,2.659,v+k*.205,1.86,.055,.045,.059,jade)
                trimbox(i,2.645,v,2.117,.088,.087,.063,stone)
                trimbox(i,2.645,v,2.424,.082,.084,.061,stone)
            trimbox(i,2.649,(a+b)/2,2.531,.157,b-a,.08,cap)
        for z,w,d in [(5.046,.035,3.29),(4.941,.028,3.45)]:
            trimbox(i,1.653,0,z,w,d,.048,trim)
    for j in range(5):
        tube((X,Y,7.34+j*.071),(X,Y,7.37+j*.071),.156+j*.009,gold,20)
    for j in range(10):
        a=tau*j/10
        tube((X+.17*cos(a),Y+.17*sin(a),7.65),(X+.092*cos(a),Y+.092*sin(a),8.098),.008,trim,5)
    for side in (-1,1):
        for k in range(4):
            box((X,Y+side*(2.228+k*.088),2.067),(4.972,.082,.023),teak[k])
        tube((X-2.74,Y+side*.86,1.289),(X-8.655,Y+side*.86,.31),.081,seam,6)
    for j in range(19):
        box((X-2.93-.315*j,Y,1.506-.052*j),(.039,1.978,.025),stone)
    # Reading traces on the south bench.
    for j in range(6):
        box((X+.754,Y-2.337,2.087+j*.003),(.236,.149,.0032),cream,(0,0,-.24-.007*j))
    box((X+.754,Y-2.337,2.106),(.241,.154,.006),tile,(0,0,-.275))
    tube((X+.443,Y-2.333,2.079),(X+.443,Y-2.333,2.302),.041,pewter,14)
    tube((X+.443,Y-2.333,2.301),(X+.443,Y-2.333,2.331),.043,metal,14)

    # Stone revetments. The lake boundary winds clockwise, the island counterclockwise.
    data=json.loads(Path(__file__).with_name('layout.json').read_text(encoding='utf8'))
    def reeds(x,y,h):
        for j in range(14):
            a=j*2.399+rand(-.3,.3)
            dx=cos(a);dy=sin(a);l=h*rand(.4,1.14);r=rand(.12,.52)*l;w=rand(.014,.038)
            def leaf(t,side):
                f=r*(.19+t*t)
                return (x+dx*f-w*dy*side,y+dy*f+w*dx*side,.003+l*t*(1.18-.46*t))
            g.mesh([leaf(0,-.5),leaf(0,.5),leaf(.52,1),leaf(.52,-1),leaf(1,0)],[(0,1,2,3),(3,2,4)],pick(blades))
    occupied=[]
    def lily(x,y,r):
        if any((x-u)**2+(y-v)**2<(.92*(d+r))**2 for u,v,d in occupied):return
        occupied.append((x,y,r))
        z=rand(.024,.039);a=rand(0,tau)
        v=[(x,y,z)]
        for j in range(12):
            t=a+5.84*j/11;s=r*rand(.91,1.1)
            v.append((x+s*cos(t),y+.855*s*sin(t),z+rand(.001,.018)))
        g.mesh(v,[(0,j,j+1) for j in range(1,12)],pick(pads))
        if rng.random()<.059:
            m=pick([cream,rose]);x+=r*.7
            tube((x,y,.017),(x,y,.121),.007,blades[2],5)
            for k in range(10):
                t=tau*k/10;dx=.073*cos(t);dy=.073*sin(t)
                face([(x,y,.102),(x+dx*.51-dy*.29,y+dy*.51+dx*.29,.118),(x+dx,y+dy,rand(.129,.162)),
                      (x+dx*.51+dy*.29,y+dy*.51-dx*.29,.118)],m)
            g.ball((x,y,.125),(.019,.019,.023),seed,6)
    def shore(p,kind):
        for (x,y),(u,v) in zip(p,p[1:]+p[:1]):
            L=hypot(u-x,v-y)
            if L<.08:continue
            east=kind==1;island=kind==2
            if east and (max(y,v)<540 or L<200):continue
            if kind==0 and not (x<-399 and u<-398 and 465<y<565):continue
            dx=(u-x)/L;dy=(v-y)/L;angle=atan2(dy,dx)
            def pt(t,d):return x+t*dx+d*dy,y+t*dy-d*dx
            def slab(t,d,h,w,a,b,m):box((*pt(t,d),h),(w,a,b),m,(0,0,angle))
            n=max(1,round(L/(1.63 if east else .875)))
            for k in range(n):
                t=(k+.5)*L/n;d=.029 if island else .287
                slab(t,d,.269 if not island else .464,L/n-.017,.044,.338 if not island else .604,pick(facing))
                slab(t,d+.006,.073,L/n-.006,.059,rand(.115,.211),pick(wet))
                if not east:
                    slab(t,.114 if island else .211,.831 if island else .498,L/n-.022,.197 if island else .255,.113,pick([stone,stone,cap]))
                if kind==0 and not 508<pt(t,0)[1]<514:
                    slab(t,-.025,.795,L/n+.015,.059,.057,seam)
            for j in range(int(L*1.29)+1):
                t=rand(.12,.88)*L
                if (kind==0 and (480<pt(t,0)[1]<487 or 508<pt(t,0)[1]<514)) or (island and pt(t,0)[0]<-407):continue
                if east and (abs(pt(t,0)[0])<14 or rand(0,1)<.85):continue
                if not east and sin(t*.52+x)+rand(-.85,.85)<-.28:continue
                for k in range(4 if not east else 3):
                    a,b=pt(t+rand(-.48,.48),rand(.42,.91))
                    reeds(a,b,rand(.47,1.26))
                for k in range(rng.randint(2,8)):
                    a,b=pt(t+rand(-.8,.8),rand(.86,2.48))
                    lily(a,b,rand(.118,.256))
    shore(data['lakes'][2][1],0)
    shore(data['lakes'][1][1],1)
    shore(data['islands'][0][1],2)
    for j in range(40):
        a,b=pick([(-406.5,509.6),(-407.3,513.65),(-405.66,511.95),(-412.55,515.78)])
        lily(a+rand(-.59,.59),b+rand(-.44,.44),rand(.094,.171))
    # East promenade in the lee of the trees. Benches face the water.
    for j in (2,5,8,11,14,18,20,23,26,29,32):
        x=-161+j*9.69+2.52;y=552.29
        for s in (-.74,.74):
            box((x+s,y,.292),(.128,.483,.421),metal)
            tube((x+s,y+.14,.424),(x+s,y+.303,1.012),.033,metal,7)
        for k in range(6):
            box((x,y-.236+k*.094,.532),(2.06,.084,.057),pick(teak))
        for k in range(4):
            box((x,y+.138+k*.027,.658+.096*k),(2.05,.058,.083),pick(teak),(-.21,0,0))
        if j%2:
            for s in (-1,1):
                a=x+1.976+s*.238
                box((a,y,.514),(.455,.45,.873),metal)
                for k in range(6):
                    box((a-.179+k*.071,y-.229,.477),(.062,.023,.721),teak[1])
                box((a,y,.994),(.453,.521,.044),pewter)
                box((a,y-.225,.869),(.337,.055,.097),tile)
