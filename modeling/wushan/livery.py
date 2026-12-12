from math import cos, sin, pi, tau, sqrt
from mathutils import Vector
import numpy as np

def finish(g,full):
    green=g.mat('头盔饰边','#039C8B',.47)
    shell=g.mat('随车头盔 · 浅灰','#b6c0be',.29,.077)
    rim=g.mat('头盔 · 减震衬垫','#223131')
    x0=.564;y0=-.006;z0=.827
    def pt(t,a,r=1):
        return (x0+r*.104*sin(t)*cos(a),y0+r*.122*sin(t)*sin(a),z0+r*.126*cos(t))
    N=26 if full else 14;H=11 if full else 6
    v=[pt(0,0)];f=[]
    for j in range(1,H+1):
        for i in range(N):
            a=tau*i/N
            v.append(pt(j*1.937/H,a))
            k=1+(j-1)*N+i;l=1+(j-1)*N+(i+1)%N
            f.append((0,k,l) if j==1 else (k-N,k,l,l-N))
    g.mesh(v,f,shell)
    for i in range(N):
        a=tau*i/N;b=tau*(i+1)/N
        g.face([pt(1.932,a,1.008),pt(1.961,a,.982),pt(1.961,b,.982),pt(1.932,b,1.008)],rim)
        if full and i in (3,9,16,22):
            for j in range(5):
                t=.29+j*.13
                g.face([pt(t,a,1.018),pt(t+.13,a,1.018),pt(t+.13,b,1.018),pt(t,b,1.018)],rim)
    for j in range(20):
        a=pi*(j-10)/24;b=a+pi/24
        g.face([pt(1.51,a,.995),pt(1.55,a,1+.133*cos(a)),pt(1.55,b,1+.133*cos(b)),pt(1.51,b,.995)],green)
    if full:
        for s in (-1,1):
            g.cyl((.561,s*.106,.884),(.561,s*.115,.884),.012,rim,12)
        def cable(t):return (.476-.038*t,-.072-.051*t-.011*sin(tau*t),.847+.123*sin(pi*t)-.087*t)
        for i in range(17):g.cyl(cable(i/17),cable((i+1)/17),.0046,rim,5)

# Angles in degrees. Bikes sit within the painted parking bands on the pavement.
parking=[
 (12.41,54.66,202,True),(12.68,55.61,190,True),(12.55,56.54,184,True),(12.49,57.53,177,True),
 (12.54,22.33,172,False),(12.46,23.36,187,False),(12.53,24.26,189,False),
 (-12.41,54.75,-8,False),(-12.57,55.72,5,False),(-12.5,56.61,7,False),
 (12.49,95.44,186,False),(12.54,96.41,180,False),(-12.53,127.8,5,False),(-12.47,128.77,-4,False)
]
def install(G,bpy,data,collection):
    import qingju
    co=collection('林荫路 · 电单车')
    meshes={};bikes=[]
    for quality in (True,False):
        g=G();qingju.bike(g,quality);finish(g,quality)
        name='电单车 · '+('近景' if quality else '远景')
        me=g.flush(name,isTree=True)
        meshes[quality]=(me,data.pop(name))
    for i,(x,y,angle,hd) in enumerate(parking):
        me,geo=meshes[hd];a=angle*pi/180
        ob=bpy.data.objects.new('单车 · %02d'%(i+1),me);co.objects.link(ob)
        ob.location=(x,y,.114);ob.rotation_euler.z=a
        p=geo.copy()
        p[:,0]=x+cos(a)*geo[:,0]-sin(a)*geo[:,1];p[:,1]=y+sin(a)*geo[:,0]+cos(a)*geo[:,1];p[:,2]+=.114
        bikes.append(p)
    data['林荫道']=np.concatenate([data['林荫道']]+bikes)
