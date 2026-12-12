"""Hilltop teaching buildings. Local axes follow the footprints in layout.json.
Heights and courtyard depths are estimates from the photographs in SOURCES.md.
"""
from math import cos, sin, pi
from random import Random
import hill

halls={360052997:22,360052996:23,568660913:24,539648202:37}


class Frame:
    """An elevation facing local -Y, with Z measured from its own landing."""
    def __init__(self,g,x,y,z,a):
        self.g,self.x,self.y,self.z,self.a=g,x,y,z,a
        self.c,self.s=cos(a),sin(a)

    def point(self,x,y,z):
        return self.x+x*self.c-y*self.s,self.y+x*self.s+y*self.c,self.z+z

    def at(self,x,y,z=0,a=0):
        return Frame(self.g,*self.point(x,y,z),self.a+a)

    def box(self,x,y,z,w,d,h,m):
        self.g.box(self.point(x,y,z),(w,d,h),m,(0,0,self.a))

    def pane(self,x,y,z,w,h,m):
        self.g.face([self.point(x+u*w/2,y,z+v*h/2) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))],m)

    def letters(self,text,x,y,z,size,m):
        local=type(self.g)()
        local.text(text,(x,y,z),size,m,.026)
        for mat,(verts,faces) in local.buf.items():
            self.g.mesh([self.point(*p) for p in verts],faces,mat)


