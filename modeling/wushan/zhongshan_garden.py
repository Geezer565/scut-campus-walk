"""五山中山像广场。正南入口双阶、花钵和圆形花坛，位置据实景估算。"""
from math import sin,cos,tau
from random import Random

Y=198.55
BASE_Z=.80

def tree(g,s,a,j,dx,dy,h):
    # Keep the same calls to g.tree, hence the same seed sequence elsewhere.
    x=s*(22.7,(7.7,8.3,12.2,12.2,6.1,7.9)[j],16.8)[a]+dx*.55
    y=Y-19.5+j*9.55+dy*.61
    g.tree(x,y,.47,h,'palm' if a==0 else 'tree')
    if a:
        wash=g.mat('中山广场 · 树干石灰','#d5d3c4')
        g.cyl((x,y,.48),(x,y,1.43+dx*.12),h*.043,wash,13,h*.031)

def build(g):
    rng=Random(1788);u=rng.uniform
    def mat(name,color):return g.mat('中山广场 · '+name,color)
    stone=mat('花岗砖','#aca9a3');rim=mat('白麻石','#cfcac0')
    dark=mat('深灰石','#807d75');green=mat('grass 草坡','#769041')
    hedge=mat('grass 绿篱','#436126');white=mat('白漆','#eeeae2')
    leaves=[mat('叶片'+str(j),c) for j,c in enumerate(('#647e21','#3e661d','#94a733'))]
    yellow=[mat('黄菊'+str(j),c) for j,c in enumerate(('#ffcc1f','#ffe35b','#f5b627','#f6ea7e'))]
    pink=[mat('粉杜鹃','#d93e77'),mat('洋红','#b61951')]
    red=[mat('一串红','#cf241c'),mat('朱红','#ea3924')]
    def box(x,y,z,w,d,h,m):
        g.box((x,Y+y,z),(w,d,h),m)
    def drum(y,z,r,t,s,m,n=72):
        g.cyl((0,Y+y,z),(0,Y+y,t),r,m,n,s)
    # Top of plaza +0.26. The cross street runs along the southern approach.
    box(0,4.35,.13,51,55.3,.26,stone)
    box(0,-23.55,.065,51,.5,.13,dark)
    box(0,-25.55,.007,51,3.5,.023,stone)
    for y,z in [(-23.8,.13),(-23.3,.26)]:
        box(0,y+.032,z+.002,11.2,.071,.012,rim)
    for i in range(-16,17):box(i*1.5,4.35,.261, .023,55.27,.003,dark)
    for i in range(-15,22):box(0,i*1.5,.264,50.97,.023,.002,dark)
    for s in (-1,1):
        # Lawn flanks step back around the statue to leave a circular walk.
        for x0,x1,y0,y1 in [(10.4,25.5,-23.3,32),(5.6,10.4,-23.3,-8),(3.2,10.4,10,32)]:
            w=x1-x0;d=y1-y0;x=s*(x1+x0)/2;y=(y1+y0)/2
            box(x,y,.357,w,d,.19,dark)
            box(x,y,.463,w+.04,d+.04,.068,rim)
            box(x,y,.493,w-.39,d-.39,.055,green)
            box(s*(x0+.44),y,.545,.46,d-.55,.165,hedge)
        for x,y,bloom in [(6.45,-22.58,pink),(6.95,-25.16,red)]:
            top=.91 if bloom==pink else .68
            box(s*x,y,top*.5,2.03,1.48,top,stone)
            box(s*x,y,top,2.11,1.56,.115,rim)
            box(s*x,y,top+.089,1.91,1.39,.09,hedge)
    def flower(x,y,z,r,palette):
        # Each rosette has an uneven petal rim over its own folded leaves.
        y+=Y;phi=u(0,tau)
        for i in range(3):
            a=phi+i*tau/3;dx=r*cos(a);dy=r*sin(a)
            g.face([(x,y,z-.185),(x+dx-dy*.47,y+dy+dx*.47,z-.109),
                    (x+1.7*dx,y+1.7*dy,z-.062),(x+dx+dy*.47,y+dy-dx*.47,z-.10)],rng.choice(leaves))
        edge=[(x+r*cos(phi+i*tau/8),y+r*sin(phi+i*tau/8),z+u(-.03,.016)) for i in range(8)]
        g.mesh(edge+[(x,y,z+r*.49),(x,y,z-.062)],
               [(i,(i+1)%8,8) for i in range(8)]+[((i+1)%8,i,9) for i in range(8)],rng.choice(palette))
    # Low segmented kerbstones, sloped sward and a rolled bed of chrysanthemums.
    drum(0,.255,5.10,.368,5.10,dark,112)
    drum(0,.368,5.115,.463,5.095,rim,112)
    drum(0,.454,4.965,BASE_Z,2.83,green,112)
    drum(0,.473,4.942,.775,4.83,hedge,112)
    drum(0,.775,4.83,.786,4.04,green,112)
    for i in range(72):
        a=tau*i/72
        g.box((5.04*cos(a),Y+5.04*sin(a),.465),(.136,.018,.005),dark,rot=(0,0,a))
    for radius,n,h in [(4.86,194,.955),(4.62,183,1.006),(4.38,178,.98),(4.14,162,.919)]:
        for i in range(n):
            a=tau*(i+u(-.23,.23))/n;r=radius+u(-.071,.071)
            flower(r*cos(a),r*sin(a),h+u(-.072,.056),u(.062,.126),yellow)
    # Tiered flower pot and round white picket fence stand below the steps.
    y=-25.4
    drum(y,.016,1.17,.271,1.17,hedge)
    drum(y,.263,1,.687,.69,hedge)
    drum(y,.68,.43,.97,.51,leaves[0])
    for i in range(93):
        a=tau*i/93
        g.box((1.198*cos(a),Y+y+1.198*sin(a),.131),(.053,.064,.225),white,rot=(0,0,a))
        g.cyl((1.198*cos(a),Y+y+1.198*sin(a),.238),(1.198*cos(a),Y+y+1.198*sin(a),.278),.035,white,5,.005)
    for radius,n,z,pal in [(1.104,58,.407,red),(.902,49,.536,yellow),(.73,40,.767,red),(.468,31,1.038,yellow),(.255,16,1.122,yellow),(.07,5,1.17,yellow)]:
        for i in range(n):
            a=tau*i/n
            flower(radius*cos(a),y+radius*sin(a),z+u(-.043,.048),u(.061,.103),pal)
    for s in (-1,1):
        for x,y,h,pal in [(6.45,-22.58,1.147,pink),(6.95,-25.16,.927,red)]:
            for i in range(75):
                flower(s*x+u(-.85,.85),y+u(-.58,.58),h+u(-.058,.063),u(.069,.127),pal)
