"""Two sparse, flowering Bombax ceiba beside the front stair."""
from math import sin,cos,tau
from random import Random
def build(g,x,y,h,seed):
    rnd=Random(seed)
    bark=g.mat('木棉 · 树皮','#857464')
    foot=g.mat('木棉 · 根颈','#b0a48e')
    wood=g.mat('木棉 · 细枝','#665042')
    flowers=[g.mat('木棉 · 花簇'+str(j),m) for j,m in enumerate(('#cb4028','#e46235','#902521','#c32e20'))]
    leaves=[g.mat('木棉 · 叶片'+str(j),m) for j,m in enumerate(('#506224','#9c7727','#777529'))]
    def knot(a,b,r,m,s):g.cyl(a,b,r,m,7,s)
    for i in range(7):
        t=i*tau/7
        knot((x+.65*cos(t),y+.65*sin(t),.04),(x+.16*cos(t),y+.16*sin(t),1.1),.205,foot,.129)
    a=(x,y,.04);tx=rnd.uniform(-.88,.88);ty=rnd.uniform(-.55,.55)
    for k in range(1,16):
        u=k/15
        b=(x+tx*u+.22*sin(6*u),y+ty*u+.16*sin(4*u),h*u)
        knot(a,b,.318*(1-u+.165),foot if k==1 else bark,.318*(1-u+.116))
        a=b
        if k<6 or k>14:continue
        for j in range(3 if k>7 else 2):
            t=2.36*k+j*2.094+rnd.random()*.286
            L=rnd.uniform(3.31,5.4)*(1-.115*max(k-10,0))
            step=b
            for z in range(1,5):
                t+=rnd.uniform(-.21,.21)
                end=(step[0]+L*.25*cos(t),step[1]+L*.25*sin(t),step[2]+(.17+.16*z)*rnd.uniform(.46,1.32))
                knot(step,end,.121-.019*z,wood,.098-.018*z)
                step=end
                if z<2:continue
                for direction in (-1,1):
                    d=t+direction*rnd.uniform(.49,1.42)
                    p=(step[0]+.776*cos(d),step[1]+.776*sin(d),step[2]+rnd.uniform(.24,.88))
                    knot(step,p,.031,wood,.014)
                    for b0 in range(3):
                        ang=d+2.31*b0
                        tip=(p[0]+.36*cos(ang),p[1]+.36*sin(ang),p[2]+rnd.uniform(.12,.55))
                        knot(p,tip,.013,wood,.006)
                        for n in range(6):
                            az=rnd.uniform(0,tau)
                            X=tip[0]+rnd.uniform(-.246,.246);Y=tip[1]+rnd.uniform(-.227,.227);Z=tip[2]+rnd.uniform(-.15,.22)
                            if rnd.random()>.37:
                                r=rnd.uniform(.067,.116)
                                g.ball((X,Y,Z),(r,r*.91,r*.77),rnd.choice(flowers),5)
                            else:
                                for j0 in range(3):
                                    az+=2.09;dx=.22*cos(az);dy=.22*sin(az)
                                    g.face([(X,Y,Z),(X+dx*.53-dy*.31,Y+dy*.53+dx*.31,Z+.083),(X+dx,Y+dy,Z+.13),(X+dx*.53+dy*.31,Y+dy*.53-dx*.31,Z+.043)],rnd.choice(leaves))