def build(g,osm):
    number=halls[osm]
    rng=Random(number)
    def mat(name,color):
        return g.mat('百步梯上 · '+name,color)
    brick=mat('旧红砖'+str(number),'#ba7254' if number!=23 else '#b5684d')
    base=mat('深红砖','#8e4937')
    clay=mat('陶板','#aa6048')
    edge=mat('陶板阴面','#723c30')
    eave=mat('檐口水刷石','#e2dcca')
    stone=mat('台阶花岗砖','#bdb5a5')
    plinth=mat('勒脚石','#756e63')
    roof=mat('隔热层屋面','#6a6862')
    frame=mat('旧铝窗','#a3a9a4')
    dark=mat('深色窗框','#283334')
    shadow=mat('洞口阴影','#382e27')
    glass=[mat('玻璃'+str(i),color) for i,color in enumerate(('#344849','#486462','#405357','#2b4245','#536565'))]
    hedge=[mat('地被'+str(i),color) for i,color in enumerate(('#486630','#627c39','#466336','#7d873f'))]
    def bed(f,x,y,w):
        f.box(x,y,.14,w,1.04,.32,plinth)
        for k in range(round(w/.55)):
            g.ball(f.point(x-w/2+.31+.55*k,y+rng.uniform(-.12,.12),.53),(.53,.49,rng.uniform(.27,.43)),rng.choice(hedge),7)

    def glazing(f,w,h,n):
        for j in range(n):
            f.pane(((j+.5)/n-.5)*w,-.04,h/2,w/n,h,rng.choice(glass[:4]))
        for j in range(n+1):
            f.box((j/n-.5)*w,-.097,h/2,.083,.145,h,dark)
        for j in range(1,round(h/1.36)):
            f.box(0,-.087,j*h/round(h/1.36),w,.12,.074,dark)

    def doors(f,w):
        f.box(0,-.14,1.42,w,.15,2.84,shadow)
        for s in (-1,1):
            f.box(w*s*.25,-.233,1.42,w/2-.026,.08,2.77,frame)
            f.pane(w*s*.25,-.285,1.47,w/2-.167,2.47,glass[0])
            f.box(s*.134,-.34,1.295,.045,.086,.76,eave)
            f.box(s*(w/2+.078),-.137,1.43,.147,.37,2.89,frame)
        f.box(0,-.19,2.841,w+.32,.35,.123,frame)

    def window(f,x,z,w,h,ac=False):
        f.pane(x,-.027,z,w+.19,h+.2,shadow)
        f.pane(x,-.054,z,w,h,rng.choice(glass))
        f.box(x,-.097,z-h/2-.073,w+.26,.31,.117,stone)
        for s in (-1,1):
            f.pane(x+s*w*.494,-.089,z,.06,h+.08,frame)
            f.pane(x+s*w*.16,-.09,z,.052,h,frame)
        f.pane(x,-.102,z+h*.263,w,.064,frame)
        if rng.random()<.26:
            f.pane(x+w*.31,-.067,z-h*.116,w*.28,h*.705,plinth)
        if ac:
            x+=w*.31
            z-=h/2+.56
            f.box(x,-.264,z,.89,.45,.593,eave)
            g.cyl(f.point(x-.098,-.492,z),f.point(x-.098,-.51,z),.235,dark,12)
            for j in range(-2,3):f.pane(x-.098,-.52,z+j*.076,.423,.029,frame)
            f.box(x,-.285,z-.335,1.03,.56,.075,plinth)

    def wing(f,w,d,count,bays):
        h=count*3.86
        f.box(0,0,-2.04,w,d,4.36,plinth)
        f.box(0,0,2.02,w,d,3.79,base)
        f.box(0,0,h/2+1.93,w,d,h-3.86,brick)
        f.box(0,0,3.91,w+.28,d+.29,.167,eave)
        f.box(0,0,h+.06,w+.48,d+.53,.24,eave)
        f.box(0,0,h+.395,w-.24,d-.21,.47,shadow)
        f.box(0,0,h+.68,w+.62,d+.64,.155,roof)
        for s in (-1,1):
            wall=f.at(0,s*d/2,0,pi if s>0 else 0)
            step=(w-1.32)/bays
            for j in range(bays+1):
                x=(j-bays*.5)*step
                wall.box(x,-.134,h/2+1.92,.202,.32,h-3.87,eave)
                if j==bays:continue
                wall.box(x+step/2,-.012,h+.37,.135,.22,.44,stone)
                for level in range(count):
                    window(wall,x+step/2,2.08+level*3.86,step*.56,2.07,level and s==1 and (j+level)%3!=1)
            end=f.at(s*w/2,0,0,s*pi/2)
            for j in range(1,count):
                window(end,-s*(d/2-1.9),2.04+j*3.86,1.1,1.49)
            for k in (-1,1):
                end.box(k*(d/2-.19),-.103,h/2,.168,.247,h,eave)
                end.box(k*(d/2-.56),-.097,h/2,.102,.167,h,stone)
            for k in range(-3,4):end.box(k*1.31,0,h+.36,.13,.24,.56,stone)

    if number==24:
        # Narrow annex along the descending southern edge.
        f=Frame(g,-285.34,191.08,16.57,-.027)
        wing(f,21.76,9.78,2,6)
        entry=f.at(-7.49,4.89,0,pi)
        doors(entry,2.32)
        entry.box(0,-.89,3.18,4.69,2.14,.57,base)
        entry.letters('24号楼',0,-1.978,3.19,.397,eave)
        entry.box(0,-1.08,.033,4.91,2.51,.18,stone)
        return

    if number in (22,23):
        # Paired wings open to opposite sides of the square.
        east=number==22
        f=Frame(g,-179.12,235.74,hill.H,.057) if east else Frame(g,-294.22,235.82,hill.H,.003)
        w=44.45 if east else 40.5
        depth=32.4 if east else 35.1
        wing(f.at(w/2,-5.78),w,11.56,4,11 if east else 10)
        wing(f.at(13.99 if east else 28.24,6.28-depth,0,0 if east else .049),27.87,12.56,4,7)
        # The gap between the teaching blocks remains open underneath the galleries.
        side=-1 if east else 1
        start=0 if east else w
        gap=depth-24.12
        link=f.at(start-side*.52,-11.56-gap/2,0,side*pi/2)
        for z in (3.86,7.72,11.58,15.44):
            link.box(0,3.18,z,gap+.56,6.6,.37,stone)
            link.box(0,-.16,z-.13,gap+.33,.36,.37,eave)
            for y in (0,6.16):
                if z<15:
                    link.box(0,y,z+.54,gap,.16,.86,stone)
                    link.box(0,y,z+1.07,gap+.29,.214,.084,eave)
        for j in (-1,0,1):
            for y in (.28,6.13):
                link.box(j*gap*.458,y,7.7,.42,.46,15.54,eave)
        # Brick lift/stair bay with glazed landings on the square.
        tower=f.at(start-side*2.8,-4.34,0,side*pi/2)
        tower.box(0,0,8.87,11.97,6.81,17.82,brick)
        tower.box(0,0,17.88,12.41,7.15,.235,roof)
        front=tower.at(0,-3.405)
        if east:
            for x in (-1.78,0,1.78):
                glazing(front.at(x,0,3.61),1.24,12.51,1)
                front.box(x,-.192,16.18,1.58,.51,.169,stone)
                front.box(x,-.157,3.68,1.55,.43,.171,stone)
        else:
            glazing(front.at(0,0,3.55),5.18,12.77,5)
            for j in range(4):
                front.box(0,-.34,3.68+3.86*j,5.72,.766,.179,stone)
            for s in (-1,1):
                front.box(s*2.76,-.31,10,.34,.74,13.46,clay)
            front.box(0,-.31,16.38,5.9,.74,.26,clay)
        for s in (-1,1):
            front.box(s*2.22,-.139,1.56,.89,.317,3.09,shadow)
            glazing(front.at(s*2.22,-.302,.21),.81,2.71,1)
        doors(front,3.17)
        front.box(0,-1.11,3.28,7.01,2.87,.48,stone)
        front.box(0,-2.534,3.28,7.19,.22,.717,base)
        front.letters(str(number)+'号楼',0,-2.665,3.281,.51,eave)
        for s in (-1,1):
            front.box(s*3.03,-1.87,1.56,.305,.33,3.07,stone)
            front.box(s*3.03,-1.87,.386,.404,.43,.48,plinth)
        front.box(0,-1.5,.071,7.36,3.24,.226,stone)
        front.box(0,-3.3,.036,7.71,.48,.135,stone)
        for k in range(4):
            window(f.at(start-side*2.8,1.645,0,pi),0,2.52+k*3.86,.75,1.98)
        for a in (10.1,20.4,w-9.94):
            bed(f,a if east else w-a,1.14,8.1)
        # Paving joins the hill walk, without changing the height of the road.
        f.box(start-side*3.35,2.44,.012,8.76,4.8,.135,stone)
        front.box(side*2,-5.37,.008,10.2,4.58,.125,stone)
        link.box(0,3.3,.002,gap+.12,7.23,.136,stone)
        link.box(0,-2.1,.006,gap-.34,4.32,.149,stone)
        f.box(start-side*15.12,-12.49-gap/2,.003,17.18,2.85,.123,stone)
        bed(f,start-side*14.4,-12.48,10.9)
        return

    # Qingqing's western elevation steps down the hill. Four projecting
    # terracotta screens face the lower road, behind the low glass lobby.
    fins=mat('浅绿遮阳片','#89a6a1')
    band=mat('入口蓝带','#255385')
    f=Frame(g,-324,266.35,0,.5297)
    def screened(wall,w,z0,z1,count):
        wall.pane(0,-.036,(z0+z1)/2,w,z1-z0,glass[0])
        for j in range(count+1):
            x=(j/count-.5)*w
            wall.box(x,-.38,(z1+z0)/2,.123,.84,z1-z0,clay)
        for j in range(round((z1-z0)/4)+1):
            wall.box(0,-.42,z0+j*(z1-z0)/round((z1-z0)/4),w,.95,.135,frame)
        for s in (-1,1):
            wall.box(s*(w/2+.59),-.38,(z0+z1)/2,1.19,1.03,z1-z0+1.44,clay)
        for z in (z0-.36,z1+.36):wall.box(0,-.38,z,w,1.03,.74,clay)

    def bar(x,y,w,d,n):
        wing=f.at(x,y)
        wing.box(0,0,11.31,w,d,22.87,clay)
        wing.box(0,0,22.83,w+.39,d+.39,.25,roof)
        for side in (-1,1):
            wall=wing.at(0,side*d/2,0,pi if side>0 else 0)
            for j in range(5):
                z=3.18+j*4.17
                wall.box(0,-.15,z+1.72,w+.06,.42,.16,edge)
                for k in range(n):
                    wall.pane(((k+.5)/n-.5)*(w-2),-.055,z,(w-2)/n-.19,2.16,glass[(j+k)%4])
            for j in range(n//3+1):
                wall.box((j/(n//3)-.5)*(w-1.56),-.25,11.56,.48,.65,22.45,clay)
        for side in (-1,1):
            wall=wing.at(side*w/2,0,0,side*pi/2)
            screened(wall,d*.64,5.83,21.74,round(d*.72))

    bar(32.97,69.28,76.52,35.91,36)
    bar(91.17,52.82,39.91,32.69,21)
    f.box(18.6,28.15,11.32,10.99,51.04,22.88,clay)
    f.box(18.6,28.15,22.84,11.04,51.18,.21,roof)
    for y in (29.67,44.31):
        screened(f.at(24.1,y,0,pi/2),11.92,14.81,21.73,16)
    f.box(4.79,34.56,7.85,17.12,50.78,15.89,glass[0])
    f.box(4.79,34.56,15.85,17.41,50.79,.19,stone)
    for j in range(3):
        terrace=f.at(-3.55,23.07+j*16.81,15.95,-pi/2)
        for k in (-3,-1,1,3):terrace.box(k,0,.531,.081,.087,1.07,frame)
        for z in (.38,1.04):terrace.box(0,0,z,8.03,.092,.083,frame)
        glazing(terrace.at(0,16.66),7.49,5.25,6)
    for k in range(88):
        f.box(-3.96,9.6+k*.57,10.36,.63,.134,10.76,fins)
    for k,y in enumerate((14.1,32.02,48.51,65.22,81.36)):
        z=5.6 if k==4 else 10.21
        f.box(4.78,y,(22.74+z)/2,18.35,9.76,22.74-z,clay)
        f.box(4.78,y,22.81,18.46,9.92,.218,roof)
        screened(f.at(-4.395,y,0,-pi/2),7.56,z+.74,21.72,11)
        for s in (-1,1):
            for j in range(8):
                f.box(-2.71+j*1.52,y+s*4.92,18.53,.33,.16,6.42,edge)
    # Upper entrance faces the sundial. Roof, recessed glass corner and side terrace.
    lobby=Frame(g,-301.91,267.01,hill.H,.014)
    lobby.box(0,13.74,-8.31,44.47,28.23,16.64,plinth)
    lobby.box(0,14.09,2.27,43.84,27.74,4.56,clay)
    lobby.box(.24,13.44,4.99,46.32,31.32,1.41,clay)
    lobby.box(.24,13.44,5.337,46.44,31.45,.11,edge)
    lobby.box(.24,13.44,5.714,45.57,30.64,.072,roof)
    lobby.box(.24,13.44,4.238,46.17,31.2,.107,edge)
    lobby.box(-.05,26,6.34,9.71,4.66,1.34,clay)
    lobby.box(-.05,26,7.08,10.1,4.92,.181,stone)
    for wall,w in ((lobby.at(10.91,.22),21.98),(lobby.at(21.92,10.76,0,pi/2),21.1)):
        glazing(wall,w,4.26,round(w/1.47))
        wall.box(0,-.191,1.17,w,.055,.123,band)
        for x in (-w*.41,0,w*.41):
            wall.box(x,-1.63,4.171,2.37,.12,.043,eave)
    for j in range(37):lobby.box(-21.61+j*.571,-.08,2.11,.159,.87,4.24,fins)
    doors(lobby.at(12.25,.22),3.3)
    lobby.letters('华南理工大学工商管理学院',10.55,-2.25,4.867,.587,eave)
    lobby.box(8.92,-4.92,-.15,31.12,11.67,.46,stone)
    lobby.box(25,8.18,-.11,6.38,33.81,.358,stone)
    lobby.box(17.15,-17.57,.016,4.18,15.32,.119,stone)
    lobby.box(41.68,1.42,.013,27.18,4.86,.12,stone)
    bed(lobby,38.4,-1.53,14.45)
    # Planter around the existing shade tree at the edge of the entrance paving.
    for s in (-1,1):
        lobby.box(15.4+s*1.48,-9.56,.259,.217,3.18,.449,stone)
        lobby.box(15.4,-9.56+s*1.48,.259,2.77,.217,.449,stone)
    lobby.box(15.4,-9.56,.291,2.82,2.82,.251,plinth)
    for j in range(6):
        lobby.box(12.24,-.38-j*.36,.091-j*.005,5.62,.38,.113,stone)
    bed(lobby,4.37,-.77,7.51)
    bed(lobby.at(22.68,9.16,0,pi/2),0,0,14.49)
    # Freestanding sign in the entrance court.
    sign=lobby.at(6.32,-5.81,.09)
    sign.box(0,0,.163,5.04,.71,.336,band)
    sign.letters('I',-1.93,-.09,.998,1.49,eave)
    sign.letters('工管',.988,-.09,.992,1.206,eave)
    red=mat('心形','#c73038')
    for x in (-.285,.285):
        g.cyl(sign.point(-.97+x,.12,1.203),sign.point(-.97+x,-.13,1.203),.361,red,18)
    for y in (-.13,.12):
        g.face([sign.point(x,y,z) for x,z in ((-1.611,1.22),(-.97,.363),(-.329,1.22))],red)
    for s in (-1,1):
        g.face([sign.point(-.97+s*.641,y,1.22) for y in (-.13,.12)]+[sign.point(-.97,y,.363) for y in (.12,-.13)],red)
