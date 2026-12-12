import sys, gzip, json, math, base64, io, os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
dest=Path('../../docs')
def export(src):
    meta={'world':[], 'trees':{}, 'pos':{}}
    buf=bytearray()
    def mesh(a):
        v=np.empty((len(a),16),'u1')
        v[:,:12]=a[:,:3].copy().view('u1')
        v[:,12:15]=(a[:,3:6]*255).round()
        v[:,15]=a[:,6]
        v[a[:,9]>.3,15]=12
        start=len(buf)//16
        buf.extend(v.tobytes())
        return [start,len(v)]
    for key in ['校园','一号楼','南门','林荫道']:
        t=src[key].reshape(-1,3,10)
        print(key,len(t),flush=True)
        x=t[:,:,:3]
        size=np.ptp(x,axis=1).max(1)
        # Keep a complete letter at one detail level, including its short strokes.
        u,v,w=x[:,0,:].T
        pins=[(0,198.55,5.4,2.01,2.01,5.1), (0,-33.7,1.44,3,.32,1), (0,-32.292,1.11,2.45,.01,.71), (2.5,583.7,1.9,3.61,.03,1.6),
              (8.8,67.71,2.4,.82,.02,.6), (5,672.9,5.1,3,.07,.5),(-221.7,280.77,22.58,1.7,.06,.56),
              (3,270.6,1.58,27,.7,1.2),(3,286.5,3.4,10,.14,.5)]
        for cx,cy,cz,r,d,h in pins:
            match=(abs(v-cy)<=d)&(abs(u-cx)<=r)&(abs(w-cz)<=h)
            size[match]=np.maximum(size[match],.30)
        tile=92 if key=='校园' else 24
        ix,iy=np.floor(x[:,:,:2].mean(1)/tile).astype(int).T
        group=np.where(size>tile*1.7,-1,ix*1000+iy+500000)
        order=np.lexsort((-size,group))
        cuts=np.where(np.diff(group[order]))[0]+1
        for idx in np.split(order,cuts):
            a=t[idx].reshape(-1,10)
            lo=a[:,:3].min(0);hi=a[:,:3].max(0)
            cnt=[int((size[idx]>=s).sum()*3) for s in [3,1,.28,.055,.014]]
            meta['world'].append([*mesh(a),*((hi+lo)/2).tolist(),float(np.linalg.norm(hi-lo)/2),*cnt])
    del t,x
    for key in ['grove02','grove12','grove22','palm00','palm01','palm02','bush00','bush01','bush02','flower00','flower01','flower02','tree00','tree01','tree02','tree10','tree11','tree12','tree20','tree21','tree22']:
        meta['trees'][key]=mesh(src[key])
    # Reduced crowns at the scale of a few pixels.
    for k in range(3):
        a=src[f'grove{k}2']
        pts=[]
        def ring(z,r,t):
            return [np.array([r*math.cos(j*math.pi/3+t),r*math.sin(j*math.pi/3+t),z+.45*math.sin(j*5+k)]) for j in range(6)]
        mid=ring(5.85,4.9,.1);top=ring(8.6,3.65,.5)
        for j in range(6):
            for m,tri in enumerate([([0,0,2.1],mid[j-1],mid[j]),(mid[j-1],mid[j],top[j]),(top[j-1],mid[j-1],top[j]),(top[j-1],top[j],[0,0,10.4])]):
                for p in tri:pts.append([*p,*a[60+(j*83+k*56+m*33)%540,3:]])
        meta['trees']['far'+str(k)]=mesh(np.array(pts,'f'))
    for key in src:
        if key.startswith('pos'):
            a=src[key];meta['pos'][key[3:]]=[len(buf),len(a)]
            buf.extend(a.tobytes())
    bnd=json.loads(Path('surroundings.json').read_text('utf8'))['campus']
    mask=Image.new('L',(1500,1600))
    for i,pts in enumerate(bnd):
        ImageDraw.Draw(mask).polygon([((x+1600)/2,(y+700)/2) for x,y in pts],fill=0 if i else 255)
    meta['mask']=len(buf)
    buf.extend(mask.filter(ImageFilter.GaussianBlur(1)).tobytes())
    data=buf
    buf=bytearray()
    for a in meta['world']:
        o,n,x,y,z,r=a[:6]
        n=a[8] if r<90 and (y>860 or x<-700 or x>240) else a[9] if r<90 and abs(x)>130 and abs(y-510)>120 else n
        chunk=bytearray(data[o*16:(o+n)*16])
        if abs(x)<r+8 and abs(y-3)<r+1:
            # Keep the visitor entrance open.
            pts=np.frombuffer(chunk,'<f4').reshape(-1,3,4)[:,:,:3]
            mask=((abs(pts[:,:,1]-2.98)<.19)&(abs(pts[:,:,0])<7.1)&(pts[:,:,2]<1.24)).all(1)
            pts[mask]=0
        a[0]=len(buf)//16;a[1]=n;a[6:]=[min(k,n) for k in a[6:]]
        buf.extend(chunk)
    for key,(off,n) in list(meta['trees'].items()):
        if not key.startswith('far') and key.endswith('0'):
            del meta['trees'][key];continue
        meta['trees'][key]=[len(buf)//16,n]
        buf.extend(data[off*16:(off+n)*16])
    start=min(off for off,n in meta['pos'].values())
    delta=start-len(buf)
    for a in meta['pos'].values():a[0]-=delta
    meta['mask']-=delta
    buf.extend(data[start:]);data=buf
    n=sum(a[1] for a in meta['world'])
    v=np.frombuffer(data,'<f4',count=n*4).reshape(-1,3,4)[:,:,:3]
    tag=np.frombuffer(data,'u1',count=n*16).reshape(-1,3,16)[:,0,15]
    # Slice walls relative to the hillside, leaving the rendered positions intact.
    import hill
    v=v.copy()
    x,y,z=v.transpose(2,0,1)
    select=(x>-385)&(x<-116)&(y>139)&(y<386)
    heights=np.array([[hill.height(i/2,j/2) for i in range(-770,-231)] for j in range(278,773)])
    z[select]-=heights[np.rint(y[select]*2).astype(int)-278,np.rint(x[select]*2).astype(int)+770]
    wall=(z.min(1)<1.71)&(z.max(1)>.88)&(tag!=2)&(tag!=11)&(tag!=3)
    # Horizontal slices through solid geometry at pedestrian height.
    grid=Image.new('L',(3200,5000))
    pen=ImageDraw.Draw(grid)
    def xy(x,y):return (round((x+1100)*2),round((y+250)*2))
    for tri in v[tag==1,:,:2]:pen.polygon([xy(*p) for p in tri],fill=255)
    # The lake extends beneath Jin-yin island. Restore the usable land first.
    for island,poly in json.loads(Path('layout.json').read_text('utf8'))['islands']:
        if island==360055908:pen.polygon([xy(*p) for p in poly],fill=0)
    vs=v[wall];a=vs;b=np.roll(vs,1,axis=1)
    for h in [1.05,1.62]:
        hit=(a[:,:,2]<h)!=(b[:,:,2]<h)
        r=np.where(hit.sum(1)==2)[0]
        q=hit[r]
        u=a[r][q];d=b[r][q]-u
        pts=(u[:,:2]+d[:,:2]*((h-u[:,2])/d[:,2])[:,None]).reshape(-1,2,2)
        for p,t in pts:pen.line([xy(*p),xy(*t)],fill=255,width=1)
    for name,(off,num) in meta['pos'].items():
        if name.startswith('bush'):continue
        for x,y,z,h,_,_ in np.frombuffer(data,'<f4',offset=off,count=num*6).reshape(-1,6):
            if h<.3:continue
            pen.point(xy(x,y),fill=255)
    grid=grid.filter(ImageFilter.MaxFilter(3))
    # Lift the visitor above the water mask on the pavilion bridge.
    pen=ImageDraw.Draw(grid)
    pen.line([xy(-430,513.3),xy(-419.5,511.35),xy(-410,511.35)],fill=0,width=3)
    pen.rectangle([xy(-411.2,510.2),xy(-408.8,512.5)],fill=0)
    # Access the sundial from the four radial flights without walking through its centre.
    for d in (0,math.pi/2,math.pi,3*math.pi/2):
        pen.line([xy(-221.1+r*math.cos(d),243.39+r*math.sin(d)) for r in [1.5,10.5]],fill=0,width=3)
    pen.ellipse([xy(-5.12,193.43),xy(5.12,203.67)],fill=255)
    pen.ellipse([xy(-1.23,171.92),xy(1.23,174.38)],fill=255)
    pen.ellipse([xy(-222.2,242.29),xy(-220,244.49)],fill=255)
    # Two continuous stair lanes separated by a central handrail.
    for side in (-1.16,1.16):
        pen.line([xy(*hill.point(t,side)[:2]) for t in (-6,43,82)],fill=0,width=3)
    for side in (-2.31,0,2.31):
        pen.line([xy(*hill.point(t,side)[:2]) for t in (0,38.3)],fill=255,width=1)
    pen.line([xy(-416.14+u,483.66-.076*u-.0062*max(-u-4.3,0)**2) for u in range(-12,12)],fill=0,width=3)
    grid=grid.convert('1' ,dither=Image.Dither.NONE)
    meta['obstacles']=len(data)
    # One compressed payload, with a bit mask for walkable ground.
    payload=gzip.compress(data+grid.tobytes(),compresslevel=5)
    meta['total']=len(payload)
    (dest/'campus.bin').write_bytes(payload[:len(payload)//2])
    (dest/'park.bin').write_bytes(payload[len(payload)//2:])
    Path('../../build/wushan.json').write_text(json.dumps(meta,separators=(',',':')))
