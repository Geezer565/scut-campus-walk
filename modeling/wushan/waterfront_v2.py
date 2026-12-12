"""Wushan waterfront, in metres. The 2024 front and 2025 oblique photos in
sections 07 and 09 of https://www.sohu.com/a/799604504_121124300 and
https://www.sohu.com/a/927049543_121124300 establish the bay counts,
recessed balconies, tiered roofs, masonry bridge and pavilion base.
Depths, vertical levels, arch curvature and finishes are estimates.
"""
from math import sin,cos,pi,sqrt
from random import Random


def liwu(g):
    rng=Random(240825)
    def m(n,c,r=.72,k=0):return g.mat('励吾 · '+n,c,r,k)
    brick=m('陶土面砖','#c47855')
    pale=m('浅橙面砖','#cf845e')
    shadow=m('深赭面砖','#975641')
    soffit=m('廊下石米','#b9afa1')
    white=m('檐板白石','#e5e3d7')
    sill=m('花岗石滴水线','#bbb5ab')
    trim=m('窗框','#464749',.39,.32)
    bar=m('金属扶手','#75726d',.42,.4)
    deep=m('楼梯间阴影','#222b30')
    blue=m('门楣玻璃','#306571',.26,.32)
    glass=[m('玻璃'+str(j),c,.24,.42) for j,c in enumerate(('#394e58','#334652','#324045','#455862','#566364'))]
    drapes=[m('窗帘'+str(j),c) for j,c in enumerate(('#877d71','#adb1ab','#beb19b','#9c9c93'))]
    def b(x,y,z,w,d,h,mat):
        g.box((5+x,y,z),(w,d,h),mat)

    # Construct the reveals around genuinely recessed glazing. The opening
    # depth and mullions stay visible when moving past the side elevations.
    def wall(x,y,angle,width,centers,levels,lo,hi,mat,w=2.02,h=2.04):
        ca,sa=cos(angle),sin(angle)
        def B(u,v,z,L,D,H,M):
            if min(L,D,H)>.001:
                g.box((5+x+u*ca-v*sa,y+v*ca+u*sa,z),(L,D,H),M,(0,0,angle))
        last=lo
        for z in levels:
            B(0,.22,(last+z-h/2)/2,width,.44,z-h/2-last,mat)
            last=z+h/2
            prev=-width/2
            for u in centers:
                B((u-w/2+prev)/2,.22,z,u-w/2-prev,.44,h,mat)
                prev=u+w/2
                B(u,.317,z,w+.014,.09,h+.003,rng.choice(glass))
                B(u,.108,z-h/2,w+.112,.42,.077,sill)
                for t in (-.49,0,.49):
                    B(u+t*w,.239,z,.054,.084,h,trim)
                for t in (-.48,.241,.48):
                    B(u,.243,z+t*h,w,.075,.052,trim)
                if rng.random()<.47:
                    side=rng.choice([-1,1])
                    B(u+.34*side*w,.263,z-.127*h,.269*w,.012,.702*h,rng.choice(drapes))
            B((prev+width/2)/2,.22,z,width/2-prev,.44,h,mat)
        B(0,.22,(hi+last)/2,width,.44,hi-last,mat)

    def rail(x,y,z,w):
        for t in (.171,.473,.904):
            b(x,y,z+t,w,.071,.051,bar)
        for j in range(12):
            b(x+(j/11-.5)*w,y,z+.446,.038,.049,.93,bar)

    # The seven central bays, two shaded galleries, then a single bay at
    # each end. The narrower end windows wrap round the outer shoulders.
    levels=[11.32+3.305*j for j in range(8)]
    wall(0,685.7,0,22.68,[i*3.15 for i in range(-3,4)],levels,9.93,36.15,brick)
    b(0,700.94,22.87,22.62,29.63,25.84,brick)
    b(0,703.44,22.13,41.46,23.51,24.4,shadow)
    wall(0,715.55,pi,42,[i*3.19 for i in range(-6,7)],levels[:-1],9.92,34.42,brick,1.84)
    for side in (-1,1):
        x=side*13.58
        b(x,690.38,25.1,4.68,.32,30.65,shadow)
        for u in (-1,1):
            b(x+u*1.96,688.081,25.19,.712,5.31,30.56,brick)
        for z in [9.98+3.305*j for j in range(10)]:
            b(x,688.07,z,3.342,5.158,.712,brick)
            b(x,688.1,z-.358,3.232,4.98,.067,soffit)
            b(x,690.162,z+1.456,2.16,.123,2.287,deep)
            if z<38:rail(x,685.827,z+.327,3.25)
        b(x,688,40.41,4.94,5.71,.367,white)
        b(x,688,40.62,4.65,5.51,.104,sill)
        # Dark recessed side stair glazing and adjacent punched windows.
        b(side*13.34,691.06,21.99,4.29,1.79,24.08,shadow)
        wall(side*18.345,690.41,0,5.31,[0],levels[:-1],9.88,34.36,pale)
        wall(side*21,702.98,side*pi/2,25.14,[-6.32,0,6.32],levels[:-1],9.9,34.36,brick,2.45)
        b(side*21,702.98,22.64,.046,2.67,23.32,deep)
        for z in levels[:-1]:
            b(side*21.04,702.98,z,.06,2.28,2.61,glass[1])
            for j in (-1,0,1):
                b(side*21.1,702.98+j*1.098,z,.07,.074,2.69,trim)
        # Open colonnade supporting the low green roofs.
        b(side*18.45,703,34.32,5.93,25.84,.452,white)
        b(side*18.45,703,37.477,5.88,25.67,.37,white)
        for k in range(7):
            b(side*20.54,690.69+4.09*k,35.89,.594,.64,2.94,white)
        b(side*16.061,690.69,35.89,.61,.64,2.94,white)
        b(side*18.23,703,37.69,7.96,26.72,.128,sill)
        b(side*7.86,686.94,36.55,7.03,3.05,1.13,shadow)
        b(side*7.86,686.94,37.04,8.38,6.18,.308,white)
        for u in (-3.13,0,3.13):
            b(side*7.86+u,684.96,35.51,.414,.485,2.941,white)
        b(side*7.86,685.29,34.18,7.04,1.29,.21,white)
    b(0,702.94,36.43,31.28,24.62,4.39,brick)
    b(0,690.88,38.8,22.58,8.32,5.48,brick)
    wall(0,685.515,0,9.51,[-3.15,0,3.15],[37.75],36.06,40.52,brick,1.932,1.74)
    b(0,686.35,38.17,9.4,.91,4.34,brick)
    b(0,685.27,34.257,8.66,1.277,.294,sill)
    rail(0,684.77,34.36,8.34)
    # Five framed dark openings in the crown. Two crisp stone bands below
    # the eaves separate the brickwork from the glazed tile canopy.
    b(0,701.2,41.44,31.34,23.97,5.98,brick)
    b(0,689.09,42.193,14.67,.347,3.446,white)
    for i in range(-2,3):
        b(i*3.064,688.876,42.19,1.926,.11,2.754,deep)
        for s in (-1,1):b(i*3.064+s*1.052,688.713,42.23,.152,.407,2.89,white)
    for i,(w,d,z,h) in enumerate([(31.9,24.45,43.98,.23),(32.89,25.07,44.26,.364),
                                   (34.14,25.84,44.52,.169),(35.46,26.61,44.69,.218)]):
        b(0,701.2,z,w,d,h,sill if i==2 else white)
    # Two-storey entrance portico, tiled side wings, paired upper supports.
    b(0,676.32,5.543,37.35,5.65,.318,soffit)
    b(0,675.36,8.389,37.86,4.03,.295,white)
    b(0,675.36,8.598,38.51,4.19,.134,sill)
    b(0,674.71,8.936,15.38,6.29,.38,white)
    b(0,674.71,9.144,16.51,6.63,.139,sill)
    b(0,672.63,5.61,15.6,2.21,.401,white)
    b(0,673.12,5.128,6.54,.385,.857,blue)
    g.text('励吾科技楼',(5,672.927,5.058),.638,m('鎏金字','#f1cf83',.34,.33),.032,style='kai')
    for s in (-1,1):
        b(s*24.36,682.75,6.58,13.59,10.04,13.4,pale)
        b(s*24.36,682.75,12.99,13.93,10.65,.353,white)
        wall(s*24.36,677.34,0,13.58,[-4.23,0,4.23],[3.42,8.41],.23,12.75,brick,2.83,3.17)
        for u in (4.13,6.29,11.57,16.41):
            y=673.232 if u<9 else 674.67
            b(s*u,y,2.74,1.725,1.448,5.49,brick)
            b(s*u,y,1.593,1.884,1.534,.224,sill)
            if u>9:rail(s*(u-2.43),y-.34,5.64,4.28)
            for j in (-1,1):
                b(s*u+j*.445,y-.425,7.176,.427,.632,3.13,white)
            b(s*u,y-.418,5.873,1.711,.922,.206,white)
        b(s*13.13,677.09,2.51,10.99,2.91,5.03,brick)
        for u in (9.335,13.905):
            b(s*u,675.58,3.21,3.64,.215,2.95,glass[0])
            b(s*u,675.449,4.19,3.75,.087,.105,trim)
            b(s*u,675.449,3.21,.082,.097,2.95,trim)


