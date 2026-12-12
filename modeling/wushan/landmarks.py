from math import *
from random import Random

def build(g):
    b=g.box; c=g.cyl; m=g.mat
    stone=m("钟楼 · 洗石子","#e5dcca")
    grey=m("麻石 · 勾缝","#9d998c")
    tile=m("人文馆 · 暖色面砖","#c38e65")
    rim=m("钟楼 · 铸铜","#846339",.34,.75)
    brass=m("拉丝铜","#cea568",.28,.55)
    glass=m("门廊青玻璃","#214351",.2,.51)
    metal=m("铝合金 · 遮阳","#c4cbc4",.4,.63)
    deep=m("铜绿 · 百叶窗","#243b3b",.6,.26)
    disk=m("钟面 · 瓷白","#fdf6df",.38,.1,.14)
    rail=m("金属栏杆","#465853",.44,.49)
    dark=m("门檐 · 藏青","#192926")
    # Column flutes, dials, recessed vents and louvers of the lakeside tower.
    for s in (-1,1):
        def T(u,a,z):return (-259+s*a,521+s*u,z)
        for k in (-1,1):
            b(T(k*2.38,2.33,15.31),(.23,.72,30.48),stone)
            b(T(k*1.93,2.32,16.4),(.14,.16,27.8),tile)
            b(T(k*1.9,1.57,33.4),(.27,.31,3.47),stone)
            b(T(k*2.94,0,17.19),(3.7,.14,25.86),tile)
            b(T(k*2.99,0,17.19),(.16,.18,25.86),grey)
        b(T(0,2.31,13.7),(.08,.86,22.14),tile)
        for u in (-.48,.48):b(T(u,2.36,13.7),(.15,.12,22.27),stone)
        for z in (3.2,24.8,30.13):b(T(0,2.29,z),(.54,5.57,.18),grey)
        for r,a,h,ma in [(1.846,2.32,.21,rim),(1.726,2.53,.062,brass),(1.64,2.591,.048,disk),(.183,2.64,.147,rim)]:
            c(T(0,a,27.56),T(0,a+h,27.56),r,ma,56)
        def dial(r,t,a):return T(sin(t)*r,a,27.56+cos(t)*r)
        for i in range(60):
            t=tau*i/60
            c(dial(1.275 if i%5==0 else 1.46,t,2.65),dial(1.55,t,2.65),.044 if i%5==0 else .014,dark,6)
        for t,r,a,w in [(7.7*tau/12,.925,2.684,.072),(.7*tau,1.248,2.713,.052)]:
            c(dial(-.2,t,a),dial(r,t,a),w,dark,7,.032)
        b(T(0,1.7,33.48),(.081,2.82,2.13),deep)
        for i in range(8):b(T(0,1.74,32.51+i*.267),(.22,2.89,.075),metal,rot=(0,.32*s,0))
    b((-259,521,35.041),(4.33,4.93,.29),stone)
    b((-259,521,35.24),(3.92,4.54,.124),rim)
    c((-259,521,35.25),(-259,521,39.22),.091,metal,12,.019)
    for j in range(9):
        y=500+5.55*j
        for z in (.36,10.61):
            b((-265.5,y,z),(1.67,.68,.33),grey)
        for h in (5.5,5.75,10.45):b((-265.5,y,h),(1.43,.52,.12),stone)
    for i in range(4):b((-265.97+.32*i,522.2,.12),(.12,44.4,.23),grey)
    for z in (5.61,10.7):
        b((-265.5,522.2,z),(1.6,45.1,.23),stone)
        for j in range(4):b((-265.91+.27*j,522.2,z+.22),(.081,44.91,.21),tile)
    # The entry to the science building. Concrete risers with water breaks.
    b((5,675.16,.76),(28,5.73,1.44),grey)
    for j in range(12):b((5,667.391+j*.42,.113+j*.126),(27.97,.073,.057),stone)
    for x in (-8.64,-1.98,11.98,18.64):
        for y in (667.7,669.38,671.06,672.74):
            z=.14+(y-667.6)*.3
            c((x,y,z-.19),(x,y,z+.93),.041,rail,8)
        for z in (.51,1.04):c((x,667.5,z),(x,673,z+1.65),.04,metal,9)
    from waterfront_v2 import liwu
    liwu(g)
    b((5,678.41,4.24),(20.88,.4,6.48),glass)
    for j in range(19):
        b((5+(j-9)*1.154,678.118,4.31),(.078,.19,5.65),metal)
    for z in (1.62,4.15,5.69,7.11):
        b((5,678.07,z),(20.91,.132,.09),metal)
    for j in range(6):
        x=5+(j-2.5)*3.5
        for k in (-1,1):b((x+k*.111,677.95,2.71),(.046,.085,.79),brass)
        b((x,674.96,5.35),(.77,.66,.1),disk)
    # Library entrance, rain covers and skylight mullions.
    for y0 in (53,90,127):
        for x in range(61,82,4):
            for j in range(-2,3):
                b((x,y0+j*1.45,23.925),(2.5,.096,.135),metal)
            b((x,y0,23.91),(.13,6.06,.145),metal)
    for i in range(13):
        y=80+i*1.68
        b((35.747,y,2.4),(.198,.082,3.88),rail)
        if i%2==0:b((30.684,y,2.46),(.19,.19,3.56),tile)
    for y in (76.7,83.2,96.8,103.3):
        for j in range(4):
            c((26.1+j,y,.23*j),(26.1+j,y,1+.23*j),.045,rail,8)
        c((26,y,.98),(29.98,y,1.891),.051,metal,8)
    for y in (76.18,103.81):
        b((32,y,1.44),(4.56,.32,2.87),stone)
    for j in range(6):
        b((30.196,90,4.34+j*.095),(.14,28.88,.056),metal)
