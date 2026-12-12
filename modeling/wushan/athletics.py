"""Outdoor sports grounds. West gym and lot: OSM 409365426 and 365982012.
SCUT School of Physical Education: https://www2.scut.edu.cn/spe/shfw/list.htm
Building levels, open ground floor and courts follow the school description.
Colours, roof geometry, trackside equipment and planting are interpretations.
"""
from math import sin,cos,pi,hypot
from random import Random

def build(g):
    r=Random(2006)
    def M(n,c):return g.mat('田径场 · '+n,c)
    cream=M('水刷石','#e0d9c7'); stone=M('台阶','#b8b2a6'); line=M('界线','#efece0')
    frame=M('檐口','#849a9b'); zinc=M('金属屋盖','#b3c1bf'); blue=M('玻璃','#37545d')
    turf=M('条纹草皮','#426c45'); pillar=M('灯架','#6b7269'); mesh=M('护网','#327261')
    tar=M('停车位','#707474');red=M('地胶','#b56549');stand=M('座椅','#468a94')
    for x,y,ang in [(-719,210,.55),(136,-139,-.165),(-631,1945,.435)]:
        def pos(u,v,z):return x+u*cos(ang)-v*sin(ang),y+u*sin(ang)+v*cos(ang),z
        def b(u,v,z,w,d,h,m,t=0):g.box(pos(u,v,z),(w,d,h),m,rot=(0,t,ang))
        def rod(A,B,rad,m,n=5):g.cyl(pos(*A),pos(*B),rad,m,n)
        def tree(u,v,h):g.tree(*pos(u,v,-.045),h=h)
        # All markings from layout.py remain on top of these inset mowing bands.
        for j in range(0,14,2):
            mid=-45.5+7*j
            g.face([pos(u,mid+v,.019) for u,v in ((-31.5,-3.5),(31.5,-3.5),(31.5,3.5),(-31.5,3.5))],turf)
        for s in (-1,1):
            for t in (-1,1):
                for j in range(5):
                    b(t*40.8,s*(41.6-j*1.1),.023,10.9 if not j else 1.6,.12,.015,line)
                rod((s*31.5,t*49,.016),(s*31.5,t*49,1.6),.035,line)
                g.face([pos(s*31.5,t*49,1.6),pos(s*31.5,t*49,1.16),pos(s*31.5+.48,t*49.05,1.36)],red)
                b(t*9.16,s*46.23,.051,.18,5.54,.012,line)
            b(0,s*43.48,.051,18.32,.18,.012,line)
            # Nets taper back from existing goal posts.
            for k in range(25):
                u=k*7.34/24-3.67
                rod((u,s*49,2.43),(u,s*50.3,2.24),.013,line,4)
                rod((u,s*50.3,2.24),(u,s*50.86,.07),.013,line,4)
            for j in range(9):
                a=j/8
                rod((-3.67,s*(50.3+.56*a),2.24-2.17*a),(3.67,s*(50.3+.56*a),2.24-2.17*a),.024,line,4)
            # Trackside apron and low guard rails.
            b(s*48.31,0,-.027,3.42,84,.046,stone)
            for i in range(36):
                a=i*pi/36;d=(i+1)*pi/36
                g.face([pos(w*cos(t),s*(42+w*sin(t)),-.008) for t,w in [(a,46.52),(a,50),(d,50),(d,46.52)]],stone)
                rod((49.54*cos(a),s*(42+49.54*sin(a)),1.14),(49.54*cos(d),s*(42+49.54*sin(d)),1.14),.069,mesh)
                if not i%2:rod((49.54*cos(a),s*(42+49.54*sin(a)),0),(49.54*cos(a),s*(42+49.54*sin(a)),1.14),.057,mesh)
            # LED towers.
            for v in (-39,39):
                u=s*48.7
                b(u,v,.48,.95,.95,.99,stone)
                g.cyl(pos(u,v,.7),pos(u,v,19.9),.23,pillar,9,.127)
                for k in range(3):
                    b(u,v,19.5+.55*k,.19,3.8,.14,pillar)
                    for j in range(6):b(u-s*.2,v+.61*(j-2.5),19.6+.55*k,.2,.54,.45,cream,s*.42)
        if x==-719:
            # ~41 × 127 m local OSM rectangle. Lower arcade opens onto six courts.
            b(-72.6,11.4,.01,39.8,126.7,.10,stone)
            for j in range(6):
                b(-72.5,-41+j*20.5,.08,28,15,.032,stand)
            for s in (-1,1):
                for j in range(17):b(-72.6+17.7*s,-48+j*7.4,3.48,.92,.92,7.0,cream)
            b(-72.6,11.4,14.49,36.8,120,15.2,cream)
            for z in (7.1,10.7,14.3,17.9,21.9):
                b(-72.6,11.4,z,38.4,121.6,.39,stone)
            for s in (-1,1):
                for j in range(15):
                    v=-44.58+j*8.0
                    b(-72.6+s*18.98,v,14.1,.81,.70,15.04,cream)
                    for k in range(4):
                        z=8.95+k*3.62
                        b(-72.6+s*18.49,v+2.12,z,.18,6.7,2.24,blue)
                        b(-72.6+s*18.61,v+2.12,z+.54,.18,6.7,.13,frame)
                for k in range(4):b(-72.6,11.4+s*60.1,8.95+k*3.62,30.3,.29,2.23,blue)
                b(-72.6+s*9.65,11.4,23.8,19.76,122.1,.53,zinc,s*.152)
                for k in range(21):b(-72.6+s*9.66,-48.5+6*k,24.11,19.59,.15,.14,frame,s*.152)
                for j in (-31.4,11.4,54.2):
                    b(-72.6+s*19.13,j,12.1,2.5,6.3,24.17,cream)
                    b(-72.6+s*20.42,j,12.2,.25,3.8,21.2,blue)
            # Tree-lined lot opposite the gym.
            b(61.7,-11.6,-.02,16,48,.045,tar)
            for u in (56.6,66.8):
                for j in range(17):b(u,2.8*j-34,.015,5.6,.14,.017,line)
            for j in range(10):tree(-56-j%5*7.5,79+j//5*7,r.uniform(8,14))
        else:
            n=9 if x==136 else 4
            for j in range(n):
                h=(j+1)*.38
                b(-50.5-j*.86,0,h*.5,.89,58,h,stone)
                for v in (-21,-7,7,21):b(-50.47-j*.86,v,h+.1,.54,12,.19,stand if j%3 else frame)
            if x==136:
                for j in range(8):b(-58.1,-28+8*j,5.78,.34,.40,5.2,pillar)
                b(-54.4,0,8.28,10.3,58,.32,zinc,-.087)
        for s in (-1,1):
            for i in range(12):
                u=52.4 if s==1 else -65.2
                if x==-719 and s==-1:continue
                if x==-631 and s==-1 and i<3:continue
                if x==-719 and i>9:continue
                tree(u+r.uniform(-.73,.73),-42+i*7.3,r.uniform(8,14))
            for j in range(10):
                a=(j+.4)*pi/10
                u=56.8*cos(a)
                if s<0 and x in (-719,-631) and u<13:continue
                if x==-719 and (u>50 or abs(u)<18 or (s>0 and u<-50)):continue
                tree(u,s*(42+54.1*sin(a)),r.uniform(7.4,15.2))
