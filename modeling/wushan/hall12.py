"""Building 12 reconstruction. Exterior bays and portico from cnsba.scut.edu.cn/xyfc/."""
from math import *
from random import Random
from hill import H
def build(g):
    rng=Random(1208)
    red=g.mat('十二号 · 赭红面砖','#b46950')
    verm=g.mat('十二号 · 绛红柱','#a45046')
    trim=g.mat('十二号 · 浅色麻石','#d2c1a7')
    base=g.mat('十二号 · 毛面花岗石','#998d7d')
    clay=g.mat('十二号 · 褐色釉瓦','#ac783a',.34)
    black=g.mat('十二号 · 门廊檐影','#1f2828')
    frame=g.mat('十二号 · 深褐钢窗','#302d25')
    gold=g.mat('十二号 · 黄铜','#bc9858',.34,.57)
    dark=g.mat('十二号 · 檐底木','#62382b')
    jade=g.mat('十二号 · 孔雀青','#246054',.33)
    tiles=[g.mat('十二号 · 青绿釉瓦'+str(i),c,.38) for i,c in enumerate(['#426a4c','#416950','#4a7055','#476f52','#3f654b'])]
    glass=[g.mat('十二号 · 窗玻璃'+str(i),c,.22,.34) for i,c in enumerate(['#2e514c','#263736','#2f4640','#3d5b53','#233c3b'])]
    walk=g.mat('广场 · 灰色花岗砖','#99968b')
    cloth=g.mat('十二号 · 迎宾毯','#9e2631')
    grass=g.mat('grass · 木棉下','#7a9342')
    b=g.box;c=g.cyl
    X=-221.7;F=281.32
    def roof(x,y,z,w,d,h,step=.251):
        # Hipped lower eaves rise into a pronounced central ridge.
        a=w/2;v=d/2
        def pt(i,q,t):
            k=1 if i<2 else -1
            Z=z+h*(.615*t+.385*t*t)+(.46*abs(q)**5+.14*abs(q)**2)*(1-t)**2
            if i%2:return (x+k*(a-v*t),y-k*q*v*(1-t),Z)
            return (x+k*q*(a-v*t),y+k*v*(1-t),Z)
        b((x,y,z-.105),(w-.46,d-.47,.29),dark)
        for i in range(4):
            count=round((d if i%2 else w)/step)
            for j in range(count):
                q=2*j/count-1;Q=2*(j+1)/count-1
                a0=pt(i,q,0);a1=pt(i,Q,0)
                c(a0,a1,.082,clay,6)
                for back in (False,True) if j%2==0 else (False,):
                    if back:
                        A=pt(i,q,.135)
                        c((a0[0],a0[1],a0[2]-.119),(A[0],A[1],A[2]-.134),.059,dark,5)
                for k in range(5):
                    t=k*.2;u=(k+1)*.2
                    P,T,R,V=pt(i,q,t),pt(i,Q,t),pt(i,Q,u),pt(i,q,u)
                    g.face([P,V,T] if k==4 and i%2 else [P,V,R,T],rng.choice(tiles))
                    # Low rounded raised seam on every tile course.
                    D=(.044 if not i%2 else 0,.044 if i%2 else 0,0)
                    for sign,ma in ((-1,tiles[2]),(1,tiles[4])):
                        g.face([(P[0],P[1],P[2]+.055),(V[0],V[1],V[2]+.055),(V[0]+D[0]*sign,V[1]+D[1]*sign,V[2]),(P[0]+D[0]*sign,P[1]+D[1]*sign,P[2])],ma)
            for j in range(17):c(pt(i,-1,j/17),pt(i,-1,(j+1)/17),.197,jade,8)
        b((x,y,z+h+.12),(w-d+.55,.38,.319),jade)
        for k in (-1,1):
            x0=x+k*(a-v)
            c((x0,y,z+h+.06),(x0+k*.31,y,z+h+.39),.19,jade,9,.144)
    def window(x,y,z,w,h,ang=0,style=0):
        def q(a,d,v):return x+a*cos(ang)+d*sin(ang),y+a*sin(ang)-d*cos(ang),z+v
        def rect(a,d,v,W,D,V,m):b(q(a,d,v),(W,D,V),m,(0,0,ang))
        rect(0,.061,0,w+.22,.188,h+.123,frame)
        rect(0,.157,0,w,.03,h,rng.choice(glass) if not style else black)
        for i in range(1,6):
            rect(w*(i/6-.5),.196,0,.036 if i%2 else .071,.057,h,frame)
        for i in range(1,4):rect(0,.197,h*(i/4-.5),w,.066,.067 if i==2 else .032,frame)
        rect(0,.166,-h/2-.086,w+.37,.42,.138,base)
        rect(0,.119,h/2+.096,w+.26,.236,.071,trim)
        if not style and rng.random()<.62:
            rect(0,.179,h*.402,w*.952,.019,.167*h,black)
    # Plinth with two storeys, nine front bays and a recessed attic under the second roof.
    b((X,F+9,.617),(49.8,19.8,1.3),base)
    b((X,F+9,5.93),(48.4,18,9.32),red)
    for h,z,depth,ma in ((.253,1.244,18.94,trim),(.095,1.523,18.45,base),(.23,10.395,19.11,verm),(.202,10.612,19.38,trim)):
        b((X,F+9,z),(49.1,depth,h),ma)
    span=4.442
    for j in range(10):
        x=X+(j-4.5)*span
        for y in (F-.38,F+18.38):
            c((x,y,1.29),(x,y,10.78),.53,verm,18,.47)
            c((x,y,1.25),(x,y,1.698),.602,trim,16)
            for z,r,h in ((1.709,.561,.103),(10.159,.551,.12),(10.411,.644,.225)):
                c((x,y,z),(x,y,z+h),r,verm,16)
            b((x,y,10.667),(1.39,1.14,.23),dark)
    for i in range(-4,5):
        for z in (4.188,8.71):
            x=X+span*i
            if i or z>6:window(x,F,z,2.61,2.76 if z<6 else 2.51)
            window(x,F+18,z,2.57,2.55,pi)
        for j in range(4):
            if i==0 or i==4:
                sign=-1 if i==0 else 1
                for z in (4.15,8.54):window(X+sign*24.21,F+2.33+j*4.46,z,2.45,2.66,sign*pi/2)
    # Second eave and screened clerestory.
    roof(X,F+9,10.85,51.4,22.8,3.86)
    b((X,F+9,13.215),(41.63,13.93,4.06),red)
    for y in (F+2.01,F+15.99):
        for i in range(-5,6):
            x=X+i*3.55
            window(x,y,13.717,2.71,1.381,0 if y<F+9 else pi,1)
            for k in (-1,1):b((x+k*1.601,y,13.857),(.31,.431,2.539),dark)
    roof(X,F+9,14.848,47.4,18.67,5.36)
    # End wings and the rear staircase bay.
    for s in (-1,1):
        x=X+30.94*s
        b((x,292,.55),(14.81,31.58,1.201),base)
        b((x,292,5.69),(14.27,31.32,9.35),red)
        b((x,292,10.38),(14.71,31.88,.34),trim)
        # Rotated roof in the long direction.
        t=type(g)()
        def transfer():
            for mat,(v,f) in t.buf.items():g.mesh([(x-yy,292+xx,zz) for xx,yy,zz in v],f,mat)
        saved=g.buf;g.buf=t.buf
        roof(0,0,10.632,34.18,17.28,4.03,.29)
        g.buf=saved;transfer()
        for z in (3.99,8.32):
            for k in range(7):window(x+s*7.142,279.21+4.27*k,z,2.157,2.45,s*pi/2)
            for k in (-1,0,1):window(x+k*4.21,307.679,z,2.4,2.49,pi)
        for k in range(7):
            b((x-s*5.82,274.96+k*.218,.063+.081*k),(2.55,.235,.14+.162*k),trim)
        b((x-s*5.82,276.31,2.575),(2.33,.188,3.02),dark)
    b((X,305.48,5.67),(19.58,11.27,11.34),red)
    roof(X,305.5,11.36,22,14.35,2.23)
    for k in range(-2,3):window(X+k*3.67,311.15,6.18,2.18,6.51,pi)
    for s in (-1,1):
        b((X+1.714*s,F-.22,3.85),(.348,.57,4.87),trim)
        b((X+s*.811,F-.16,3.15),(1.573,.228,3.686),frame)
        b((X+s*.816,F-.294,4.16),(1.284,.049,1.197),glass[1])
        c((X+s*.155,F-.394,2.49),(X+s*.155,F-.394,3.25),.035,gold,8)
    b((X,F-.21,5.87),(3.847,.57,1.14),trim)
    b((X,F-.518,5.875),(3.593,.063,.926),base)
    b((X,F-.126,5.104),(3.15,.201,.69),black)
    b((X,279.793,.663),(47.24,2.19,1.331),trim)
    b((X,278.72,1.301),(47.27,.163,.116),base)
    g.text('十二号楼',(X,F-.550,5.886),.591,dark,.019,style='serif')
    for d in (-1,1):
        for j in range(7):
            b((X+d*(4.3+j*2.49),278.79,.791),(2.435,.125,.654),base)
        c((X+3.62*d,279.42,1.33),(X+3.62*d,279.42,2.07),.38,base,15,.51)
        g.tree(X+3.62*d,279.42,2.02,1.28,'bush')
    b((X,279.98,1.375),(3.31,2.25,.053),cloth)
    for i in range(9):
        z=.15*(i+1)
        b((X,275.346+i*.398,z*.5),(12.42,.411,z),trim)
        b((X,275.147+i*.398,z-.033),(12.39,.061,.064),base)
    for s in (-1,1):
        for j in range(4):
            x=X+s*6.077;y=275.18+j*1.187;z=.12+.407*j
            b((x,y,z+.457),(.326,.332,.943),trim)
            b((x,y,z+.964),(.431,.437,.14),base)
            g.ball((x,y,z+1.127),(.153,.154,.147),trim,9)
        for z in (.26,.96):
            c((x,275.18,.12+z),(x,278.741,1.34+z),.102,trim,10)
        b((X+s*14.18,276.2,.063),(14.57,5.33,.158),grass)
        b((X+s*14.18,273.46,.081),(14.72,.237,.227),trim)
        for j in range(12):
            g.tree(X+s*(7.95+j*1.082),277.81,0,rng.uniform(1.19,1.72),'bush')
    b((X,266.13,.019),(53.8,18.37,.118),walk)
    for j in range(3):
        b((X,258.65+j*.375,.019+j*.021),(6.77,.383,.121+j*.042),trim)
    for s in (-1,1):
        for j in range(6):
            g.tree(X+s*(23.1+rng.uniform(-1.42,1.42)),257+j*4.36,0,rng.uniform(8.22,12.99),'tree')
        import kapok
        kapok.build(g,X+9.61*s,274.91,19.65 if s<0 else 15.53,96+s)
