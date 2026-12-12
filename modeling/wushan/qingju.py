"""DiDi Qingju step-through e-bike. Local metres, +X front, +Y left.

Proportions adapted from https://www.red-dot.org/project/didi-bike-vm60-70122
and https://www.nedong.net/upload/images/ueditor/20250529/17484877877377852.jpg
Side lettering centre (-.322, +/-.129, .508), basket (.694, 0, .814).
"""
from math import cos, sin, tau, pi, hypot


def bike(g, detail=True):
    def paint(name, rgb, rough=.44, metal=0):
        return g.mat('青桔 · '+name, '#'+rgb, rough, metal)
    teal = paint('青绿烤漆','00b9ad',.28,.14)
    jade = paint('侧饰','00a79b',.33)
    white = paint('珍珠白','f4f4f1',.29,.11)
    gray = paint('内衬','636971')
    seat = paint('座垫','474a51',.64)
    rubber = paint('外胎','22262b',.73)
    dark = paint('消光黑','1c1e22',.49,.14)
    rim = paint('轮辋','31363c',.34,.53)
    steel = paint('拉丝铝','abb5bc',.27,.75)
    red = paint('尾灯','e33426',.23)
    amber = paint('反光片','ff8b16',.29)
    lens = paint('前灯','d8f4fa',.15,.25)
    box = g.box
    sides = (-1,1)
    def rod(a,b,r,m,n=9,r2=None):
        g.cyl(a,b,r,m,n if detail else min(n,8 if r>.048 else 5),r2)

    def loft(rings, mat, closed=False):
        # Ring order is counterclockwise as seen from the end of the sweep.
        n=len(rings[0])
        v=[p for row in rings for p in row]
        f=[]
        for j in range(len(rings) if closed else len(rings)-1):
            a=j*n
            b=(a+n)%len(v)
            for i in range(n):
                k=(i+1)%n
                f.append((a+i,a+k,b+k,b+i))
        if not closed:
            f.extend([tuple(reversed(range(n))),tuple(range(len(v)-n,len(v)))])
        g.mesh(v,f,mat)

    def shell(points, y, half, mat, bevel=0):
        # Side elevation extruded across the bike with an inset shoulder.
        if sum(x*b-z*a for (x,z),(a,b) in zip(points,points[1:]+points[:1]))>0:
            points=points[::-1]
        cx=sum(p[0] for p in points)/len(points)
        cz=sum(p[1] for p in points)/len(points)
        def row(d,k):
            return [(x+(cx-x)*k,y+d,z+(cz-z)*k) for x,z in points]
        rings=[row(-half,0),row(half,0)]
        if detail and bevel:
            rings=[row(-half,bevel),row(-half+.016,0),row(half-.016,0),row(half,bevel)]
        loft(rings,mat)

    def contour(rows, mat):
        # Radiused horizontal sections (centre x, half length, half width, z).
        def ring(x,a,b,z):
            r=min(.035,a*.6,b*.48)
            if not detail:
                return [(x+u*a,v*b,z) for u,v in ((1,-1),(1,1),(-1,1),(-1,-1))]
            return [(x+u*(a-r)+r*cos(t),v*(b-r)+r*sin(t),z)
                    for i,(u,v) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1)))
                    for t in ((i+j/3)*pi/2 for j in range(4))]
        loft([ring(*s) for s in rows],mat)

    # Both wheels use the same ground contact height. Profile = (lateral, radius).
    h=.248
    def revolve(x,profile,m,n,start=0,end=tau):
        closed=end-start==tau
        rings=[]
        for i in range(n if closed else n+1):
            t=start+(end-start)*i/n
            rings.append([(x+r*cos(t),y,h+r*sin(t)) for y,r in profile])
        loft(rings,m,closed)

    for x in (-.57,.57):
        front=x>0
        n=44 if detail else 16
        tire=[(-.029,.182),(-.040,.195),(-.043,.218),(-.036,.236),(-.022,.245),
              (0,h),(.022,.245),(.036,.236),(.043,.218),(.04,.195),(.029,.182)]
        revolve(x,tire if detail else [(-.035,.182),(-.038,.227),(0,h),(.038,.227),(.035,.182)],rubber,n)
        revolve(x,[(-.03,.194),(.03,.194),(.03,.173),(-.03,.173)],rim,n)
        if detail:
            for s in sides:
                revolve(x,[(s*.028,.191),(s*.033,.19),(s*.033,.186),(s*.028,.185)],gray,n)
                # Raised alternating shoulder tread, kept clear of the ground.
                for i in range(n):
                    t=(i+.5*s)*tau/n
                    p=[(x+r*cos(t+dt),s*y,h+r*sin(t+dt)) for dt,y,r in
                       ((-.039,.023,.2457),(.035,.023,.2457),(.065,.038,.235),(-.009,.038,.235))]
                    g.mesh(p,[(0,1,2,3) if s<0 else (3,2,1,0)],rim)
        for j in range(6):
            t=j*tau/6
            r=.057 if front else .116
            rod((x+r*cos(t),0,h+r*sin(t)),(x+.181*cos(t),0,h+.181*sin(t)),
                .009 if front else .014,rim,7,.012)
        r=.068 if front else .128
        rod((x,-.046,h),(x,.046,h),r,dark,24)
        for s in sides:
            rod((x,s*.042,h),(x,s*.059,h),r*.83,rim,16,r*.68)
            rod((x,s*.046,h),(x,s*.106,h),.014,steel,8)
            if detail:
                rod((x,s*.105,h),(x,s*.111,h),.017,rim,6)
                if not front:
                    for i in range(16):
                        t=i*tau/16
                        rod((x+.083*cos(t),s*.056,h+.083*sin(t)),
                            (x+.119*cos(t+.12),s*.046,h+.119*sin(t+.12)),.004,dark,4)
        guard=[(-.062,.249),(-.062,.269),(-.045,.281),(0,.285),(.045,.281),(.062,.269),
               (.062,.249),(.05,.256),(0,.268),(-.05,.256)]
        if not detail:guard=[(-.06,.255),(-.06,.279),(.06,.279),(.06,.255)]
        revolve(x,guard,teal,24 if detail else 9,*((.99,3.02) if front else (.46,3.15)))
        for s in sides:
            if front:
                rod((x,s*.077,h),(.507,s*.077,.414),.026,dark)
                rod((.507,s*.077,.41),(.448,s*.077,.557),.015,steel)
                rod((.458,s*.077,.531),(.44,s*.077,.577),.029,dark)
                rod((.534,s*.102,.331),(.513,s*.102,.385),.012,amber,8)
                rod((.507,s*.077,.415),(.55,s*.057,.49),.012,rim)
            else:
                rod((x,s*.081,h),(-.224,s*.081,.28),.025,rim)
                rod((-.55,s*.083,.26),(-.408,s*.083,.546),.017,dark)
                rod((-.536,s*.083,.295),(-.439,s*.083,.49),.024,rim)
                rod((-.62,s*.059,.267),(-.686,s*.059,.469),.018,teal)
                if detail:
                    # A continuous coil on the rear suspension.
                    def coil(t):
                        return (-.529+.084*t+.024*cos(t*tau*9),s*.083+.026*sin(t*tau*9),
                                .312+.171*t-.012*cos(t*tau*9))
                    for i in range(54):
                        rod(coil(i/54),coil((i+1)/54),.0046,dark,4)
                    rod((-.62,s*.07,.267),(-.62,s*.082,.267),.007,steel,6)
    rod((.443,-.083,.555),(.443,.083,.555),.033,dark)
    # Low step-through deck and protected crank drive.
    shell([(-.326,.341),(-.307,.302),(-.278,.263),(-.247,.244),(.251,.218),
           (.29,.223),(.305,.242),(.311,.301),(-.074,.322)],0,.128,teal,.055)
    contour([(.1,.21,.123,.297),(.1,.207,.122,.309)],gray)
    if detail:
        for j in range(-4,5):
            box((.114,j*.022,.311),(.335,.005,.004),seat)
        for s in sides:
            for x in (.141,.215):
                rod((x,s*.127,.267),(x,s*.132,.267),.008,dark,8)
                rod((x,s*.131,.267),(x,s*.133,.267),.004,steel,6)
        for z in (.211,.287):
            rod((-.57,-.102,z),(-.152,-.102,z+.039),.005,steel,5)
    rod((-.15,-.145,.294),(-.15,.145,.294),.021,dark)
    for s in sides:
        x=-.15-s*.086
        z=.294+s*.04
        rod((-.15,s*.145,.294),(x,s*.145,z),.014,rim,7)
        box((x,s*.189,z),(.074,.102,.021),dark)
        if detail:
            box((x+.037,s*.193,z),(.004,.062,.012),amber)
            for i in range(-2,3):box((x+i*.013,s*.189,z+.011),(.004,.089,.005),rubber)
        rod((-.108,s*.068,.249),(-.183,s*.113,.011),.012,dark,7)
        box((-.182,s*.114,.008),(.06,.031,.016),dark)
    rod((-.182,-.118,.026),(-.182,.118,.026),.009,rim,6)

    # Battery cover and the two flat white faces for the diagonal lettering.
    shell([(-.077,.312),(-.136,.44),(-.108,.518),(-.103,.635),(-.426,.678),
           (-.46,.649),(-.469,.536),(-.401,.462),(-.328,.328)],0,.12,gray,.067)
    side=[(-.093,.332),(-.259,.614),(-.28,.636),(-.311,.648),(-.437,.663),
          (-.455,.642),(-.465,.562),(-.46,.53),(-.355,.343)]
    for s in sides:
        shell(side,s*.121,.006,white)
        # Screen-print stripe taper at the top and halftone transition below.
        def print_face(pts,m):
            v=[(x,s*.1275,z) for x,z in pts]
            g.mesh(v,[(0,1,2,3) if s>0 else (3,2,1,0)],m)
        print_face([(-.167,.444),(-.219,.444),(-.329,.636),(-.277,.628)],jade)
        if detail:
            for j in range(11):
                z=.342+j*.00935
                a=.0016+.000245*j
                for i in range(6):
                    x=-.115-.00845*i-.58*(z-.342)
                    print_face([(x+a,z-a),(x-a,z-a),(x-a,z+a),(x+a,z+a)],jade)
        else:print_face([(-.111,.342),(-.16,.342),(-.219,.444),(-.167,.444)],teal)
    contour([(-.267,.156,.112,.642),(-.267,.158,.114,.683)],dark)
    contour([(-.267,.171,.122,.666),(-.267,.17,.131,.706),
             (-.274,.157,.126,.75),(-.284,.14,.115,.776),(-.295,.113,.095,.784)],seat)
    for s in sides:rod((-.411,s*.091,.666),(-.492,s*.083,.697),.009,dark,7)
    rod((-.492,-.086,.697),(-.492,.086,.697),.009,dark,7)
    box((-.464,0,.605),(.018,.144,.035),dark)
    box((-.475,0,.605),(.01,.131,.025),red)
    if detail:
        box((-.495,0,.566),(.078,.144,.01),rim)
        box((-.535,0,.56),(.017,.111,.016),rim)
        box((-.544,0,.535),(.008,.139,.069),jade)
        box((-.55,0,.535),(.005,.124,.053),white)
        box((-.776,0,.43),(.021,.055,.03),red)
        # Rear lock, brake arms and brake cable ferrules.
        rod((-.434,0,.54),(-.464,0,.49),.03,dark,10)
        for s in sides:
            rod((-.463,s*.062,.492),(-.465,s*.062,.361),.014,rim,8)
            rod((-.465,s*.062,.361),(-.465,s*.078,.361),.011,steel,6)
        rod((-.463,-.061,.492),(-.463,.061,.492),.024,dark,10)
        rod((-.465,-.062,.361),(-.465,.062,.361),.008,steel,6)
        for x in (-.57,.57):
            rod((x+.038,.064,.24),(x+.024,.064,.166),.009,steel,7,.006)
            rod((x+.024,.057,.166),(x+.024,.078,.166),.009,rim,6)
            rod((x+.024,.064,.166),(x-.061,.064,.209),.004,dark,5)
            anchor=(.532,.072,.347) if x>0 else (-.517,.077,.33)
            rod((x-.061,.064,.209),anchor,.003,dark,5)

    # Wraparound front cowl, recessed headlamp, luggage hook and steering neck.
    shell([(.223,.296),(.302,.297),(.431,.61),(.427,.679),(.29,.944),
           (.216,.922),(.294,.653),(.287,.561)],0,.116,gray,.054)
    shell([(.263,.305),(.311,.305),(.487,.671),(.31,.942),(.282,.929),(.27,.899),
           (.354,.648),(.35,.605)],0,.122,teal,.045)
    rod((.412,0,.613),(.486,0,.637),.064,rim,16,.049)
    rod((.484,0,.637),(.497,0,.641),.046,steel,16,.04)
    rod((.495,0,.641),(.501,0,.643),.038,lens,16,.031)
    rod((.25,0,.89),(.225,0,.959),.052,rim,12)
    if detail:
        rod((.263,0,.741),(.224,0,.73),.008,dark,7)
        rod((.224,0,.73),(.212,0,.762),.008,dark,7)
        for s in sides:
            for x,z in ((.325,.618),(.259,.362)):
                rod((x,s*.114,z),(x,s*.12,z),.006,dark,6)

    # Open basket, side slots, lipped top, solid sign at the front.
    contour([(.559,.118,.151,.732),(.559,.123,.157,.747)],teal)
    box((.684,0,.816),(.016,.321,.152),teal)
    box((.445,0,.813),(.024,.319,.143),teal)
    for s in sides:
        for x in (.469,.662):box((x,s*.159,.819),(.043,.017,.154),teal)
        for z in (.752,.792,.832,.873):box((.563,s*.159,z),(.236,.014,.025),teal)
        rod((.437,s*.16,.89),(.692,s*.16,.894),.009,teal,8)
    rod((.686,-.166,.894),(.686,.166,.894),.01,teal,8)
    for s in sides:
        rod((.372,s*.093,.789),(.448,s*.125,.751),.015,rim)
        rod((.338,s*.087,.85),(.442,s*.118,.851),.013,teal)
    if detail:
        for x in (.497,.543,.589,.635):box((x,0,.748),(.007,.259,.003),jade)
    # Instrument binnacle, rubber grips, brake levers and cables.
    contour([(.228,.059,.079,.935),(.216,.066,.116,.982),
             (.201,.08,.144,1.029),(.184,.061,.107,1.082)],white)
    contour([(.183,.055,.096,1.081),(.183,.048,.086,1.09)],dark)
    box((.182,0,1.09),(.072,.136,.005),rim)
    if detail:
        box((.185,-.025,1.094),(.045,.058,.004),dark)
        box((.182,.039,1.094),(.052,.052,.004),white)
        for i in range(4):box((.179,-.048+i*.01,1.097),(.011,.005,.002),teal)
    for s in sides:
        rod((.202,s*.09,1.033),(.191,s*.191,1.036),.019,rim)
        rod((.196,s*.152,1.036),(.19,s*.184,1.036),.033,dark,12)
        rod((.19,s*.184,1.036),(.172,s*.298,1.038),.022,gray,12)
        rod((.173,s*.294,1.038),(.17,s*.307,1.038),.021,dark,10,.015)
        rod((.202,s*.154,1.032),(.242,s*.192,1.011),.011,dark,6)
        rod((.242,s*.192,1.011),(.234,s*.275,1.016),.007,rim,6)
        if detail:
            for i in range(7):
                t=i/7
                x=.188-.016*t
                rod((x,s*(.193+t*.105),1.037),(x,s*(.197+t*.105),1.037),.0226,seat,10)
            for i in range(9):
                def cable(t):
                    return (.222+.077*sin(t*pi)+.015*t,s*(.157-.108*t),1.023-.068*t-.021*sin(t*pi))
                rod(cable(i/9),cable((i+1)/9),.003,dark,5)
