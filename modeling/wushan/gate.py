"""Wushan south entrance. All distances are in metres from the gate centre."""
from math import sin, cos, pi, hypot
from random import Random

STONE_Y = -33
def _stone(g, stone, dark, pigment, vein):
    sy = STONE_Y
    # Orthographic front profile, cut planes and fractures on the east end.
    border = [(-3.38, .10), (-3.45, .32), (-3.44, .80), (-3.43, 1.20),
              (-3.42, 1.65), (-3.38, 2.01), (-3.27, 2.17), (-3.09, 2.21),
              (-2.22, 2.35), (-1.41, 2.42), (-.48, 2.51), (-.09, 2.53),
              (.29, 2.50), (.85, 2.42), (1.18, 2.40), (1.55, 2.36),
              (2.04, 2.33), (2.38, 2.25), (2.71, 2.12), (2.81, 1.74),
              (2.91, 1.40), (3.21, .65), (3.00, .31), (2.81, .13),
              (2.52, .08), (.7, .085), (-1.4, .088)]
    def front(x,z):
        return (x, sy-.86+.122*z+.009*x*x, z)
    # Use an open typeface and project the characters onto the curved stone.
    letters=type(g)()
    letters.text('华南理工大学',(0,0,0),.863,pigment,.022,font=__import__('os').environ.get("SCUT_BRUSH"))
    for m,(vs,fs) in letters.buf.items():
        g.mesh([(x,y-.006+front(x,z+1.32)[1],z+1.32) for x,y,z in vs],fs,m)
    ink=[]
    cuts = {x for x,z in border} | {i/6 for i in range(-20,19)}
    edges = []
    for loop in [border]+ink:
        for (l,z1),(r,z2) in zip(loop,loop[1:]+loop[:1]):
            cuts.add(l)
            if l!=r:
                m = (z2-z1)/(r-l)
                edges.append((min(l,r),max(l,r),m,z1-m*l))
    cuts = sorted(cuts)
    def inset(x,z,depth):
        a,b,c = front(x,z)
        return (a,b+depth,c)
    depth=.026
    for l,r in zip(cuts,cuts[1:]):
        u = (l+r)/2
        cross = sorted((m*u+c, m,c) for a,b,m,c in edges if a<u<b)
        for j, ((_,m,c),(_,n,d)) in enumerate(zip(cross,cross[1:])):
            t = depth if j%2 else 0
            face = [inset(l,m*l+c,t),inset(r,m*r+c,t),
                    inset(r,n*r+d,t),inset(l,n*l+d,t)]
            if abs(face[1][2]-face[2][2])<1e-7:
                face.pop(2)
            if abs(face[0][2]-face[-1][2])<1e-7:
                face.pop()
            if len(face)>=3:
                g.face(face,pigment if j%2 else stone)
    for loop in ink:
        for (x,z),(a,b) in zip(loop,loop[1:]+loop[:1]):
            g.face([front(x,z),front(a,b),inset(a,b,depth),inset(x,z,depth)],dark)
    # Coarse flaking on the naturally rounded back. The front ring follows
    # the same cut positions as the incised face, including its tiny bevel.
    rng=Random(347)
    prev = [front(x,z) for x,z in border]
    for scale,y,drop in ((1.017,-.41,1.02),(.97,.33,.98),(.89,.64,.91),(.83,.77,.84)):
        ring = []
        for x,z in border:
            dx=rng.uniform(-.05,.05)
            if x>2.38 and .28<z<2.21:
                dx+=max(0,3.4-x)*.77
            ring.append((x*scale+dx, sy+y+(rng.uniform(-.055,.055) if scale>.83 else 0),
                         max(.065, (z-.75)*drop+.76+rng.uniform(-.04,.04))))
        for i in range(len(prev)):
            if scale>1:
                (x,z),(a,b)=border[i-1],border[i]
                line=[prev[i-1]]
                for xx in (cuts if a>x else reversed(cuts)):
                    if min(x,a)<xx<max(x,a):
                        line.append(front(xx,z+(b-z)*(xx-x)/(a-x)))
                line.append(prev[i])
                for v,t in zip(line,line[1:]):
                    g.face([v,t,ring[i]],stone)
            else:
                g.face([prev[i-1],prev[i],ring[i]],stone)
            g.face([prev[i-1],ring[i],ring[i-1]],stone)
        prev=ring
    # Reverse, 2025-01-30 photograph by Liuxingy, Wikimedia Commons:
    # https://commons.wikimedia.org/wiki/File:华南理工大学五山校区南门石碑后文字.jpg
    # Stone remains around the rectangular cut. The four inner reveals are
    # real faces, avoiding a plate that projects beyond the rock.
    dressed=g.mat('南门 • 磨平石面','#928d84',rough=.67)
    reveal=g.mat('南门 • 石刻阴面','#70695d',rough=.92)
    title=g.mat('南门 • 背题','#302d27',rough=.83)
    seal=g.mat('南门 • 朱印','#8d3733',rough=.86)
    pts=[(-2.455,.352),(-2.455,1.873),(2.455,1.873),(2.455,.352)]
    outer=[]
    for k,(lo,hi) in enumerate(((0,6),(6,18),(18,23),(23,27))):
        x,z=pts[k];a,b=pts[(k+1)%4]
        for i in range(lo,hi):
            t=(i-lo)/(hi-lo)
            outer.append((x+(a-x)*t,sy+.77,z+(b-z)*t))
    for i in range(len(prev)):
        g.face([prev[i-1],prev[i],outer[i],outer[i-1]],stone)
    corners=[(x,sy+.77,z) for x,z in pts]
    back=[(x*.987,sy+.706,1.11+.945*(z-1.11)) for x,z in pts]
    for i in range(4):
        g.face([corners[i-1],corners[i],back[i],back[i-1]],reveal if i==2 else stone)
    g.face(back,dressed)
    # Rotate through 180 degrees to read from the north. Vertical title:
    # two short columns above the three larger calligraphic characters.
    text=type(g)()
    for phrase,x,z,step,size in [('南門',2.177,1.584,.131,.091),
                                 ('廣場',2.054,1.584,.131,.091),
                                 ('變遷記',2.112,1.256,.216,.126)]:
        for i,c in enumerate(phrase):
            text.text(c,(x,0,z-i*step),size,title,.004)
    for m,(v,f) in text.buf.items():
        g.mesh([(-x,sy+.707-y,z) for x,y,z in v],f,m)
    # Three muted red seal impressions. No facsimile of a signature or text.
    for x,z,w,h in [(-2.295,1.599,.057,.143),(2.243,1.13,.096,.102),(2.243,.866,.096,.102)]:
        g.box((x,sy+.708,z),(w,.003,h),seal)
        for k in range(8):
            g.box((x+w*rng.uniform(-.35,.35),sy+.71,z+h*rng.uniform(-.34,.34)),
                  (w*.083,.001,h*.22),dressed)
    # Only low-contrast incisions for the two vertical blocks of body text.
    cut=g.mat('南门 • 凿痕','#544e42',rough=.9)
    for i in range(37):
        x=-1.835+i*.102+(.05 if i>=18 else 0)
        for j in range(7):
            z=1.583-j*.132
            if (i,j) in ((0,0),(0,1),(18,0),(36,6),(36,5)):continue
            for k in range(6):
                a=x+rng.uniform(-.038,.013)
                u=z+rng.uniform(-.036,.036)
                d=rng.uniform(.014,.044)
                b=-.032 if k%3==0 else .006
                g.face([(a,sy+.709,u),(a+d,sy+.709,u+b),
                        (a+d,sy+.709,u+b-.011),(a,sy+.709,u-.011)],cut)
    # Deposits in hairline cracks characteristic of the right edge.
    for path in [[(2.55,2.17,.005),(2.66,2.04,.013),(2.68,1.73,.018),
                  (2.75,1.63,.012),(2.71,1.36,.013),(2.62,1.22,.009),
                  (2.60,1.04,.005),(2.55,.92,.003)],
                 [(2.74,1.65,.009),(2.77,1.40,.008),(2.85,1.22,.013),
                  (2.94,.94,.006),(2.98,.79,.003)],
                 [(1.54,.16,.012),(1.78,.29,.019),(1.91,.36,.012),
                  (2.21,.39,.007),(2.50,.45,.003)],
                 [(.35,2.46,.002),(.70,2.27,.005),(.82,2.11,.009),
                  (1.1,2.02,.005),(1.4,1.98,.003),(1.91,1.9,.002)]]:
        for (x,z,w),(a,b,v) in zip(path,path[1:]):
            dx,dz=(z-b)/hypot(a-x,b-z),(a-x)/hypot(a-x,b-z)
            g.face([inset(x+dx*w,z+dz*w,-.005),inset(x-dx*w,z-dz*w,-.005),
                    inset(a-dx*v,b-dz*v,-.005),inset(a+dx*v,b+dz*v,-.005)],vein)


