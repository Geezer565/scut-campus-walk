"""Secondary detailing on the existing red halls, in campus coordinates.
Roof lines inherit the section in layout.hip. Terrace trim and planted courts
are interpretations. Existing load-bearing shells and window panes are retained.
"""
from math import cos, sin, pi
from random import Random

def build(g):
    rng=Random(946)
    def M(name,c,r=.74,m=0):
        return g.mat('红楼 · '+name,c,r,m)
    shade=M('檐下阴影','#423d34')
    cap=M('釉面脊瓦','#477968',.36)
    trim=M('瓦口','#729286',.41)
    patina=M('脊瓦灰缝','#31534b')
    clay=M('陶砖','#975043')
    sill=M('白石窗楣','#d9cfba')
    frame=M('旧铝合金','#96a39d',.39,.44)
    dark=M('窗玻璃','#36535b',.216,.33)
    metal=M('铁艺','#344645',.41,.38)
    tile=M('花岗砖·步道','#ab9c88')
    wood=M('樟木','#8b5635')
    border=M('石条','#bcb198')
    light=M('庭灯','#efdbc4',.47,0)
    def details(x,y,z,w,d,rise):
        rot=0
        if d>w:
            w,d=d,w
            rot=pi*.5
        a,b=w*.5,d*.5
        def p(u,v,h):
            return x+u*cos(rot)-v*sin(rot),y+v*cos(rot)+u*sin(rot),z+h
        def beam(u,v,h,L,D,H,m):
            g.box(p(u,v,h),(L,D,H),m,rot=(0,0,rot))
        def row(u,side):
            t=abs(u/a)*3
            j=min(2,int(t))
            return (side*u,side*b,.36*((1-t+j)*(j/3)**6+(t-j)*((j+1)/3)**6))
        beam(0,0,rise+.12,2*(a-b)+.12,.29,.29,cap)
        beam(0,0,rise+.276,2*(a-b)+.26,.19,.051,trim)
        n=max(3,round((a-b)*2/.83))
        for j in range(1,n):
            beam((a-b)*(j*2/n-1),0,rise+.185,.065,.369,.21,patina)
        for s in (-1,1):
            # Paired ceramic ridge terminals, curved eave board, raised shadow line.
            for side in (-1,1):
                def ridge(t):
                    return p(s*(a-b*t),side*b*(1-t),rise*(.66*t+.34*t*t)+.36*(1-t)**3+.127)
                for lower,upper in ((0,.33),(.33,1)):
                    A=ridge(lower);B=ridge(upper)
                    g.cyl(A,B,.098,cap,7)
                    for j in range(1,round(b*(upper-lower)/.7)+1):
                        t=j/(round(b*(upper-lower)/.7)+1)
                        q=tuple((1-t)*u+t*v for u,v in zip(A,B))
                        g.cyl(q,tuple(v+.033*(B[l]-A[l]) for l,v in enumerate(q)),.109,trim,5)
            beam(s*(a-.22),0,-.211,.27,2*b-.32,.141,shade)
            for j in range(6):
                A=row((j/3-1)*a,s)
                B=row(((j+1)/3-1)*a,s)
                u,v,h=A;U,V,H=B
                g.face([p(u,v,h-.094),p(U,V,H-.094),p(U,V,-.178),p(u,v,-.178)],patina)
            beam(0,s*(b-.37),-.21,w-.62,.17,.172,clay)
            beam(0,s*(b-.33),-.326,w-.56,.24,.074,sill)
            count=round((w-1.4)/1.43)
            for j in range(count+1):
                u=(j/count-.5)*(w-1.4)
                beam(u,s*(b-.754),-.375,.127,1.02,.172,shade)
                beam(u,s*(b-.96),-.523,.228,.56,.141,clay)
                beam(u,s*(b-1.11),-.625,.23,.38,.081,sill)
            # Exposed triangular ends have no ribs in the base geometry.
            count=round(b/.36)
            for j in range(1,count):
                L=1-j/count
                def section(t):
                    if t<=.33:
                        frac=t/.33
                        return .36*(1-frac)+frac*(rise*(.66*.33+.34*.33**2)+.36*.67**3)
                    frac=(t-.33)/.67
                    return rise*frac+(1-frac)*(rise*(.66*.33+.34*.33**2)+.36*.67**3)
                for side in (-1,1):
                    for lo,hi in ((0,min(.33,L)),(.33,L)):
                        if hi-lo<.015:continue
                        def point(t,y0,lift):
                            return p(s*(a-b*t),side*j*b/count+y0,section(t)+lift)
                        g.face([point(lo,-.057,.018),point(lo,.034,.045),
                                point(hi,.034,.045),point(hi,-.057,.018)],cap)
        # Individual ribs following the two sloped bands rather than a flat sheet.
        for s in (-1,1):
            for t in (.12,.31,.55,.76,.93):
                def course(k):
                    q=k/3
                    def height(t0):
                        return rise*(.66*t0+.34*t0*t0)+.36*abs(q)**6*(1-t0)**3
                    lo,hi=(0,.33) if t<.33 else (.33,1)
                    h=(height(hi)*(t-lo)+height(lo)*(hi-t))/(hi-lo)
                    return p((a-b*t)*q,s*(1.-t)*b,h+.049)
                for k in range(-3,3):g.cyl(course(k),course(k+1),.028,patina,4)
    def court(s,X):
        def b(u,v,z,w,d,h,m):
            g.box((X+s*u,392+v,z),(w,d,h),m)
        def post(u,v,z,t,r,m):
            g.cyl((X+s*u,392+v,z),(X+s*u,392+v,t),r,m,8)
        # Inner-side entries follow the asymmetric door grid in layout.facade.
        b(9.75,0,.011,3.61,57.65,.075,tile)
        b(20.62,0,.015,2.29,57.66,.084,tile)
        b(15.96,s*1.896,.026,16.25,2.79,.069,tile)
        for v in (-27.44,27.44):
            b(15.79,v,.026,15.9,2.21,.066,tile)
        for v in [-23,-15,-7,8,16,23]:
            post(11.61,v,.03,3.33,.064,metal)
            post(11.61,v,3.33,3.67,.146,light)
            post(11.61,v,3.67,3.74,.222,metal)
            post(11.61,v,0,.46,.177,metal)
        for v in (-18.36,-9.79,10.25,18.66):
            b(15.62,v,.102,6.88,5.79,.261,border)
            b(15.62,v,.23,6.55,5.47,.17,M('地被','#5b7641'))
            for j in range(15):
                a=2*j*pi/15
                g.tree(X+s*(15.62+2.65*cos(a)),392+v+2.08*sin(a),.25,
                       h=rng.uniform(.64,1.16),kind='bush')
            for u in (13.74,17.5):
                for i in range(5):
                    b(u,v-3.54+.122*i,.53,2.51,.108,.082,wood)
                for d in (-1,1):
                    b(u+d*.91,v-3.3,.276,.111,.5,.456,metal)
        # Projecting canopy with twin posts and three small steps at the entrance.
        v=s*1.896
        for i in range(3):
            b(8.57-i*.15,v,.095+i*.092,1.43-i*.3,3.7,.141,sill)
        b(9.28,v,3.47,3.13,4.34,.205,sill)
        b(9.27,v,3.62,3.06,4.23,.118,cap)
        b(10.79,v,3.391,.145,4.44,.165,clay)
        for j in (-1,1):
            b(10.46,v+j*1.78,1.73,.203,.217,3.46,clay)
            b(10.46,v+j*1.78,.259,.341,.36,.47,sill)
            b(8.262,v+j*.47,1.56,.082,.925,2.45,dark)
            b(8.076,v+j*.983,1.56,.528,.094,2.51,sill)
            b(8.347,v+j*.091,1.49,.062,.033,.578,metal)
            for u in (-.46,.46):b(8.314,v+j*.47+u,1.56,.053,.038,2.49,frame)
        b(8.076,v,2.872,.528,2.064,.185,sill)
        for sign in (-1,1):
            u=8.18*sign
            for v in (-41.82,-25.17,23.51,41.78):
                if v*sign>30 and sign>0:continue
                post(u,v,.12,15.64,.083,frame)
                for z in (.84,4.76,8.69,12.64):
                    b(u,v,z,.68,.175,.075,metal)
    for side in (-1,1):
        X=5+62.5*side
        details(X,392,15.91,18.3,94,2.81)
        court(side,X)
        for v in (-37,37):details(X+side*19,392+v,15.98,25.23,19.6,2.96)
        details(4,450+side*15,14.21,63,19,3)
    details(4,450,16.3,20,18,2.85)
