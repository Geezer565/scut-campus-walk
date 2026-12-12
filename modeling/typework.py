"""Build the inscription meshes from local outlines. See SOURCES.md for rights and credits."""
import json, os
from functools import lru_cache
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from mapbox_earcut import triangulate_float64 as earcut
root=Path(__file__).resolve().parent
marks=json.loads((root/'inscriptions.json').read_text('utf8'))

def simplify(p,eps):
    if len(p)<=2:return p
    a=p[0];v=p[-1]-a
    dist=np.abs((p[:,0]-a[0])*v[1]-(p[:,1]-a[1])*v[0])
    k=int(dist.argmax())
    if dist[k] <= eps*np.hypot(v[0],v[1]):return p[[0,-1]]
    return np.concatenate((simplify(p[:k+1],eps)[:-1],simplify(p[k:],eps)))

def trace(mask,eps=.7,cutoff=4):
    # Follow the 50% crossings rather than the pixel corners.
    v=np.pad(np.asarray(mask,dtype=float),1)
    s=v>=127.5
    bits=s[:-1,:-1]*1+s[:-1,1:]*2+s[1:,1:]*4+s[1:,:-1]*8
    Y,X=np.where((bits!=0)&(bits!=15))
    adj={};loc={}
    for r,c in zip(Y.tolist(),X.tolist()):
        a,b,d,e=v[r,c],v[r,c+1],v[r+1,c+1],v[r+1,c]
        edges=[]
        for x,y,i,j,l,h in ((c,r,1,0,a,b),(c+1,r,0,1,b,d),(c,r+1,1,0,e,d),(c,r,0,1,a,e)):
            if (l>=127.5)==(h>=127.5):continue
            k=(x,y,i)
            edges.append(k)
            if k not in loc:
                t=(127.5-l)/(h-l)
                loc[k]=(x+i*t,-(y+j*t))
        if len(edges)==4 and bits[r,c]==5:edges=edges[1:]+edges[:1]
        for j in range(0,len(edges),2):
            k,l=edges[j:j+2]
            adj.setdefault(k,[]).append(l);adj.setdefault(l,[]).append(k)
    loops=[]
    while adj:
        k=next(iter(adj));q=[]
        while k in adj:
            q.append(loc[k])
            a,b=adj.pop(k);k=a if a in adj else b
        if len(q)<5:continue
        p=np.array(q+[q[0]])
        i=np.sum((p-p[0])**2,axis=1).argmax()
        p=np.concatenate((simplify(p[:i+1],eps)[:-1],simplify(p[i:],eps)[:-1]))
        if len(p)<3:continue
        x,y=p.T
        area=(x@np.roll(y,-1)-y@np.roll(x,-1))/2
        if abs(area)>cutoff:loops.append((p,area))
    loops.sort(key=lambda q:-abs(q[1]))
    def contains(loop,pt):
        x,y=pt;xs,ys=loop.T
        tx,ty=np.roll(xs,1),np.roll(ys,1)
        k=(ys>y)!=(ty>y)
        return np.count_nonzero(x<xs[k]+(y-ys[k])*(tx[k]-xs[k])/(ty[k]-ys[k]))%2
    bounds=[(p.min(0),p.max(0)) for p,_ in loops];levels=[];groups={}
    for i,(p,a) in enumerate(loops):
        parent=None
        for j in reversed(range(i)):
            lo,hi=bounds[j]
            if lo[0]<=p[0,0]<=hi[0] and lo[1]<=p[0,1]<=hi[1] and contains(loops[j][0],p[0]):
                parent=j;break
        depth=levels[parent]+1 if parent!=None else 0
        levels.append(depth)
        if (a<0)!=(depth%2==1):p=p[::-1]
        if depth%2==0:groups[i]=[p]
        else:groups[parent].append(p)
    assert groups
    return list(groups.values())

@lru_cache(128)
def outline(s,style):
    if style in ('name','badge','motto'):
        return [[np.asarray(p,dtype=float) for p in group] for group in marks[s]]
    latin=style in ('latin','sans')
    serif=style in ('serif','kai','xing')
    path=os.environ.get('SCUT_SERIF' if serif else 'SCUT_FONT',
                        'C:/Windows/Fonts/Noto'+('Serif' if serif else 'Sans')+'SC-VF.ttf')
    ft=ImageFont.truetype(path,240)
    weight={'bold':685,'medium':570,'heavy':760,'latin':710,'sans':590,'serif':640,'kai':690}.get(style,620)
    ft.set_variation_by_axes([weight])
    l,t,r,b=ft.getbbox(s)
    a=Image.new('L',(r-l+40,b-t+40))
    ImageDraw.Draw(a).text((20-l,20-t),s,fill=255,font=ft)
    groups=trace(a,.64 if latin else .71,4)
    allpts=np.vstack([p for group in groups for p in group])
    center=(allpts.max(0)+allpts.min(0))/2
    w,h=np.ptp(allpts,axis=0)
    scale=.83/(ft.getbbox('H')[3]-ft.getbbox('H')[1]) if latin else (len(s)-.08)/w
    return [[(q-center)*scale for q in ring] for ring in groups]

def width(body,size,style):
    return float(np.ptp(np.vstack([r for group in outline(body,style) for r in group])[:,0]))*size

