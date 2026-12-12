import numpy as np, math, gzip, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
def pack(src,bnd,grid,name):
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
    for key in [k for k in src if ord(k[0])>127]:
        t=src[key].reshape(-1,3,10)
        print(key,len(t),flush=True)
        x=t[:,:,:3]
        size=np.ptp(x,axis=1).max(1)
        # Keep a complete letter at one detail level, including its short strokes.
        u,v,w=x[:,0,:].T
        pins=[(-29,-6.29,1.8,11,.06,.65),(11.55,265.19,7.25,.5,.06,.95),(9.26,708.2,2.7,.77,.06,.72)] if name=='gzic' else [
              (-29,-194.29,2.17,4,.05,1),(-57,272.9,27.4,2,.18,5.4),(157.65,150.7,12.45,.65,.1,3)]
        pins += [(6.2,7.59 if name=='gzic' else -180.41,2.5,1.6,.035,1.1)]
        for cx,cy,cz,r,d,h in pins:
            match=(abs(v-cy)<=d)&(abs(u-cx)<=r)&(abs(w-cz)<=h)
            size[match]=np.maximum(size[match],.30)
        tile=92 if key.startswith('校园') else 24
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
        if not key.endswith('0'):meta['trees'][key]=mesh(src[key])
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

    mask=Image.new('L',(1500,1600))
    ImageDraw.Draw(mask).polygon([((x+1600)/2,(y+700)/2) for x,y in bnd],fill=255)
    meta['mask']=len(buf)
    buf.extend(mask.filter(ImageFilter.GaussianBlur(1)).tobytes())
    meta['obstacles']=len(buf)
    buf.extend(grid.convert('1',dither=Image.Dither.NONE).tobytes())
    dest=Path('../../docs')
    raw=gzip.compress(buf,compresslevel=5)
    meta['total']=len(raw)
    (dest/(name+'.bin')).write_bytes(raw)
    Path('../../build',name+'.json').write_text(json.dumps(meta,separators=(',',':')))
    print('packed',len(buf),len(raw),flush=True)
