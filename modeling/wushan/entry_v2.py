"""Zhixin Garden, south of Wushan's inscription stone.

Photo-based proportions, not a site survey.  References:
https://xxgk.scut.edu.cn/2022/1214/c96a46063/page.htm
https://mooool.com/beautifying-the-campus-a-landscape-improvement-project-at-south-china-university-of-technologys-south-gate-area-and-surrounding-area-by-architecture-design-research-institute-south.html
The Guangzhou watercourses are simplified relief, with real gaps in the
polished slabs. The three markers use simplified building silhouettes.
"""
from math import cos, sin, pi, tau, radians, hypot
from random import Random

CY = -98.
R = 6.25


def _arc(g, centre, r0, r1, z0, z1, mat, n=128, start=0., end=tau):
    """An annular strip with an inner and outer riser."""
    x,y=centre
    v=[]; f=[]
    for i in range(n+1):
        a=start+(end-start)*i/n
        k=4*i
        v.extend((x+r*cos(a),y+r*sin(a),z)
                 for r,z in ((r0,z0),(r0,z1),(r1,z1),(r1,z0)))
        if i<n:
            for j in range(3):
                p=k+j
                f.append((p,p+1,p+5,p+4))
    if end-start<tau:
        f.extend([(3,2,1,0),(4*n,4*n+1,4*n+2,4*n+3)])
    g.mesh(v,f,mat)