def _portals(g):
    rng=Random(982)
    slab=[g.mat('南门 • 砂岩 '+str(i),c) for i,c in enumerate(('#dfcdb5','#d6c3aa','#ddcab1','#d9c6ae'))]
    cap=g.mat('南门 • 石檐','#ead7bc')
    joint=g.mat('南门 • 石缝','#847968')
    base=g.mat('南门 • 黑花岗石','#505451',rough=.49)
    slat=g.mat('南门 • 百叶铝板','#535550',rough=.43,metal=.58)
    inner=g.mat('南门 • 阴缝','#292b27')
    iron=g.mat('南门 • 铸铁','#282e30',rough=.46,metal=.66)
    steel=g.mat('南门 • 拉丝不锈钢','#b6b7b3',rough=.29,metal=.81)
    jade=g.mat('南门 • 门禁显示','#549490',rough=.38)
    black=g.mat('南门 • 伸缩门轮胎','#1e2423')
    brass=g.mat('南门 • 警示带','#d59329',rough=.5)
    white=g.mat('南门 • 护栏反光漆','#e2ddd4')
    red=g.mat('南门 • 反光红漆','#be3b31')
    trim=g.mat('南门 • 古铜收口','#937248',rough=.44,metal=.61)
    glass=g.mat('南门 • 磨砂罩','#fff1cc',rough=.59,emission=.21)
    grey=g.mat('南门 • 门槛','#848580')
    green=g.mat('南门 • 通行绿灯','#48916e',rough=.48,emission=.72)
    def post(x,h=1):
        def box(y,z,w,d,t,mat):
            g.box((x,y,z*h),(w,d,h*t),mat)
        box(0,.33,2.26,2.03,.67,base)
        box(0,.68,2.19,1.96,.045,joint)
        box(0,2.67,2.106,1.88,3.95,joint)
        for i in range(6):
            z=1.021+i*.652
            for dx in [-.615,.615] if i else [0]:
                g.box((x+dx,0,z*h),(.92 if i else 2.15,1.94,.638*h),rng.choice(slab))
        box(0,5.,2.09,1.86,.93,inner)
        for y in (-1,1):
            for j in range(12):
                box(y*.94,1.48+j*.26,.294,.024,.108,slat)
        for j in range(4):
            box(0,4.72+j*.218,2.135,1.962,.162,slat)
            box(0,4.655+j*.218,2.152,1.98,.025,base)
        box(0,5.48,2.23,2.05,.07,joint)
        box(0,5.64,2.43,2.17,.295,cap)
        box(0,5.797,2.36,2.12,.022,slab[1])
        for z,w,d,t,ma in [(.041,2.39,2.13,.082,base),(.118,2.33,2.09,.072,base),
                           (.633,2.29,2.056,.043,base),(4.634,2.21,2.01,.054,cap),
                           (5.494,2.36,2.095,.056,cap),(5.776,2.45,2.18,.036,slab[1])]:
            box(0,z,w,d,t,ma)
        # Recessed ventilator with twin frames and small folded blades.
        for s in (-1,1):
            box(s*.946,2.919,.294,.02,3.22,inner)
            for j in range(12):
                g.box((x,s*.965,(1.515+j*.26)*h),(.287,.069,.035*h),slat,rot=(-s*.39,0,0))
            for i in (-1,1):
                g.box((x+i*.149,s*.96,2.93*h),(.021,.044,3.236*h),trim)
            for z in (.22,.53):
                for dx in (-.96,.96):
                    g.cyl((x+dx,s*1.009,z*h),(x+dx,s*1.026,z*h),.026,slat,n=6)
            g.box((x+s*1.022,0,5.034*h),(.09,1.98,1.05*h),slat)
        # Small downlighter mounted just below the forward lip.
        box(-1.025,5.51,.46,.079,.046,slat)
        box(-1.026,5.482,.38,.062,.013,glass)
    for sign in [-1,1]:
        post(sign*9.075)
        post(sign*12.43)
        for j in range(7):
            g.box((sign*10.755,0,.67+.64*j),(1.24,1.72,.175),slab[0])
            g.box((sign*10.755,-.852,.753+.64*j),(1.21,.054,.034),cap)
        g.box((sign*10.755,0,.19),(1.28,1.8,.38),base)
        post(sign*18.9,.926)
        # Iron side gate with welded scroll diamonds and lower kick plate.
        for lo,hi in ((13.48,17.86),(19.96,24.1),(25.0,30.0)):
            for z,t in ((.19,.14),(.47,.052),(2.8,.09),(3.08,.08)):
                g.box((sign*(lo+hi)*.5,0,z),(hi-lo,.081,t),iron)
            n=int((hi-lo)/.17)
            for i in range(n+1):
                x=sign*(lo+i*(hi-lo)/n)
                g.box((x,0,1.714),(.032,.041,3.09),iron)
                g.cyl((x,0,3.19),(x,0,3.33),.043,iron,n=5,r2=.004)
                if i%2==1 and i<n:
                    for dx in (-.158,.158):
                        for z in (.55,1.41):
                            g.cyl((x,0,z),(x+dx,0,.98),.017,iron,n=5)
        for x in [24.55,29.95]:
            g.box((sign*x,0,1.76),(.92,.93,3.52),slab[1])
            g.box((sign*x,0,3.54),(1.03,1.08,.12),cap)
            g.box((sign*x,0,.29),(.95,.99,.6),base)
        # Collapsed stainless-steel accordion units are open in the middle.
        n=9
        x_end=7.92-.18*(n-1)
        for i in range(n):
            x=7.92-.18*i
            for side in (-1,1):
                y=.29*side
                g.cyl((sign*x,y,.16),(sign*x,y,1.60),.028,steel,n=8)
                g.cyl((sign*x,y,.13),(sign*x,y+side*.06,.13),.119,black,n=9)
                g.cyl((sign*x,y+side*.059,.13),(sign*x,y+side*.067,.13),.066,steel,n=9)
                if i>1:
                    for z1,z2 in ((.23,1.54),(1.54,.23)):
                        g.cyl((sign*x,y+.031*side,z1),(sign*(x+.36),y+.031*side,z2),.021,steel,n=6)
                    g.cyl((sign*(x+.18),y,.88),(sign*(x+.18),y+side*.074,.88),.039,slat,n=7)
            g.cyl((sign*x,-.29,1.6),(sign*x,.29,1.6),.029,steel,n=8)
        x=sign*(x_end-.105)
        g.box((x,0,.852),(.24,.68,1.48),steel)
        g.box((x,0,1.63),(.23,.69,.084),slat)
        for y in (-.345,.345):
            g.box((x,y,1.21),(.19,.015,.55),inner)
            for j in range(6):
                g.box((x,y*1.03,1.41-.08*j),(.143,.009,.034),jade)
            g.box((x,y,.37),(.18,.008,.075),brass)
        # Lower vehicle barrier and kerb stand behind the open gate.
        xb=sign*6.91
        g.box((xb,2.98,.55),(.39,.39,1.1),brass)
        g.box((xb,2.98,1.1),(.41,.41,.13),black)
        g.box((xb,2.774,.86),(.28,.025,.18),inner)
        g.box((xb,2.754,.86),(.204,.015,.066),red)
        g.box((xb,2.98,.049),(.535,.5,.092),base)
        for i in range(6):
            g.box((xb,2.781,.182+i*.055),(.241,.014,.019),slat)
        for y0 in (2.728,3.222):
            g.cyl((xb,2.98,.991),(xb,y0,.991),.089,black,n=16)
            g.cyl((xb,y0,.991),(xb,y0+(.012 if y0>3 else -.012),.991),.054,steel,n=12)
        g.box((xb-sign*2.5,2.982,1.),(5.08,.078,.12),white)
        for j in range(9):
            g.box((xb-sign*(.32+j*.565),2.98,1.),(.243,.082,.124),red)
        g.box((sign*1.24,2.98,.53),(.073,.088,1.04),steel)
        g.box((sign*1.24,2.98,.93),(.22,.09,.049),black)
        g.box((sign*1.24,2.98,.046),(.232,.245,.084),base)
        # Open pedestrian lane and narrow ground guide for the folded gate.
        for y0 in (-.30,.30):
            g.box((sign*4.06,y0,.011),(7.9,.061,.012),grey)
            g.box((sign*4.06,y0,.019),(7.9,.019,.005),steel)
        for y0 in (1.03,4.83):
            g.box((sign*4.17,y0,.009),(4.41,.127,.006),white)
        for i in range(5):
            g.box((sign*1.57,1.23+i*.72,.009),(.103,.46,.005),white)
        x0=sign*1.24
        g.cyl((x0,2.98,1.047),(x0,2.98,1.132),.05,iron,n=9)
        g.cyl((x0,2.98,1.13),(x0,2.98,1.18),.053,green,n=9)
        g.cyl((x0,2.98,1.18),(x0,2.98,1.2),.054,iron,n=9,r2=.026)
        for j in range(2):
            x=sign*(7.18+j*.47)
            y=-1.87+j*.68
            g.box((x,y,.055),(.39,.39,.09),black)
            for k in range(6):
                g.cyl((x,y,.10+k*.098),(x,y,.198+k*.098),.164-.022*k,red if k%2==0 else white,n=10,r2=.142-.022*k)