def west_bridge(g):
    """Span the water between the existing west path and Jin-yin island.
    The crown and voussoirs are on the island bridge, not the pavilion ramp.
    """
    m=g.mat
    cap=m('西湖拱桥 · 压顶石','#d8d1c2')
    pale=m('西湖拱桥 · 花岗砖','#b7ada0')
    stone=m('西湖拱桥 · 石料','#978d80')
    joint=m('西湖拱桥 · 嵌缝石','#685f54')
    moss=m('西湖拱桥 · 水痕','#4a5340')
    shade=m('西湖拱桥 · 洞券阴面','#554c42')
    X=-416.14
    def P(u,v,z):
        # A short turn off the west bank, straight over the arch.
        turn=max(-u-4.3,0)
        return X+u,483.66-.076*u-.0062*turn**2+v,z
    def top(u):
        return .879+1.326*max(0,1-(u/4.81)**2)**2
    def tube(a,b,r,mat,n=6):g.cyl(a,b,r,mat,n)
    def span(a,b,Z1,Z2,y,w,mat):
        g.face([P(a,y-w,Z1),P(b,y-w,Z2),P(b,y+w,Z2),P(a,y+w,Z1)],mat)
    def vertical(a,b,v,h0,h1,z0,z1,mat):
        pts=[P(a,v,h0),P(b,v,h1),P(b,v,z1),P(a,v,z0)]
        g.face(pts if v<0 else pts[::-1],mat)
    # Sample an actual semicircular soffit and carry the curved spandrel
    # up into a solid parapet over the centre of the waterway.
    radius=1.806
    stations=[(-8.86+j*(8.86-radius)/16,.008) for j in range(16)]
    stations += [(-radius*cos(pi*j/36),.008+radius*sin(pi*j/36)) for j in range(37)]
    stations += [(radius+j*(8.14-radius)/16,.008) for j in range(1,17)]
    for j,((a,h),(b,k)) in enumerate(zip(stations,stations[1:])):
        z,Z=top(a),top(b)
        span(a,b,z,Z,0,1.112,pale)
        if 16<=j<52:span(b,a,k,h,0,1.092,shade)
        if j%2==0:tube(P(a,-1.1,z),P(a,1.1,z),.009,joint,4)
        for side in (-1,1):
            v=side*1.092
            vertical(a,b,v,h,k,z,Z,stone)
            if 16<=j<52:
                t=1+.232/radius
                g.face([P(a,v*1.011,h),P(b,v*1.011,k),P(b*t,v*1.011,k*t),P(a*t,v*1.011,h*t)],cap)
                if j%2==0:tube(P(a,v*1.015,h),P(a*t,v*1.015,h*t),.016,joint,4)
            else:
                vertical(a,b,v*1.008,.012,.012,.112,.151,moss)
            for dz,r,ma in [(-.06,.076,cap),(.18,.059,pale),(.842,.085,cap)]:
                tube(P(a,v,z+dz),P(b,v,Z+dz),r,ma,8)
            if min(abs(a),abs(b))<3.14:
                for dy in (-.054,.054):
                    vertical(a,b,v+dy,z,Z,z+.831,Z+.831,pale)
                for dz in (.265,.61):
                    tube(P(a,v*1.061,z+dz),P(b,v*1.061,Z+dz),.021,stone)
    for s in (-1,1):
        for u in (-8.78,-7.45,-6.04,-4.64,-3.18,3.18,4.64,6.04,7.98):
            z=top(u)
            g.box(P(u,1.091*s,z+.422),(.16,.169,.902),cap)
            g.box(P(u,1.091*s,z+.904),(.184,.191,.069),pale)