def _map(g):
    plate=g.mat('华园印记 · 磨光岩板','#47515a',.22,.19)
    edge=g.mat('华园印记 · 岩板侧面','#24272a',.35)
    cut=g.mat('华园印记 · 刻槽','#292e33',.32)
    gold=g.mat('华园印记 · 铜嵌条','#ce9958',.25,.63,.06)
    satin=g.mat('华园印记 · 拉丝金属','#a2a8ab',.37,.55)
    light=g.mat('华园印记 · 琥珀透镜','#ffe1a7',.28,.45,.27)
    # Split the dark inlay into individual islands. The gaps follow
    # the main channel and southern branches seen in the design diagram.
    def arc(a,b):
        n=round((b-a)/3)
        return [(cos(radians(a+i*(b-a)/n)),sin(radians(a+i*(b-a)/n)))
                for i in range(n+1)]
    pieces=[
        arc(0,173)+[(-.89,.099),(-.758,.027),(-.61,.101),(-.5,.12),(-.34,.09),
                    (-.11,.087),(.025,.063),(.174,.023),(.275,-.014),(.391,-.072),
                    (.443,-.135),(.523,-.212),(.564,-.323),(.615,-.405),
                    (.672,-.306),(.702,-.194),(.81,-.116),(.939,-.085)],
        arc(175,306)+[(.554,-.663),(.538,-.507),(.491,-.386),(.438,-.28),
                      (.319,-.217),(.234,-.223),(.159,-.294),(.114,-.438),
                      (.074,-.491),(-.012,-.531),(-.107,-.516),(-.241,-.516),
                      (-.43,-.468),(-.572,-.342),(-.657,-.397),(-.75,-.406),
                      (-.844,-.429),(-.9,-.424),(-.855,-.412),(-.751,-.39),
                      (-.663,-.38),(-.587,-.324),(-.67,-.263),(-.698,-.166),
                      (-.773,.003),(-.896,.084)],
        arc(311,359)+[(.928,-.118),(.836,-.143),(.732,-.215),(.703,-.328),
                      (.636,-.457),(.659,-.488),(.758,-.465),(.825,-.456),
                      (.849,-.482),(.752,-.487),(.656,-.517),(.613,-.514)],
        [(-.752,.004),(-.684,-.15),(-.643,-.234),(-.49,-.266),(-.385,-.31),
         (-.267,-.323),(-.18,-.351),(-.102,-.334),(-.12,-.251),(-.067,-.188),
         (.08,-.124),(.174,-.081),(.215,-.066),(.137,-.013),(.023,.023),
         (-.107,.062),(-.363,.069),(-.486,.052),(-.59,.081)],
        [(-.62,-.259),(-.556,-.328),(-.427,-.43),(-.231,-.475),(-.15,-.475),
         (-.228,-.37),(-.38,-.336),(-.5,-.286)],
        [(-.177,-.384),(-.115,-.467),(-.047,-.494),(.035,-.464),(.076,-.412),
         (.135,-.255),(.197,-.2),(.273,-.17),(.228,-.101),(.131,-.125),(.015,-.25),
         (-.06,-.355)],
        [(-.085,-.302),(.026,-.202),(.057,-.156),(-.043,-.207),(-.094,-.247)],
        [(.193,-.02),(.265,-.087),(.34,-.141),(.39,-.147),(.351,-.094)],
        [(.319,-.174),(.402,-.205),(.47,-.264),(.52,-.361),(.483,-.261),(.423,-.184)]
    ]
    def p(x,y,z):return (R*x,CY+R*y,z)
    for poly in pieces:
        if sum(x*b-y*a for (x,y),(a,b) in zip(poly,poly[1:]+poly[:1]))<0:
            poly.reverse()
        g.face([p(x,y,.093) for x,y in poly],plate)
        for i,(x,y) in enumerate(poly):
            a,b=poly[i-1]
            g.face([p(a,b,.007),p(x,y,.007),p(x,y,.093),p(a,b,.093)],edge)
            if min(hypot(x,y),hypot(a,b))<.991:
                g.cyl(p(a,b,.043),p(x,y,.043),.012,gold,6)

    # Shallow inlaid streets. Each polyline ends at a bank or a street junction.
    lines=[
        [(-.88,.114),(-.84,.24),(-.72,.32),(-.55,.344),(-.48,.4),(-.29,.44),
         (-.01,.418),(.26,.46),(.51,.38),(.626,.38),(.826,.32)],
        [(-.725,.035),(-.661,.168),(-.65,.319),(-.61,.433),(-.637,.688)],
        [(-.523,.116),(-.533,.279),(-.497,.352),(-.531,.578),(-.456,.843)],
        [(-.37,.117),(-.329,.25),(-.29,.44),(-.244,.584),(-.219,.89)],
        [(-.153,.089),(-.152,.26),(-.102,.426),(-.123,.576),(-.094,.763),(-.047,.987)],
        [(.061,.06),(.103,.246),(.133,.439),(.228,.589),(.347,.9)],
        [(.265,.003),(.31,.188),(.283,.437),(.331,.605),(.446,.771)],
        [(.446,-.127),(.475,.066),(.52,.26),(.576,.38),(.687,.678)],
        [(.673,-.247),(.673,.03),(.643,.245),(.72,.402),(.804,.546)],
        [(-.814,.209),(-.66,.168),(-.492,.209),(-.152,.26),(.103,.246),(.31,.188),(.527,.174),(.81,.103),(.97,.132)],
        [(-.751,.582),(-.543,.557),(-.249,.581),(-.129,.575),(.228,.589),(.387,.637),(.649,.683)],
        [(-.523,.761),(-.368,.735),(-.092,.765),(.125,.742),(.316,.819),(.52,.815)],
        [(-.66,-.17),(-.6,-.11),(-.374,-.068),(-.1,-.087),(.047,-.063)],
        [(-.526,.061),(-.52,-.214),(-.492,-.252)],
        [(-.353,.052),(-.385,-.081),(-.369,-.292)],
        [(-.197,.054),(-.206,-.174),(-.249,-.308)],
        [(-.72,-.468),(-.586,-.57),(-.386,-.615),(-.265,-.581),(-.057,-.614),(.266,-.586),(.511,-.553)],
        [(-.451,-.504),(-.386,-.615),(-.387,-.781),(-.393,-.875)],
        [(-.187,-.524),(-.218,-.685),(-.203,-.875),(-.145,-.967)],
        [(.087,-.538),(.046,-.664),(-.047,-.826),(-.104,-.961)],
        [(.244,-.261),(.286,-.379),(.261,-.607),(.291,-.934)],
        [(.749,-.248),(.807,-.32),(.896,-.377)]]
    for line in lines:
        for a,b in zip(line,line[1:]):
            g.cyl(p(*a,.094),p(*b,.094),.008,cut,4)

    # Flush metal discs: major campuses in brass, other cultural points in steel.
    for i,(x,y) in enumerate([(-.276,.55),(.064,-.344),(.403,-.688),(-.638,.25),
                              (-.535,.493),(-.412,.643),(-.439,.217),(-.24,.192),
                              (-.076,.119),(.041,.667),(.397,.233),(.534,.025),
                              (-.527,-.152),(-.334,-.213),(-.013,-.693),(.169,-.538)]):
        a,b,_=p(x,y,0)
        large=i<3; r=.359 if large else .135
        g.cyl((a,b,.088),(a,b,.102),r,cut,36)
        ink=light if large else satin
        _arc(g,(a,b),r*.94,r,.102,.11,ink,40)
        _arc(g,(a,b),r*.754,r*.79,.102,.109,gold if large else satin,32)
        if large:
            for j in range(16):
                t=j*tau/16
                g.cyl((a+.31*cos(t),b+.31*sin(t),.101),(a+.31*cos(t),b+.31*sin(t),.111),
                      .009,gold,6)
        # Abstract elevations only, no invented labels.
        for j in range(-2,3):
            d=.53 if i!=2 else .44+.11*cos(j*2)
            g.box((a+j*r*.207,b-r*.034,.108),(r*.065,r*d,.012),ink)
        for dy,w in ((-.325,1.11),(.21,1.1),(.28,.87),(.35,.67)):
            g.box((a,b+r*dy,.113),(r*w,r*.061,.01),ink)


