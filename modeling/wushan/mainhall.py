"""五山一号楼 • 中座南立面中心为局部原点，北为 +Y。"""
from math import sin, cos
from random import Random


def build(g):
    rng = Random(19601976)
    def material(name, color, r=.75, m=0, e=0):
        return g.mat('一号楼 · '+name, color, rough=r, metal=m, emission=e)
    plaster = material('浅米石米', '#D9D6CC')
    snow = material('白水刷石', '#F0F0E9')
    stone = material('花岗石', '#A79F91')
    coping = material('石压顶', '#C8C7BD', .54)
    aged = material('防水层', '#858581')
    roof = material('隔热板', '#A4A8A6')
    joint = material('灰缝', '#7E7971')
    shadow = material('廊阴', '#333942')
    orange = [material('陶面砖'+str(i), a) for i,a in enumerate(
        ['#C65F2C','#BA5526','#C0582C','#C46130','#BE5F2E'])]
    frame = material('铝合金', '#C2CBC8', .32, .48)
    steel = material('拉丝不锈钢', '#909CA2', .28, .8)
    rubber = material('窗封', '#313737')
    glass = [material('窗玻璃'+str(i), a,.16,.56) for i,a in enumerate(
        ['#35444B','#29373F','#344649','#2E414A','#506366','#455B62'])]
    shade = [material('内帘'+str(i),a,.28,.25) for i,a in enumerate(
        ['#A6B3A8','#A3B8AF','#A5BEB6','#8FA9A5','#859794','#CAD4C7'])]
    lamp = material('廊灯', '#FFF2CC',.42,0,1.15)
    sign = material('铜牌', '#CA9548', .36, .52)
    red = material('防撞条', '#9D2422')
    teal = material('导视牌', '#145371')
    paper = material('张贴纸', '#F6F2DE')
    ink = material('铜牌刻字', '#492F20')
    pot = material('釉陶', '#9F5339', .42)
    soil = material('盆土', '#4A3924')
    leaf = [material('叶片'+str(i),c) for i,c in enumerate(
        ['#44652E','#74963F','#2F541F','#7D923A','#214426'])]
    rose = [material('杜鹃'+str(i),c) for i,c in enumerate(
        ['#B7254B','#DC365E','#DC5C68'])]
    warm = material('办公灯玻璃', '#DAB779',.24,.26,.315)
    office=Random(31105)
    patina=material('铜绿泛水','#697978',.53,.28)
    anodized=material('哑光窗压条','#7D8383',.35,.45)
    gauze=material('办公室纱帘','#CECAAF',.68)
    lampoff=material('乳白灯罩','#BEBDB1')
    def b(x,y,z,w,d,h,m,tilt=0):
        g.box((x,y,z),(w,d,h),m,rot=(tilt,0,0))

    def letters(content,x,y,z,width,mat):
        g.text(content,(x,y,z),width/len(content),mat,.009,style='serif' if mat==ink else 'bold')

    def palm(x,y,z,S):
        for bottom,top,r,R,m in [(0,.5,.191,.272,pot),(.48,.555,.29,.29,pot),
                                 (.55,.562,.265,.265,soil)]:
            g.cyl((x,y,z+bottom*S),(x,y,z+top*S),r*S,m,16,R*S)
        for i in range(24):
            a=rng.uniform(0,6.28)
            h=rng.uniform(.39,1.21)
            L=rng.uniform(.27,.64)*(1.45-.6*h)
            def p(t):
                r=(.05+L*t)*S
                return (x+r*cos(a),y+r*sin(a),z+(.54+h*(t*1.77-t*t*.835))*S)
            g.cyl(p(0),p(.38),.009*S,leaf[2],5)
            for j in range(7):
                t=.365+.083*j
                X,Y,Z=p(t)
                for s in (-1,1):
                    w=s*S*(.135-.56*(t-.61)**2)
                    end=(X+.153*S*cos(a)-w*sin(a),Y+.153*S*sin(a)+w*cos(a),Z+(.21-.28*t)*S)
                    g.face([p(t),p(t+.087),end],rng.choice(leaf))

    def azaleas(x,y):
        b(x,y,.27,3.07,.86,.54,stone)
        b(x,y,.515,3.18,.98,.13,coping)
        b(x,y,.586,2.95,.82,.025,soil)
        for i in range(22):
            xx=x+rng.uniform(-1.43,1.43)
            yy=y+rng.uniform(-.34,.34)
            g.ball((xx,yy,.74),(.32,.26,rng.uniform(.2,.32)),rng.choice(leaf),7)
        for i in range(200):
            xx=x+rng.uniform(-1.53,1.53)
            yy=y+rng.uniform(-.46,.46)
            zz=.97+rng.uniform(-.12,.08)
            tip=(xx+.1,yy+.07,zz+.13)
            g.face([(xx-.07,yy,zz),(xx,yy+.07,zz),tip],rng.choice(leaf))
            g.face([(xx-.05,yy+.075,zz+.035),(xx+.074,yy,zz),tip],rng.choice(leaf))
            if i%3==0:
                g.ball(tip,(.052,.049,.045),rng.choice(rose),5)

    def sash(x,y,bottom,w,h,front=-1,panes=4,articulate=False,door=False):
        """多扇窗，有密封条、上悬气窗、分幅窗帘及外挑窗台。"""
        z=bottom+h/2
        b(x,y,z,w,.095,h,rubber)
        light=rng.choice(glass)
        if articulate and not door and rng.random()<.46:
            light=rng.choice(shade)
        if articulate and not door and rng.random()<.07: light=warm
        if door: light=glass[1]
        yf=y+.054*front
        b(x,yf,z,w-.065,.026,h-.059,light)
        part=w/panes
        split=bottom+h*.69
        if articulate:
            for i in range(panes):
                px=x-w/2+part*(i+.5)
                if rng.random()<.44 and not door:
                    ht=h*rng.uniform(.195,.664)
                    cloth=rng.choice(shade)
                    b(px,yf+front*.018,split-ht*.5,part-.038,.019,ht,cloth)
                    b(px,yf+front*.028,split-ht,part-.038,.028,.025,frame)
                    # Individual offices have either pleated curtain drops or venetian blinds.
                    if office.random()<.65:
                        folds=office.randrange(5,10)
                        delta=(part-.073)/folds
                        for k in range(folds):
                            xw=px+(k-.5*folds)*delta
                            y0=yf+front*.029
                            for l in (0,1):
                                xx=xw+l*delta*.5
                                yy=y0+front*.027*l
                                y2=y0+front*.027*(1-l)
                                g.face([(xx,yy,split),(xx+delta*.5,y2,split),
                                        (xx+delta*.5,y2,split-ht),(xx,yy,split-ht)][::front],
                                        cloth if l else gauze)
                    else:
                        for k in range(1,int(ht/.108)+1):
                            b(px,yf+front*.044,split-k*.108,part-.063,.024,.023,anodized)
                if rng.random()<.17 and not door:
                    a=rng.uniform(.19,.63)
                    ht=h*.29
                    py=yf+front*(.05+sin(a)*ht/2)
                    pz=bottom+h-.028-cos(a)*ht/2
                    b(px,yf+front*.02,bottom+h*.84,part-.035,.018,h*.283,shadow)
                    b(px,py,pz,part-.045,.038,ht,rng.choice(glass),a*front)
                    b(px,py+front*sin(a)*ht/2,pz-cos(a)*ht/2,part-.025,.055,.041,frame,a*front)
                    for side in (-1,1):
                        xx=px+side*(part/2-.041)
                        b(xx,py,pz,.034,.045,ht,frame,a*front)
                        g.cyl((xx,yf+front*.063,bottom+h-.48*ht),
                              (xx,py+front*sin(a)*ht*.26,pz-cos(a)*ht*.26),.011,steel,5)
                if not door:
                    # Step in the lower sliding tracks, the tiny catch and the glass gasket.
                    b(px,yf+front*.08,bottom+.067,part-.056,.052,.031,anodized)
                    if i%2==0:
                        b(px+part*.5-.06,yf+front*.082,bottom+h*.36,.026,.047,.16,anodized)
        rail=yf+front*.048
        for j in range(panes+1):
            b(x-w/2+part*j,rail,z,.054,.072,h+.045,frame)
        for r in [bottom,split,bottom+h]:
            b(x,rail,r,w+.06,.08,.055,frame)
        if not door:
            b(x,y+front*.11,bottom-.065,w+.16,.36,.092,coping)
        else:
            for s in (-1,1):
                xx=x+s*.127
                yy=rail+front*.125
                g.cyl((xx,yy,bottom+.75),(xx,yy,bottom+1.53),.021,steel)
                for dz in (.82,1.47):
                    g.cyl((xx,yy,bottom+dz),(xx,rail,bottom+dz),.015,steel)

    def parapet(x,y,w,d,z):
        b(x,y,z-.12,w,d,.24,roof)
        for s in (-1,1):
            b(x,y+s*(d/2-.1),z+.185,w,.2,.37,aged)
            b(x,y+s*(d/2-.1),z+.385,w+.08,.26,.054,coping)
            b(x+s*(w/2-.1),y,z+.18,.2,d-.4,.36,aged)
            b(x+s*(w/2-.1),y,z+.38,.26,d-.4,.054,coping)
        for i in range(1,int(w/3)):
            b(x-w/2+3*i,y,z+.003,.034,d-.45,.014,aged)
        for i in range(1,int(d/3)):
            b(x,y-d/2+3*i,z+.004,w-.45,.036,.014,aged)

    # 中座 16 跨，1976 年加建。窗墙退进到竖向遮阳板后方。
    span=3.18
    edge=span*8
    step=3.37
    floor=.46
    top=floor+5*step
    # 入口留出有纵深的内厅，玻璃门打开时可见后门和接待台。
    b(0,8.40,(top+3.73)/2,59,15.2,top-3.73,plaster)
    b(0,11.56,1.865,59,8.88,3.73,plaster)
    for s in (-1,1):
        b(s*18.68,3.96,1.865,21.64,6.32,3.73,plaster)
    b(0,8.34,.23,59.14,15.45,.46,stone)
    for s in (-1,1):
        x=s*(edge+29.5)/2
        b(x,.432,top/2,29.5-edge,.82,top,plaster)
        b(x,.52,.38,29.5-edge,.98,.76,stone)
        for yy in [16.29]:
            b(s*34.4,yy-.75,top/2,3.2,2.8,top,plaster)
            b(s*34.4,yy-.75,top+.08,3.47,3.03,.23,coping)
    for level in range(5):
        z=floor+level*step
        b(0,.54,z+.06,edge*2,.62,.17,snow)
        for i in range(16):
            x=(i-7.5)*span
            if level==0 and abs(x)<9.54:
                continue
            sill=1.31 if level else 1.20
            sash(x,.747,z+sill,span-.245,step-sill-.26,articulate=True)
            if level==0:
                b(x,.68,z+.54,span-.08,.34,1.02,plaster)
            else:
                b(x,.47,z+.665,span-.074,.4,1.17,
                  rng.choice(orange) if level!=3 else plaster)
                b(x,.235,z+1.26,span-.06,.22,.071,snow)
            b(x,.254,z+step-.221,span-.09,1.22,.122,snow)
            b(x,-.307,z+step-.28,span-.12,.046,.043,coping)
        for i in range(20):
            x=(i-9.5)*3.4
            sash(x,16.02,z+.99,2.95,2.08,front=1,panes=3)
        b(0,16.152,z+step-.09,65.96,.47,.14,coping)
    # 楼后两端回折、抬高的楼梯间及其长窗。
    for s in (-1,1):
        b(31.25*s,11.25,top/2,3.56,9.55,top,plaster)
        for i in range(5):
            z=floor+step*i
            sash(34.4*s,16.971,z+.42,2.21,2.74,1,3)
            for j in range(2):
                b(s*29.532,10.5+3.5*j,z+1.9,.09,2.7,2.14,rng.choice(glass))
        for x in [24.3,30.3]:
            g.cyl((x*s,16.51,.45),(x*s,16.51,top+.32),.079,frame)
            for i in range(5):
                b(x*s,16.26,i*step+1,.2,.55,.087,steel)
    for i in range(17):
        x=(i-8)*span
        low=floor if abs(x)>9.5 else 4.8
        b(x,.31,(low+top)/2,.31,1.05,top-low,snow)
        b(x,-.231,(low+top)/2,.328,.08,top-low,plaster)
    b(0,7.95,top+.52,59.16,16.17,1.05,plaster)
    b(0,7.96,top+1.093,59.63,16.51,.15,snow)
    parapet(0,8.1,59,15.98,top+1.23)

    # 退台顶层及薄挑檐。
    z=top+1.22
    b(0,8.55,z+1.265,39,11.3,2.53,plaster)
    for front,y in [(-1,2.868),(1,14.24)]:
        for i in range(12):
            x=(i-5.5)*3.2
            sash(x,y,z+.45,2.86,1.78,front,4,front<0)
            b(x-1.6,y+front*.16,z+1.17,.135,.46,2.34,snow)
        b(19.2,y+front*.16,z+1.17,.135,.46,2.34,snow)
    for s in (-1,1):
        for j in range(3):
            x=s*19.55
            y=4.7+3.7*j
            b(x,y,z+1.36,.112,2.98,1.74,rng.choice(glass))
            for k in [-1,0,1]:
                b(x+s*.08,y+k*.76,z+1.36,.085,.071,1.74,frame)
    b(0,8.53,z+2.41,40.1,12.32,.19,plaster)
    b(0,8.53,z+2.52,41.86,13.42,.147,snow)
    b(0,8.53,z+2.61,42.26,13.82,.118,coping)
    b(0,8.53,z+2.69,41.82,13.45,.078,roof)
    for x in (-18.6,18.6):
        g.cyl((x,12.7,z+2.68),(x,12.7,z+4.68),.027,steel)

    # 一楼门厅、两侧带方孔的通透构架与宽雨篷。
    for i in range(3):
        h=.15*(i+1)
        b(0,-4.97+i*.36,h/2,20.6,.374,h,stone)
        b(0,-4.99+i*.36,h,20.66,.38,.035,coping)
    b(0,-1.776,.225,20.6,4.61,.45,stone)
    b(0,-1.776,.455,20.6,4.62,.034,coping)
    for k in range(-8,9):
        b(k*1.18,-1.776,.471,.012,4.62,.007,joint)
    for k in range(1,6):
        b(0,-4.09+k*.77,.471,20.58,.01,.006,joint)
    for j in (-2,-1,1,2):
        sash(j*3.15,.678,.5,3.07,3.23,-1,4,True,True)
        b(j*3.15,.488,1.48,3.11,.015,.107,red)
        b(j*3.15,.487,1.404,3.11,.015,.026,paper)
        if j in (-1,1):
            b(j*4.28,.515,2.061,.405,.018,.567,paper)
            b(j*4.28,.493,2.27,.337,.023,.056,red)
            for i in range(7):
                b(j*4.28,.493,2.2-.044*i,rng.uniform(.231,.323),.018,.009,shadow)
    b(0,.67,3.235,3.13,.088,.984,glass[1])
    for i in range(-2,3):
        b(i*.773,.575,3.23,.06,.111,1.02,frame)
    for z in (2.73,3.73):
        b(0,.565,z,3.15,.125,.075,frame)
    b(0,1.42,.469,3.35,2.41,.022,coping)
    b(0,-.58,.484,3.76,1.78,.012,red)
    b(0,7.013,2.08,7.85,.136,3.26,shadow)
    for i in range(-3,4):
        b(i*1.13,6.91,2.10,.08,.074,3.23,frame)
    b(0,5.52,1.03,4.74,1.04,1.14,stone)
    b(0,5.52,1.608,4.96,1.29,.089,coping)
    for x in (-1.25,.495):
        b(x,5.31,1.85,.115,.111,.51,steel)
        b(x,5.31,1.965,.684,.072,.408,shadow)
    for s in (-1,1):
        for y in (1.16,3.14,5.27):
            b(1.41*s,y,3.687,1.15,.236,.066,lamp)
        # 双扇门各自绕门轴旋开，保留防撞条与金属把手。
        angle=(-1.18 if s<0 else -2.35)
        def swivel(t,z,w,d,h,m):
            g.box((s*1.535+t*cos(angle),.566+t*sin(angle),z),(w,d,h),m,rot=(0,0,angle))
        swivel(.76,1.61,1.504,.051,2.17,glass[0])
        for z in (.54,2.681): swivel(.76,z,1.53,.081,.069,frame)
        for u in (0,1.52): swivel(u,1.61,.063,.091,2.2,frame)
        swivel(.76,1.48,1.52,.076,.11,red)
        swivel(1.385,1.598,.038,.24,.72,steel)
        palm(s*5.29,-2.22,.472,1.33)
        palm(s*5.84,-2.61,.472,.87)
        for j in range(4):azaleas(s*(12.37+j*3.6),-1.23)
    # 师生服务大厅入口导视。
    b(-3.97,-2.84,.514,1.05,.65,.082,steel)
    b(-3.97,-2.84,.992,.101,.112,.922,steel)
    b(-3.97,-2.84,1.735,1.14,.104,.822,teal)
    letters('师生服务中心',-3.97,-2.8923,1.87,.965,paper)
    b(-4,-2.905,1.60,.53,.021,.04,paper)
    g.face([(-3.76,-2.912,1.475),(-3.54,-2.912,1.60),(-3.76,-2.912,1.725)],paper)
    for s in (-1,1):
        for x in (6.47,9.82):
            b(x*s,-2.06,2.49,.46,.77,4.04,plaster)
            b(x*s,-2.06,.68,.52,.8,.43,stone)
        for j in range(6):
            b(s*(6.5+.66*j),-2.205,2.48,.123,.32,4.0,snow)
        for j in range(7):
            b(s*8.15,-2.204,.788+.613*j,3.39,.33,.113,snow)
        b(s*8.17,-2.396,3.392,2.22,.11,.58,sign)
        letters('师生服务中心' if s<0 else '一号楼',s*8.17,-2.4513,3.392,1.843 if s<0 else 1.043,ink)
        for j in range(4):
            x=s*(1.3+2.43*j)
            b(x,-1.52,4.35,.47,.49,.063,frame)
            b(x,-1.52,4.311,.35,.37,.022,lamp)
    b(0,-1.414,4.53,20.68,4.82,.31,plaster)
    for k in range(-9,10):
        b(k*1.08,-1.42,4.374,.023,4.81,.015,joint)
    for k in range(1,5):
        b(0,-3.84+k*.91,4.373,20.64,.021,.013,joint)
    b(0,-1.454,4.717,20.99,5.06,.103,snow)
    b(0,-1.42,4.79,20.64,4.87,.06,aged)
    b(0,-3.842,4.546,20.82,.07,.27,coping)
    b(0,-3.882,4.42,20.84,.045,.055,steel)
    # 东西两翼 4 层；二层起南面为开放外廊，橙色实体栏板。
    for s in (-1,1):
        X=40.5*s
        wh=4.0
        wtop=floor+wh*4
        b(X,3.085,wtop/2,22,7.25,wtop,plaster)
        b(X,-1.72,(floor+wh)/2,22,2.52,floor+wh,plaster)
        b(X,-3.019,.29,22,.23,.58,stone)
        for k in range(4):
            z=floor+wh*k
            if k:
                b(X,-1.92,z,22.24,3.09,.24,plaster)
                b(X,-3.39,z+.61,22.16,.21,1.02,rng.choice(orange))
                b(X,-3.399,z+1.185,22.18,.275,.1,snow)
                b(X,-3.41,z-.019,22.32,.32,.235,snow)
            for j in range(6):
                x=s*(29.5+22*(j+.5)/6)
                isdoor=k and j in (0,4)
                sash(x,-.605 if k else -3.07,z+(.04 if isdoor else .71),
                     2.5 if k else 3.26,3.31 if isdoor else 2.62,-1,4,True,isdoor)
                sash(x,6.755,z+.79,2.85,2.58,1,4)
                if k:
                    b(x,-1.85,z+3.84,1.02,.22,.11,frame)
                    b(x,-1.85,z+3.775,.99,.18,.03,lamp)
            b(X,6.84,z+3.69,22.34,.7,.126,coping)
        for j in range(7):
            x=s*(29.5+22*j/6)
            b(x,-3.234,wtop*.5,.46,.61,wtop,snow)
            b(x,-3.244,.31,.535,.69,.62,stone)
        b(X,1.7,wtop,22.6,10.87,.27,snow)
        b(X,-3.40,wtop+.43,22.43,.25,.78,orange[0])
        b(X,-3.4,wtop+.86,22.62,.35,.119,snow)
        parapet(X,1.72,22.25,10.43,wtop+.19)
        # 突出的楼梯间与端楼。窄竖窗、侧向百叶及雨落管。
        sx=55.5*s
        endx=64.5*s
        b(sx,.7,wtop/2,8,22,wtop,plaster)
        b(sx,-10.28,.453,8,.34,.916,stone)
        b(endx,5.2,wtop/2,10,13,wtop,plaster)
        parapet(sx,.7,8.48,22.52,wtop+.17)
        parapet(endx,5.2,10.44,13.41,wtop+.17)
        b(sx,-10.389,wtop/2,4.2,.244,wtop-.73,coping)
        for j in range(7):
            b(sx-2.08+j*.69,-10.565,wtop/2,.151,.549,wtop-.48,snow)
        for k in range(4):
            z=floor+wh*k
            sash(sx,-10.524,z+.36,3.96,3.18,-1,6,True)
            sash(sx,11.752,z+.74,3.7,2.58,1,4)
            for j in range(3):
                x=s*(59.5+(j+.5)*10/3)
                sash(x,-1.347,z+.74,2.76,2.62,-1,4,True)
                sash(x,11.757,z+.74,2.76,2.62,1,4)
                for xx,yy in [(69.54,.69+4.36*j),(59.54,-8.54+2.58*j),(51.46,-8.53+2.32*j)]:
                    b(s*xx,yy,z+2.04,.123,1.78,2.35,rng.choice(glass))
                    axis=s if xx>53 else -s
                    for u in (-.89,0,.89):
                        b(s*xx+.084*axis,yy+u,z+2.04,.087,.077,2.38,frame)
                    b(s*xx+.074*axis,yy,z+2.63,.09,1.87,.07,frame)
                    b(s*xx+.1*axis,yy,z+.83,.48,1.98,.135,coping)
            b(endx,-1.61,z+3.51,10.3,1.05,.161,snow)
            b(endx,11.89,z+3.51,10.3,.68,.15,coping)
        for xx,yy in [(51.15,-3.68),(59.73,-1.55),(68.89,12.05)]:
            g.cyl((s*xx,yy,.3),(s*xx,yy,wtop+.47),.073,frame)
            for k in range(4):
                b(s*xx,yy+(.174 if yy<0 else -.174),1.31+wh*k,.17,.44,.057,steel)
    # Rainwater management at the deep portico and shadow reveals in the fascia.
    for s in (-1,1):
        x=9.653*s
        g.cyl((x,-1.598,.45),(x,-1.598,4.389),.076,frame,10)
        for z in (.76,2.65,4.21):
            b(x,-1.678,z,.21,.21,.05,steel)
        for j in range(6):
            x=s*(j+.5)*1.72
            b(x,-3.887,4.564,.02,.032,.243,joint)
            b(x,-3.31,4.846,1.68,.89,.059,roof)
        for k in range(3):
            y=-5.127+k*.36
            b(s*5.08,y,.179+.15*k,10.13,.057,.014,anodized)
        for lateral in (3.12,8.92):
            x=s*lateral
            for y,z in [(-5.09,.176),(-4.34,.47),(-3.49,.472)]:
                g.cyl((x,y,z),(x,y,z+.855),.025,steel,8)
                g.cyl((x,y,z),(x,y,z+.048),.063,anodized,8)
            for dz in (.47,.85):
                g.cyl((x,-5.23,.123+dz),(x,-4.34,.47+dz),.026,steel,8)
                g.cyl((x,-4.34,.47+dz),(x,-3.45,.47+dz),.026,steel,8)
        for j in range(14):
            x=s*(.376+.728*j)
            b(x,-5.54,.021,.716,.205,.032,shadow)
            for a in range(7):
                b(x+(a-3)*.1,-5.54,.046,.047,.214,.019,anodized)
        # Stagger the joint lines of the blank panels at the two returns.
        for k in range(1,17):
            b(27.5*s,.015,k*.978,3.93,.02,.016,coping)
        for j in range(5):
            b(27.5*s,.013,.46+j*3.37,3.97,.032,.039,stone)
        # Pipe shoes and condensate runs along each open gallery.
        for k in range(1,4):
            z=.46+k*4
            b(s*40.5,-3.533,z+.158,22.05,.075,.047,aged)
            for x in (31.31,45.91):
                b(s*x,-.828,z+3.01,.504,.187,.344,teal)
                b(s*x,-.923,z+3.028,.33,.017,.054,paper)
            for j in range(6):
                b(s*(31.33+3.667*j),-3.543,z+.61,.021,.117,1.01,coping)
        # Recessed machine cabinets on the terraces, below the skyline of the penthouse.
        z=top+1.23
        for j in range(4):
            x=(22.31+j*1.47)*s
            for y in [6.33,11.11]:
                for side in (-1,1):b(x+side*.437,y,z+.157,.154,.945,.31,aged)
                b(x,y,z+.853,1.29,.87,1.093,coping)
                b(x,y-.447,z+.864,1.14,.034,.914,shadow)
                for k in range(8):
                    b(x,y-.479,z+.481+.104*k,1.148,.106,.055,frame,.42)
                b(x,y,z+1.424,1.365,.955,.064,snow)
                g.cyl((x,y,z+1.46),(x,y,z+1.526),.34,anodized,14)
                g.cyl((x,y,z+1.526),(x,y,z+1.548),.269,shadow,14)
                for k in range(7):
                    t=(k-3)*.063
                    b(x+t,y,z+1.55,.016,2*(.275**2-t**2)**.5,.013,frame)
        for y in [6.98,11.76]:
            b(s*23.454,y,z+.15,7.94,.23,.26,patina)
        # Conduit along the set-back upper roof, visible in elevated reverse views.
        z=top+1.22+2.729
        b(0,8.49+6.48*s,z+.072,41.53,.111,.155,patina)
        for j in range(19):
            b((j-9)*2.125,8.51+6.48*s,z+.184,.24,.245,.115,coping)
        b(s*20.64,8.53,z+.076,.122,13.04,.149,patina)
        for j in range(6):
            b(s*(4.1+j*2.88),8.53,z+.008,.036,12.74,.02,aged)
