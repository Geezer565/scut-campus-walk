"""五山校区日晷台、励吾楼前的台地。尺寸按照片取近似值。
日晷台位置取自 © OpenStreetMap contributors, node 5230415459 (ODbL)。
https://cnsba.scut.edu.cn/xyfc/list.htm  日晷台、日晷台正面、12号楼广场日晷
励吾广场参照项目内 aerial-ref.pdf 第10页五山校区实景航拍。
"""
from math import asin, atan2, cos, sin, tan, pi, tau, hypot, radians
from random import Random


def build(g):
    box, cyl, face = g.box, g.cyl, g.face
    rnd = Random(1936)
    def m(name, colour, rough=.68, metal=0):
        return g.mat('五山 · '+name, colour, rough, metal)
    red = m('日晷水磨石','#b87c6b')
    cream = m('石栏压顶','#bbb09f')
    grey = m('石栏','#9c9489')
    dark = m('石栏阴刻','#716860')
    pink = m('花岗石收口','#d1967c')
    brick = m('台基红砖','#8c503b')
    gold = m('铜鎏金','#cd974f',.38,.45)
    bronze = m('晷盘铜绿','#6c7963',.46,.56)
    black = m('晷面刻度','#2f3931',.49,.38)
    lacquer = m('漆红','#ab4025',.47)
    enamel = m('象牙白釉','#ebe2cb',.42)
    pine = m('松绿色釉','#4a6750',.47)
    lawn = m('grass · 日晷台地被','#83954b')
    hedge = [m('叶片 · 金边'+str(i),c) for i,c in enumerate(('#99a838','#718c2f','#a9b84a'))]
    copper = [m('叶片 · 红花檵木'+str(i),c) for i,c in enumerate(('#743935','#673635','#8a4841'))]
    g.lift=16.7
    x,y=-221.1,243.39
    def p(a,r,z,t=0):
        return (x+r*cos(a)-t*sin(a),y+r*sin(a)+t*cos(a),z)
    def disk(r,z,h,mat,n=80,r2=None):
        cyl((x,y,z),(x,y,z+h),r,mat,n,r2)
    def bar(a,r,t,z,l,w,h,mat):
        box(p(a,r,z,t),(l,w,h),mat,(0,0,a))
    def span(a,b,w,h,mat):
        dx,dy,dz=(j-i for i,j in zip(a,b))
        length=hypot(dx,dy)
        box(tuple((i+j)/2 for i,j in zip(a,b)),(hypot(length,dz),w,h),mat,
            (0,-atan2(dz,length),atan2(dy,dx)))
    # A circular planted island, interrupted on the axes by four radial walks.
    disk(9.68,-.071,.159,cream)
    disk(9.56,.084,.052,lawn)
    for k in range(4):
        a=k*pi/2
        bar(a,8.74,0,.055,3.46,2.59,.174,red)
        for s in (-1,1):
            bar(a,8.54,1.33*s,.133,2.32,.108,.136,cream)
        for r,w,h,palette,n in [(6.21,1.4,.64,hedge,27),(8.06,1.81,.54,copper,32)]:
            margin=asin(1.29/(r-w/2))
            for j in range(n):
                u=a+margin+(pi/2-2*margin)*(j+.5)/n
                ht=h+rnd.uniform(-.036,.038)
                bar(u,r,0,.10+ht/2,w,1.18*r*(pi/2-2*margin)/n,ht,palette[1])
                for i in range(5):
                    g.ball(p(u,r+w*(i-2)/5,.098+ht,rnd.uniform(-.053,.053)),
                           (.241,.232,rnd.uniform(.08,.146)),rnd.choice(palette),6)
    # Two landings with inset red treads, carved grey posts and turned balusters.
    for tier,(r,z,gap,n) in enumerate(((5.48,1.025,1.08,5),(2.98,1.903,.882,2))):
        low=.142 if not tier else 1.025
        disk(r-.06,low-.044,z-low-.07,brick)
        disk(r+.017,z-.131,.104,pink)
        disk(r,z-.035,.035,red)
        disk(r-.044,z-.219,.052,cream)
        a0=asin(gap/(r-.115))
        for k in range(4):
            a=k*pi/2
            for j in range(6):
                h=(6-j)*(z-low)/6
                bar(a,r+.066+j*.319,0,low+h/2-.02,.334,2*gap,h+.04,red)
                bar(a,r+.222+j*.319,0,low+h-.015,.073,2*gap,.036,pink)
            for s in (-1,1):
                def pt(u,d):
                    return p(a,r-.18+u*1.981,z-u*(z-low)+d,s*gap)
                for h,w,dep,mat in ((.06,.237,.34,grey),(.32,.13,.35,grey),(.56,.18,.103,cream)):
                    span(pt(0,h),pt(1,h),w,dep,mat)
                for f in (.24,.52,.8):
                    cyl(pt(f,.087),pt(f,.61),.071,grey,7)
                for h,sz in ((.165,.191),(.396,.157),(.562,.099)):
                    g.ball(pt(1,h),(sz,sz,sz),cream,8)
            width=pi/2-2*a0
            for j in range(n+1):
                u=a+a0+j*width/n
                R=r-.115
                for dz,L,W,H,mat in ((.409,.209,.201,.82,grey),(.42,.22,.116,.616,dark),
                                     (.42,.234,.086,.559,grey),(.814,.244,.231,.077,cream)):
                    bar(u,R,0,z+dz,L,W,H,mat)
                cyl(p(u,R,z+.85),p(u,R,z+1.082),.125,grey,10,.114)
                g.ball(p(u,R,z+1.079),(.113,.113,.046),cream,8)
                if j==n:continue
                v=u+width/n
                for z0,w,h,mat in ((.17,.124,.342,grey),(.192,.135,.142,dark),(.188,.146,.102,grey),
                                    (.36,.16,.077,cream),(.682,.187,.092,cream),(.602,.129,.09,grey)):
                    span(p(u,R,z+z0),p(v,R,z+z0),w,h,mat)
                for f in (.328,.672):
                    A=p(u,R,z+.369);B=p(v,R,z+.369)
                    q=tuple(i+f*(l-i) for i,l in zip(A,B))
                    cyl(q,(q[0],q[1],z+.601),.044,grey,6)
                    g.ball((q[0],q[1],z+.493),(.091,.091,.072),grey,6)
            if tier:
                u=a+pi/4
                bar(u,2.437,0,z+.406,.416,1.664,.124,gold)
                for s in (-1,1):bar(u,2.437,.628*s,z+.178,.331,.123,.362,grey)
    # The real dial is horizontal, on a low polychrome drum. The gnomon's
    # upper edge is parallel to the Earth's axis at Guangzhou's latitude.
    z=1.903
    for h,h2,r,R,ma in [(0,.14,.935,.974,bronze),(.126,.153,.978,.982,lacquer),
                         (.147,.347,.976,.94,pine),(.34,.381,.953,.921,lacquer),
                         (.378,.45,.915,.837,gold),(.443,.492,.844,.804,pine),
                         (.488,.54,.797,.872,bronze),(.528,.594,.873,.844,gold),
                         (.584,.625,.841,.801,lacquer),(.62,.652,.802,.866,bronze),
                         (.644,.728,.869,.874,gold),(.723,.754,.879,.879,bronze)]:
        disk(r,z+h,h2-h,ma,96,R)
    for i in range(88):
        a=tau*i/88
        face([p(a-.009,.979,z+.155),p(a+.009,.979,z+.155),
              p(a+.014,.945,z+.332),p(a-.014,.945,z+.332)],enamel)
        g.ball(p(a,.944,z+.322),(.019,.019,.019),enamel,6)
    for i in range(36):
        a=tau*i/36
        for s in (-1,1):
            face([p(a,.85,z+.598),p(a+s*.084,.855,z+.581),
                  p(a+s*.06,.879,z+.536),p(a+s*.024,.875,z+.545)],lacquer)
        g.ball(p(a,.875,z+.69),(.018,.018,.022),lacquer,6)
    # Octagonal plate, inset hour marks and noon line, two-sided bronze blade.
    z+=.754
    vertices=[p(pi/8+j*pi/4,.879,z+.047) for j in range(8)]
    face(vertices,bronze)
    for A,B in zip(vertices,vertices[1:]+vertices[:1]):
        face([(A[0],A[1],z),(B[0],B[1],z),B,A],black)
        cyl(A,B,.008,gold,6)
    phi=radians(23.155)
    north=pi/2-radians(4.18)
    for j in range(-28,29):
        angle=radians(3.75*j)
        a=north+atan2(sin(phi)*sin(angle),cos(angle))
        length=.551 if j%4==0 else (.154 if j%2==0 else .083)
        bar(a,.79-length/2,0,z+.049,length,.009 if j%4 else .015,.005,black)
        if not j%4:g.ball(p(a,.753,z+.053),(.018,.018,.008),gold,7)
    def blade(offset):
        return [p(north,r,z+.048+h,offset) for r,h in ((0,0),(.658,0),(.658,.658*tan(phi)))]
    A,B=blade(-.016),blade(.016)
    face(A,bronze);face(B[::-1],bronze)
    for j in range(3):face([A[j],B[j],B[j-1],A[j-1]],black)
    cyl(p(north,0,z+.048),p(north,.658,z+.048+.658*tan(phi)),.012,gold,7)
    g.lift=0.
    # Retain the existing shallow steps below Liwu. Their tread ends and
    # three pairs of trimmed plants are read from the school aerial view.
    silver=m('励吾楼前石条','#ccc5b9')
    edge=m('踏面止滑石','#8b8071')
    leaves=[m('叶片 · 修剪绿植'+str(i),v) for i,v in enumerate(('#4e642c','#304a28','#465938','#627937'))]
    for j in range(14):
        top=.115+.1105*j
        box((4,641.49+j*1.1,top+.001),(54.99-.4*j,.083,.013),edge)
        for s in (-1,1):
            box((4+s*(27.42-.2*j),642+j*1.1,top-.024),(.236,1.147,.114),silver)
    # Tie the upper landing back to the existing entrance plaza, preserving
    # passage and sightlines along the axis and across the lawn.
    def plaza(u,v):
        return (4+u,656.87+v,1.5515-.1563*v)
    face([plaza(-24.9,0),plaza(24.9,0),plaza(24.9,10.2),plaza(-24.9,10.2)],silver)
    for s in (-1,1):
        face([plaza(24.9*s,0),plaza(24.9*s,10.2),(4+24.9*s,656.87,-.054)],grey)
    for j in range(-6,7):
        span(plaza(3.835*j,0),plaza(3.835*j,10.2),.024,.027,edge)
    for s in (-1,1):
        for j in range(3):
            X=4+s*(8.45+6.32*j);Y=638.41
            cyl((X,Y,-.031),(X,Y,.12),1.12,grey,18)
            cyl((X,Y,.116),(X,Y,.637),.716,brick,18,.927)
            cyl((X,Y,.595),(X,Y,.688),.961,pink,18)
            cyl((X,Y,.684),(X,Y,.722),.865,dark,18)
            cyl((X,Y,.716),(X,Y,1.422),.091,dark,9)
            g.ball((X,Y,1.748),(1.027,1.019,.991),leaves[1],12)
            for i in range(73):
                a=2.4*i;t=(i+.5)/36.5-1;r=.859*(1-t*t)**.5
                g.ball((X+r*cos(a),Y+r*sin(a),1.748+t*.85),
                       (.281,.281,rnd.uniform(.239,.311)),rnd.choice(leaves),6)