def build(g):
    rnd=Random(892)
    grass=g.mat('知新园 · grass','#779345')
    water=g.mat('知新园 · water','#445c68',.118,.22)
    ash=g.mat('知新园 · 灰色花岗砖','#a2a39e')
    pale=g.mat('知新园 · 浅灰花岗砖','#cccac0')
    dark=g.mat('知新园 · 黑麻石','#535655',.53)
    base=g.mat('知新园 · 水池底','#17212a',.4)
    stone=[g.mat('知新园 · 铺石'+str(i),c) for i,c in enumerate(('#bab9b2','#bfbeb8','#c5c4c0','#c9c7bf'))]
    # Infill up to the gate forecourt at y=-31. Keep the road roundabout open.
    g.box((0,-64.5,-.014),(55,67,.074),grass)
    for i in range(100):
        a=pi+i*pi/100
        b=a+pi/100
        g.face([(0,CY,.023),(27.5*cos(a),CY+24.9*sin(a),.023),
                (27.5*cos(b),CY+24.9*sin(b),.023)],grass)
    # Rectangular graduation-photo apron, bordered in contrasting granite.
    g.box((0,-37,.034),(15.9,12,.028),dark)
    for i in range(18):
        for j in range(20):
            x=(i-8.5)*.88
            y=-31.3-j*.6
            g.box((x,y,.049),(.873,.593,.012),pale if i in (0,17) or j==19 else rnd.choice(stone))
    for s in (-1,1):
        g.box((s*17.72,-32.35,.034),(19.59,2.7,.036),ash)
        g.box((s*19.5,-65.7,.036),(2.22,64.05,.034),ash)
        for x in (-1,1):
            g.box((s*19.5+1.076*x,-65.7,.046),(.114,64.05,.026),pale)
        for i in range(64):
            g.box((s*19.5,-34-i,.054),(2.04,.009,.005),dark)
        g.box((s*20.28,CY,.036),(14.46,2.22,.046),pale)
        g.box((s*27.18,-64.51,.044),(.63,67,.049),ash)

    # Central shallow pool. Both the map and the surrounding paving stand
    # proud of the water, so the relief survives close and low angles.
    origin=(0,CY)
    g.cyl((0,CY,.024),(0,CY,.027),9.63,base,160)
    g.face([(9.62*cos(tau*i/160),CY+9.62*sin(tau*i/160),.042) for i in range(160)],water)
    _map(g)
    for r0,r1,z0,z1,m in [(9.55,9.82,.028,.158,pale),(9.82,10.17,.029,.159,ash),
                          (10.17,10.39,.025,.16,pale),(10.39,12.79,.025,.161,ash),
                          (12.79,13.51,.024,.162,pale),(18.39,20.61,.024,.062,ash),
                          (18.39,18.49,.062,.072,pale),(20.51,20.61,.062,.072,pale)]:
        _arc(g,origin,r0,r1,z0,z1,m,160)
    # Radial joints mark actual slab sizes around each ring.
    for lo,hi,n,z in [(9.56,10.37,64,.162),(10.4,13.49,96,.164),(18.41,20.59,128,.074)]:
        for i in range(n):
            t=i*tau/n
            g.box(((lo+hi)*cos(t)*.5,CY+(lo+hi)*sin(t)*.5,z),
                  (hi-lo,.012,.003),dark,rot=(0,0,t))
    # The rear half of the rim rises into two curved granite seats.
    for start,end in ((22,82),(98,158)):
        for r0,r1,z0,z1,m in ((11.35,11.94,.16,.325,ash),
                              (11.94,12.65,.16,.476,ash),(12.,12.68,.476,.527,pale)):
            _arc(g,origin,r0,r1,z0,z1,m,32,radians(start),radians(end))
    for s in (-1,1):
        for j in range(3):
            g.box((s*(13.765+j*.516),CY,.084-j*.018),(.51,2.23,.166-j*.031),pale)

    # Light, split-faced landscape stones sitting informally on the ring.
    sandstone=[g.mat('知新园 · 景石'+str(i),c) for i,c in enumerate(('#c7b599','#ebd6b6','#e2caa9','#d7c3a8'))]
    for angle,r,a,b,h in [(14,11.7,1.29,.86,1.22),(52,13.91,1.05,.69,.65),
                          (166,11.61,1.47,.75,1.02),(124,13.93,1.,.73,.57),
                          (199,14.32,1.28,.91,.71),(349,14.63,1.29,.8,.76)]:
        t=radians(angle); x=r*cos(t); y=CY+r*sin(t)
        pts=[]
        for i in range(9):
            u=i*tau/9
            dx=a*cos(u)*rnd.uniform(.81,1.14); dy=b*sin(u)*rnd.uniform(.87,1.05)
            pts.append((dx*cos(t)-dy*sin(t),dx*sin(t)+dy*cos(t)))
        rings=[]
        for k,(scale,up) in enumerate(((.84,.005),(1.,.36),(.66,.79),(.37,1))):
            row=[]
            for dx,dy in pts:
                row.append((x+dx*scale+.08*k,y+dy*scale+.063*k,
                            up*h+rnd.uniform(-.052,.058)))
            if rings:
                for i in range(9):
                    g.face([rings[-1][i-1],rings[-1][i],row[i],row[i-1]],rnd.choice(sandstone))
            rings.append(row)
        g.face(rings[-1],sandstone[1])

    stake=g.mat('知新园 · 木支撑','#80613e')
    metal=g.mat('知新园 · 地灯外壳','#373c39',.43,.46)
    warm=g.mat('知新园 · 地灯罩','#f4daa6',.34,.23,.10)
    for s in (-1,1):
        # Two parallel rows of young trees with tripod supports, leaving
        # the central lawn visually open from the water to the title stone.
        for row,x in enumerate((14.12,24.39)):
            for j in range(7 if row==0 else 9):
                y=-38.4-j*7.34
                xx=x*s+rnd.uniform(-.27,.27)
                g.tree(xx,y,.024,rnd.uniform(6.1,8.52),'flower' if (j+row)%5==1 else 'tree')
                for k in range(3):
                    t=k*tau/3+.18
                    g.cyl((xx+1.18*cos(t),y+1.18*sin(t),.023),
                          (xx+.09*cos(t),y+.09*sin(t),2.16),.044,stake,7)
                g.cyl((xx,y,2.08),(xx,y,2.17),.202,metal,9)
                x0=xx-s*.69
                g.cyl((x0,y,.023),(x0,y,.1),.109,metal,10)
                g.cyl((x0,y,.1),(x0,y,.109),.081,warm,10)