def text(g,body,center,size,mat,depth=.02,font=None,style=None):
    style=style or ('name' if body=='华南理工大学' else 'latin' if body.isascii() else 'bold')
    if style=='motto' and len(body)>1:
        for j,c in enumerate(body):
            if c!=' ':text(g,c,(center[0]+(j-(len(body)-1)/2)*size,*center[1:]),size*.92,mat,depth,style='motto')
        return
    groups=outline(body,style)
    x,y,z=center
    for rings in groups:
        points=np.concatenate(rings)
        ends=np.cumsum([len(q) for q in rings],dtype=np.uint32)
        tris=earcut(points,ends).reshape(-1,3).astype(int)
        n=len(points)
        v=[(x+float(dx)*size,y-d,z+float(dz)*size) for d in [depth,-min(.0005,depth*.1)] for dx,dz in points]
        faces=tris.tolist()+(tris[:,::-1]+n).tolist()
        start=0
        for end in ends.tolist():
            for a in range(start,end):
                b=a+1 if a+1<end else start
                faces.append((a,n+a,n+b,b))
            start=end
        g.mesh(v,faces,mat)


def tablet(g,sy,title,seal):
    # Local x,z coordinates as seen on the reverse of the stone.
    data=json.loads((root/'wushan/tablet.json').read_text('utf8'))
    for mat,part in zip((title,seal),data['parts']):
        for pts,faces in part:
            g.mesh([(x,sy+.709,z) for x,z in pts],faces,mat)

CLOSEUPS={
'wushan':[
 ('南门校名石',(0,-43.2,1.52),(-.1,-33.7,1.31),43),
 ('南门侧望',(5.4,-41.38,1.32),(.19,-33.48,1.45),33),
 ('南門廣場變遷記',(0,-25.12,1.37),(0,-32.29,1.11),44),
 ('林荫道导向牌',(9.19,64.33,2.09),(8.81,67.71,2.44),56),
 ('博學慎思',(-16.25,248,2.08),(-16.5,270.6,1.61),49),
 ('明辨篤行',(21.95,248,2.15),(22.5,270.6,1.61),49),
 ('师生服务中心',(-5.07,280.82,2.95),(-5.17,286.5,3.38),57),
 ('十二号楼',(-220,269.13,19.81),(-221.7,280.78,22.58),63),
 ('校训石',(2.55,573.2,2.05),(2.50,583.7,1.72),42),
 ('励吾楼门楣',(5.47,661.4,4.17),(5,672.91,5.13),50)],
'town':[
 ('校名石',(-28.91,-207.97,2.73),(-29,-194.29,2.06),47),
 ('校名石侧面',(-21.2,-206.15,2.07),(-29,-194.29,2.03),43),
 ('正南门导向牌',(6.8,-185.8,2.2),(6.2,-180.41,2.52),51),
 ('圖書館',(-53,241,25.69),(-57,272.91,27.49),48),
 ('學術大講堂',(157,137.5,10.28),(157.65,150.7,12.4),37),
 ('教学楼 A1',(131.46,295.41,9.5),(124.98,305.915,9.9),56),
 ('体育馆',(97,412,12.3),(95,439.81,12.77),55)],
'gzic':[
 ('中英文校名墙',(-28.8,-32,2.41),(-29,-6.28,1.7),36),
 ('校名墙侧望',(-41.3,-26.5,1.95),(-31,-6.28,1.75),32),
 ('校徽',(-38.80,-9.65,1.87),(-38.88,-6.29,1.8),55),
 ('英文校名',(-22.33,-18.19,1.9),(-22.28,-6.295,1.82),49),
 ('校门导向牌',(7,2.23,2.07),(6.2,7.59,2.47),49),
 ('图书馆蓝牌',(10.83,260.67,7.32),(11.55,265.19,7.05),32),
 ('双创中心',(-17.42,538.45,2.57),(-18,545.209,2.67),49)]}
credit="""云游华园 · 题字参考。位置、比例与颜色按照片估计。
华南理工大学校名、校徽、校训原稿 https://www.scut.edu.cn/new/9017/list.htm
学校标识与相关商标归各自权利人所有。学校标识不在项目开源许可范围内。本项目为非官方作品。
南门石碑背面铭文取自 Liuxingy《华南理工大学五山校区南门石碑后文字》2025-01-30，
将实拍校正视角、分离印色并提取轮廓。该处改编沿用 CC BY-SA 4.0。
https://commons.wikimedia.org/wiki/File:华南理工大学五山校区南门石碑后文字.jpg
https://creativecommons.org/licenses/by-sa/4.0/
校训石照片 Tim Wu https://commons.wikimedia.org/wiki/File:SCUT_New_Motto_Stone.jpg
大学城图书馆 https://www.scut.edu.cn/en/741/list.htm
大学城校门 https://xyh.univs.cn/a/xyh_xyh_hnlgdxxszx/240305/1879908.shtml
广州国际校区 https://huacheng.gz-cmc.com/pages/2024/06/14/SF12130067bbfd19e1148b4704b38fba.html"""
def cameras(key,bpy,collection,Vector):
    co=collection('题字近景 · '+str(len(CLOSEUPS[key]))+' 个机位')
    for name,eye,focus,lens in CLOSEUPS[key]:
        cd=bpy.data.cameras.new(name);cam=bpy.data.objects.new('题字 · '+name,cd);co.objects.link(cam)
        cam.location=eye
        cam.rotation_euler=(Vector(focus)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
        cd.lens=lens;cd.clip_end=6500
    bpy.data.texts.new('题字参考与署名').write(credit)
