from math import *
from pathlib import Path
import os,random,time,sys
import bpy,numpy as np
from mathutils import Vector,Euler
import gate,avenue,layout,mainhall,forest,camera,hill,hall12,entry_v2
os.chdir(Path(__file__).resolve().parent)
Path("../../build").mkdir(exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.unit_settings.system='METRIC'
sc.render.engine='CYCLES'
sc.cycles.samples=24;sc.cycles.use_denoising=True
sc.render.resolution_x=3840;sc.render.resolution_y=2160;sc.render.resolution_percentage=100
sc.render.fps=camera.fps;sc.frame_end=4320;sc.render.filepath='//frames/'
data={};trees=[];M={};rng=random.Random(81)
def material(name,color,rough=.75,metal=0,emission=0):
    if name in M:return M[name]
    v=tuple(a/255 for a in bytes.fromhex(color.strip('#')))
    mat=bpy.data.materials.new(name);mat.use_nodes=True
    mat.diffuse_color=(*[a**2.2 for a in v],1)
    n=mat.node_tree.nodes;link=mat.node_tree.links.new
    p=n.get('Principled BSDF')
    p.inputs['Base Color'].default_value=mat.diffuse_color;p.inputs['Metallic'].default_value=metal
    p.inputs['Roughness'].default_value=rough
    if emission:
        p.inputs['Emission Color'].default_value=mat.diffuse_color;p.inputs['Emission Strength'].default_value=emission
    tag=0
    for s,j in [('隔热层',13),('青绿釉瓦',14),('青色瓦当',14),('瓦口阴影',14),('water',1),('叶片',2),('grass',3),('沥青',4),('花岗砖',5),('黄蜡',6),('玻璃',7),('织物',8),('树皮',9),('棕榈干',9),('水磨石路面',5),('面砖',10),('红砖',10),('地被',3),('南门 • 花',11),('南门 • 叶',11)]:
        if s in name:tag=j;break
    if tag==2:
        tr=n.new('ShaderNodeBsdfTranslucent');tr.location=(0,-340)
        tr.inputs[0].default_value=mat.diffuse_color
        mix=n.new('ShaderNodeMixShader');mix.location=(312,91);mix.inputs[0].default_value=.27
        o=n.get('Material Output');o.location=(549,91)
        link(p.outputs[0],mix.inputs[1]);link(tr.outputs[0],mix.inputs[2]);link(mix.outputs[0],o.inputs[0])
    if tag in (1,3,4,5,6,9,10,13,14) or ('石' in name and tag==0):
        co=n.new('ShaderNodeNewGeometry');co.location=(-960,0)
        noise=n.new('ShaderNodeTexNoise');noise.location=(-650,0)
        noise.inputs['Scale'].default_value={1:3,3:4,4:37,5:16,6:4,9:12}.get(tag,7)
        noise.inputs['Detail'].default_value=5
        link(co.outputs['Position'],noise.inputs['Vector'])
        bump=n.new('ShaderNodeBump');bump.location=(-260,-165)
        bump.inputs['Distance'].default_value=.038 if tag==1 else .012
        bump.inputs['Strength'].default_value=.39
        link(noise.outputs[0],bump.inputs['Height']);link(bump.outputs[0],p.inputs['Normal'])
        ramp=n.new('ShaderNodeValToRGB');ramp.location=(-360,260)
        ramp.color_ramp.elements[0].color=tuple(a*.42 for a in mat.diffuse_color[:3])+(1,)
        ramp.color_ramp.elements[1].color=tuple(a*1.41 for a in mat.diffuse_color[:3])+(1,)
        link(noise.outputs[0],ramp.inputs[0]);link(ramp.outputs[0],p.inputs['Base Color'])
        if tag==10:
            # Use the local horizontal direction of each wall and world elevation.
            tangent=n.new('ShaderNodeVectorMath');tangent.operation='CROSS_PRODUCT';tangent.location=(-1480,570)
            link(co.outputs['True Normal'],tangent.inputs[0]);tangent.inputs[1].default_value=(0,0,1)
            along=n.new('ShaderNodeVectorMath');along.operation='DOT_PRODUCT';along.location=(-1280,620)
            link(tangent.outputs[0],along.inputs[0]);link(co.outputs['Position'],along.inputs[1])
            xyz=n.new('ShaderNodeSeparateXYZ');xyz.location=(-1280,420);link(co.outputs['Position'],xyz.inputs[0])
            uv=n.new('ShaderNodeCombineXYZ');uv.location=(-1080,620)
            link(along.outputs['Value'],uv.inputs[0]);link(xyz.outputs[2],uv.inputs[1])
            brick=n.new('ShaderNodeTexBrick');brick.location=(-880,710);brick.offset=.5;brick.offset_frequency=2
            link(uv.outputs[0],brick.inputs[0])
            for key,value in [('Scale',1.),('Brick Width',.24),('Row Height',.073),('Mortar Size',.004),('Mortar Smooth',.63)]:
                brick.inputs[key].default_value=value
            link(ramp.outputs[0],brick.inputs['Color1'])
            brick.inputs['Color2'].default_value=tuple(a*.82 for a in mat.diffuse_color[:3])+(1,)
            brick.inputs['Mortar'].default_value=(.273,.214,.175,1)
            link(brick.outputs[0],p.inputs['Base Color'])
            joint=n.new('ShaderNodeBump');joint.invert=True;joint.inputs['Strength'].default_value=.4
            joint.location=(-62,-432);joint.inputs['Distance'].default_value=.003
            link(brick.outputs[1],joint.inputs['Height']);link(bump.outputs[0],joint.inputs['Normal']);link(joint.outputs[0],p.inputs['Normal'])
        if tag==1:
            p.inputs['IOR'].default_value=1.333
            p.inputs['Transmission Weight'].default_value=.21
            shift=n.new('ShaderNodeVectorMath');shift.operation='ADD';shift.location=(-820,-200)
            link(co.outputs['Position'],shift.inputs[0]);link(shift.outputs[0],noise.inputs['Vector'])
            shift.inputs[1].driver_add('default_value',0).driver.expression='frame/240'
    M[name]=mat,(*v,tag,rough,metal,emission);return M[name]
def collection(name):
    co=bpy.data.collections.new(name);sc.collection.children.link(co);return co
class G:
    mat=staticmethod(material)
    def __init__(self):self.buf={};self.lift=0.;self.follow=False
    def mesh(self,verts,faces,mat):
        if self.follow:verts=[(x,y,z+hill.height(x,y)) for x,y,z in verts]
        elif self.lift:verts=[(x,y,z+self.lift) for x,y,z in verts]
        vv,ff=self.buf.setdefault(mat,([],[]));k=len(vv)
        vv.extend(verts);ff.extend(tuple(k+i for i in f) for f in faces)
    def face(self,v,m):self.mesh(v,[range(len(v))],m)
    def box(self,center,size,mat,rot=(0,0,0)):
        a,b,c=[x*.5 for x in size];x,y,z=center
        vs=[(-a,-b,-c),(a,-b,-c),(a,b,-c),(-a,b,-c),(-a,-b,c),(a,-b,c),(a,b,c),(-a,b,c)]
        if any(rot):
            R=Euler(rot).to_matrix();vs=[R@Vector(v) for v in vs]
        self.mesh([(x+l,y+j,z+k) for l,j,k in vs],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat)
    def cyl(self,a,b,r,mat,n=12,r2=None):
        v=Vector(b)-Vector(a)
        if v.length<1e-7:return
        t=v.normalized();p=t.orthogonal().normalized();q=t.cross(p)
        ring=[p*cos(j*tau/n)+q*sin(j*tau/n) for j in range(n)]
        self.mesh([tuple(Vector(o)+s*pt) for o,s in [(a,r),(b,r if r2==None else r2)] for pt in ring],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)],mat)
    def ball(self,center,radii,mat,n=10):
        x,y,z=center;a,b,c=radii;v=[];f=[];m=max(3,n//2)
        for j in range(1,m):
            t=pi*j/m
            for i in range(n):
                s=i*tau/n;k=(j-1)*n+i;l=(j-1)*n+(i+1)%n
                v.append((x+a*cos(s)*sin(t),y+b*sin(s)*sin(t),z+c*cos(t)))
                if j==1:f.append(((m-1)*n,k,l))
                if j<m-1:f.append((k,k+n,l+n,l))
                else:f.append(((m-1)*n+1,l,k))
        self.mesh(v+[(x,y,z+c),(x,y,z-c)],f,mat)
    def text(self,body,center,size,mat,depth=.02,font=None):
        font=font or os.environ.get('SCUT_FONT','C:/Windows/Fonts/NotoSansSC-VF.ttf')
        cr=bpy.data.curves.new('题字','FONT');cr.body=body;cr.resolution_u=5
        cr.font=bpy.data.fonts.load(font,check_existing=True)
        cr.extrude=.5*depth/size;cr.align_x='CENTER';cr.align_y='CENTER'
        ob=bpy.data.objects.new('题字',cr);sc.collection.objects.link(ob);bpy.context.view_layer.update()
        me=ob.to_mesh()
        x,y,z=center
        if len(me.vertices):
            pos=np.array([v.co[:] for v in me.vertices]);pos-=(pos.min(axis=0)+pos.max(axis=0))*.5
            pos[:,:2]*=(len(body)-.08)*size/np.ptp(pos[:,0])
            self.mesh([(x+i,y-k*size-depth*.5,z+j) for i,j,k in pos],[tuple(p.vertices) for p in me.polygons],mat)
        ob.to_mesh_clear();bpy.data.objects.remove(ob,do_unlink=True);bpy.data.curves.remove(cr)
    def tree(self,x,y,z=0,h=12,kind='tree'):
        trees.append((x,y,z,h,kind,rng.randrange(3) if kind in ('tree','grove') else 0,rng.uniform(0,tau)))
    def flush(self,label,offset=(0,0,0),isTree=False):
        co=collection(label) if not isTree else None;allv=[];allf=[];mats=[];idx=[];k=0;parts=[]
        for (mat,pars),(v,f) in self.buf.items():
            if not f:continue
            if isTree:
                allv.extend(v);allf.extend(tuple(k+i for i in fc) for fc in f);k+=len(v)
                idx.extend([len(mats)]*len(f));mats.append((mat,pars))
            else:parts.append((mat.name,v,f,[(mat,pars)],None))
        if isTree:parts.append((label,allv,allf,mats,idx))
        groups=[]
        for name,v,f,mats,mi in parts:
            me=bpy.data.meshes.new(name);me.from_pydata(v,[],f)
            for mat,pars in mats:me.materials.append(mat)
            if mi is not None:me.polygons.foreach_set('material_index',np.asarray(mi,'i'))
            me.update();me.calc_loop_triangles()
            if co:
                ob=bpy.data.objects.new(name,me);co.objects.link(ob);ob.location=offset
                if '织物' in name:
                    ob.shape_key_add(name='原形');key=ob.shape_key_add(name='风')
                    for p in key.data:
                        x,y,z=p.co;d=x+.915;p.co.y-=d*.245*sin(d*3.45+z*.68+.72)
                    key.driver_add('value').driver.expression='0.5+0.5*sin(frame*0.19)'
            tri=np.empty(len(me.loop_triangles)*3,'i');me.loop_triangles.foreach_get('vertices',tri)
            mid=np.empty(len(me.loop_triangles),'i');me.loop_triangles.foreach_get('material_index',mid)
            pa=np.array([pars for ma,pars in mats],'f')[mid]
            loc=np.asarray(v,'f')[tri].reshape(-1,3,3)+np.asarray(offset,'f')
            groups.append(np.concatenate((loc.reshape(-1,3),pa.repeat(3,axis=0)),1))
        data[label]=np.concatenate(groups);print(label,len(data[label])//3,flush=True)
        return me
for mod,name,pos in [(gate,'南门',(0,0,0)),(mainhall,'一号楼',(3,289,0)),(layout,'校园',(0,0,0)),(avenue,'林荫道',(0,0,0))]:
    g=G();mod.build(g)
    if name=='校园' and os.path.isfile('athletics.py'):
        import athletics
        athletics.build(g)
    g.flush(name,pos);del g
import redroof,landmarks,lake_details,livery,icons
livery.install(G,bpy,data,collection)
trees[:]=[q for q in trees if (q[0]+221.1)**2+(q[1]-243.39)**2 >= 9.5**2]
trees[:]=[q for q in trees if hill.clear(q[0],q[1]) and not (abs(q[0])<26 and -123<q[1]<-58)]
for extra,label in [(hill,'百步梯与山坡'),(hall12,'十二号楼'),(entry_v2,'南门广场与华园印记'),(redroof,'红楼庭院'),(lake_details,'水岸与湖心亭'),(landmarks,'钟楼与门廊'),(icons,'日晷与励吾楼前庭')]:
    g=G();extra.build(g);g.flush(label,(0,0,hill.H) if extra==hall12 else (0,0,0));del g
data['校园']=np.concatenate([data['校园']]+[data.pop(k) for k in ['百步梯与山坡','十二号楼','南门广场与华园印记','红楼庭院','水岸与湖心亭','钟楼与门廊','日晷与励吾楼前庭']])
variants={};coords={}
for kind,seed in sorted(set((t[4],t[5]) for t in trees)):
    for lod in range(3):
        name=kind+str(seed)+str(lod);g=G();forest.build(g,kind,seed,lod)
        variants[name]=g.flush(name,isTree=True);del g
co=collection('岭南草木')
for x,y,z,h,kind,seed,a in trees:
    z+=hill.height(x,y)
    near=-265<x<-110 and 225<y<285 or abs(x)<54 and -125<y<292 or hypot(x+410,y-511)<48 or hypot(x-5,y-688)<28
    mid=abs(x)<130 and -110<y<320 or hypot(x+410,y-511)<165 or hypot(x,y-525)<195
    key=kind+str(seed);lod=0 if near else 1 if mid else 2
    me=variants[key+str(lod)];ob=bpy.data.objects.new(key,me);co.objects.link(ob)
    ob.location=(x,y,z);ob.rotation_euler.z=a;ob.scale=(h/10,)*3
    coords.setdefault(key,[]).append((x,y,z,h/10,cos(a),sin(a)))
for key,ls in coords.items():data['pos'+key]=np.asarray(ls,'f')
from export_walk import export
export(data)
w=bpy.data.worlds.new('晨光');sc.world=w;w.use_nodes=True
bg=w.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.54,.72,1,1);bg.inputs[1].default_value=.61
sun=bpy.data.lights.new('斜阳','SUN');sun.energy=4.5;sun.color=(1,.804,.596);sun.angle=.032
obj=bpy.data.objects.new('斜阳',sun);sc.collection.objects.link(obj);obj.rotation_euler=Vector((-.81,.67,-.765)).to_track_quat('-Z','Y').to_euler()
co=collection('摄影机')
for j,(name,*_) in enumerate(camera.shots):
    cd=bpy.data.cameras.new(name);cam=bpy.data.objects.new(name,cd);co.objects.link(cam)
    cd.clip_end=6000;cd.clip_start=.15 if j in (10,11) else max(.15,.063*min(camera.shots[j][2][2],camera.shots[j][3][2]));cam.rotation_mode='QUATERNION'
    fr=camera.start(j);sc.timeline_markers.new(name,frame=fr).camera=cam
    if j==0:sc.camera=cam
    for f in range(camera.frames(j)):
        p,t,l=camera.shot(j,f/(camera.frames(j)-1));cam.location=p;cam.rotation_quaternion=Vector(t-p).to_track_quat('-Z','Y');cd.lens=float(l)
        cam.keyframe_insert('location',frame=fr+f);cam.keyframe_insert('rotation_quaternion',frame=fr+f);cd.keyframe_insert('lens',frame=fr+f)
from angles import angles, selected
details=collection('地标近景')
for k in selected:
    title,_,v=angles[k]
    cd=bpy.data.cameras.new(title);cam=bpy.data.objects.new(title,cd);details.objects.link(cam)
    cam.location=v[:3];cam.rotation_euler=(Vector(v[3:6])-Vector(v[:3])).to_track_quat('-Z','Y').to_euler()
    cd.clip_end=6500;cd.lens=v[6]
bpy.data.texts.new('About').write('Unofficial SCUT campus walk | Geezer565 · CC BY 4.0 for original art. Map data © OpenStreetMap contributors https://www.openstreetmap.org/copyright · ODbL 1.0')
for fnt in list(bpy.data.fonts):
    if fnt.filepath and fnt.filepath!='<builtin>':bpy.data.fonts.remove(fnt,do_unlink=True)
bpy.context.preferences.filepaths.file_preview_type="NONE"
sc.frame_set(1)
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            sp=area.spaces.active;sp.clip_end=6500;sp.region_3d.view_perspective='CAMERA';sp.overlay.show_overlays=False;sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO';sp.shading.show_cavity=True
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('../../build/wushan.blend'),compress=True)
print('Saved',len(trees))