def _garden(g):
    rng=Random(211)
    sy=STONE_Y
    soil=g.mat('南门 • 花土','#51412b')
    lawn=g.mat('南门 • 地被','#64803d')
    kerb=g.mat('南门 • 路缘','#938f7f')
    edging=g.mat('南门 • 铺石压边','#615d55')
    stone=[g.mat('南门 • 铺砖'+str(i),c) for i,c in enumerate(('#a09c8c','#a89f92','#a09989','#9e9588'))]
    pot=g.mat('南门 • 白陶','#c7c4ae')
    gardenpot=g.mat('南门 • 陶边','#b2a992')
    foliage=[g.mat('南门 • 叶'+str(i),c) for i,c in enumerate(('#304f20','#3c611d','#51732a','#819834','#778f2b','#49661b'))]
    flowers=[g.mat('南门 • 花'+str(i),c) for i,c in enumerate(('#eb4a29','#c82d20','#f06e3d','#ffbf36','#eea722','#ffdb48'))]
    pollen=g.mat('南门 • 花蕊','#ffc84b')
    warm=g.mat('南门 • 花心','#c9711f')
    bloom=Random(717)
    def spray(x,y,z,k,r,flower=-1):
        # Upturned rosettes spread at independently sampled angles.
        a=rng.random()*6.28
        for j in range(k):
            a+=6.28/k
            d=r*rng.uniform(.7,1.2)
            dx,dy=d*cos(a),d*sin(a)
            b=rng.uniform(.12,.38)
            g.face([(x,y,z),(x+dx*.67-dy*b,y+dy*.67+dx*b,z+.40*d),
                    (x+dx,y+dy,z+rng.uniform(.30,.79)*d),
                    (x+dx*.67+dy*b,y+dy*.67-dx*b,z+.30*d)],rng.choice(foliage))
        if flower>=0:
            f=flowers[flower+rng.randrange(3)]
            tip=z+r*rng.uniform(.79,1.14)
            g.face([(x-.005,y,z),(x+.005,y,z),(x+.003,y,tip),(x-.003,y,tip)],foliage[1])
            # Each corolla cups toward the sky at a different angle. Rounded
            # shoulders on either side keep the rim from reading as a star.
            tilt=bloom.uniform(-.16,.49);lean=bloom.uniform(-.33,.33)
            radius=r*bloom.uniform(.26,.386)
            v=[];faces=[];core=[]
            for j in range(7):
                ang=a+j*2*pi/7
                ca,sa=cos(ang),sin(ang)
                rise=bloom.uniform(.08,.38);d=bloom.uniform(.91,1.07)
                def petal(t,k,h):
                    u=radius*(t*ca-k*sa);w=radius*(t*sa+k*ca)
                    return (x+u,y+w,tip+radius*h+u*lean+w*tilt)
                k0=len(v)
                v.extend([petal(.075,0,.02),petal(.68,-.325,.12),
                          petal(.92*d,-.199,rise),petal(d,0,rise+.067),
                          petal(.92*d,.199,rise),petal(.68,.325,.11)])
                faces.extend((k0,k0+q,k0+q+1) for q in range(1,5))
                core.append(petal(.31,0,.109))
            g.mesh(v,faces,f)
            g.mesh([(x,y,tip+.224*radius)]+core,[(0,i+1,1+(i+1)%7) for i in range(7)],
                   pollen if flower==0 else warm)
    # Recurring modern ceramic flowerpots aligned along the main pillars.
    for s in (-1,1):
        for j in range(15):
            x=s*(8+j*.395)
            y=-1.23+rng.uniform(-.02,.02)
            g.cyl((x,y,.002),(x,y,.027),.135,gardenpot,n=12,r2=.125)
            g.cyl((x,y,.023),(x,y,.335),.124,pot,n=12,r2=.19)
            g.cyl((x,y,.298),(x,y,.331),.195,gardenpot,n=12)
            g.cyl((x,y,.322),(x,y,.346),.194,pot,n=12,r2=.188)
            g.cyl((x,y,.328),(x,y,.346),.172,soil,n=9)
            for t in range(8):
                a=t*pi/4
                spray(x+.118*cos(a),y+.118*sin(a),.34,5,.106,0)
            for t in range(4):
                a=t*pi/2
                spray(x+.046*cos(a),y+.046*sin(a),.387,4,.13,0)
    # Light paving behind the stone and darker edge course.
    g.box((0,sy+.333,.022),(12,3.33,.048),edging)
    for i in range(15):
        for j in range(6):
            g.box((-.8*7+i*.8,sy+.333+(j-2.5)*.55,.052),(.793,.543,.018),rng.choice(stone))
    # Only a low bank of flowers borders the stone. The lawn and the
    # paved space for graduation pictures continue in entry_v2.
    g.box((0,sy-1.86,.072),(8.08,1.1,.09),lawn)
    for s in (-1,1):
        g.box((s*4.053,sy-1.86,.096),(.086,1.25,.158),kerb)
    for i in range(10):
        g.box(((i-4.5)*.81,sy-2.445,.096),(.805,.083,.158),kerb)
    # Bright narrow row under the lettering, then lower turf with yellow daisies.
    for j in range(44):
        x=(j-21.5)*.176
        g.ball((x,sy-1.59,.233),(.25,.31,rng.uniform(.128,.17)),foliage[rng.randrange(3)],n=10)
        for i in range(12):
            a=rng.uniform(.77,2.5)
            spray(x+rng.uniform(-.1,.1),sy-1.59-.30*sin(a),.23+.155*cos(a),3,.098)
        for i in range(16):
            y=sy-rng.uniform(1.33,1.99)
            d=abs(sy-1.57-y)
            spray(x+rng.uniform(-.091,.091),y,.44-.46*d+rng.uniform(-.05,.02),5,.129,0 if i%3 else -1)
    for i in range(325):
        x=rng.uniform(-3.92,3.92)
        y=sy-rng.uniform(1.96,2.34)
        spray(x,y,.118,5,rng.uniform(.085,.169),3 if i%2 else -1)


def build(g):
    stone=g.mat('南门 • 黄蜡色刻石','#d0b68f',rough=.81)
    dark=g.mat('南门 • 字槽','#5b1916',rough=.71)
    pigment=g.mat('南门 • 丹砂题名','#b5241c',rough=.53)
    vein=g.mat('南门 • 石脉','#998266',rough=.87)
    _stone(g,stone,dark,pigment,vein)
    _portals(g)
    _garden(g)
