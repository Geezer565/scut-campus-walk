const clamp=(x,a,b)=>Math.min(b,Math.max(a,x)),sub=(a,b)=>a.map((x,i)=>x-b[i]),dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],unit=a=>a.map(x=>x/Math.hypot(...a)),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
async function renderer(canvas,raw,meta){
 const gl=canvas.getContext('webgl2',{alpha:true,antialias:!mobile,preserveDrawingBuffer:false});
 if(!gl)throw Error('WebGL 2');
 const src=new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'));
 const bytes=await new Response(src).arrayBuffer();
 blocked=new Uint8Array(bytes,meta.obstacles);const vertex=`#version 300 es
 precision highp float;
 layout(location=0) in vec3 pos;
 layout(location=1) in vec4 mat;
 layout(location=2) in vec4 move;
 layout(location=3) in vec2 rot;
 uniform vec3 eye,side,up,dir,light;
 uniform vec3 camera;
 uniform bool shadow;
 out vec3 p;
 flat out vec4 m;
 out vec3 sunCoord;
 void main(){
   p=vec3(mat2(rot.x,rot.y,-rot.y,rot.x)*pos.xy,pos.z)*move.w+move.xyz;m=mat;
   vec2 uv=(p.xy-p.z*vec2(1.05882,-.87582)-light.xy)/light.z;
   vec4 q=vec4(uv,-p.z/320.,1.);
   sunCoord=q.xyz*.5+.5;
   vec3 v=p-eye;
   float d=dot(v,dir),n=camera.z;
   gl_Position=shadow?q:vec4(dot(v,side)*camera.x,dot(v,up)*camera.y,((7800.+n)*d-15600.*n)/(7800.-n),d);
 }`;
 const frag=`#version 300 es
 precision highp float;
 precision highp sampler2DShadow;
 in vec3 p;
 flat in vec4 m;
 in vec3 sunCoord;
 uniform vec3 eye,light;
 uniform sampler2DShadow depthMap;
 uniform sampler2D campus;
 uniform sampler2D grain;
 uniform sampler2D shore;
 uniform vec2 viewport;
 uniform int waterPass;
 out vec4 color;
 float noise(vec2 t){return texture(grain,t/256.).r;}
 vec3 tone(vec3 x){
   x=max(vec3(0.),x*.89);
   x=pow((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),vec3(1./2.28));
   return x*vec3(1.013,.999,.968)+vec3(.006,.012,.017);
 }
 void main(){
   vec3 v=p-eye;float d=length(v);v/=d;
   vec3 N=cross(dFdx(p),dFdy(p));N=dot(N,N)>1e-21?normalize(N):vec3(0,0,1);
   if(dot(N,v)>0.)N=-N;
   float s=1.;
   vec3 sun=normalize(vec3(.81,-.67,.765));
   if(max(abs(sunCoord.x-.5),abs(sunCoord.y-.5))<.498){
     float bias=(.025+light.z*.00057*(1.08-abs(dot(N,sun))))/640.;
     // Account for the depth covered by one shadow texel on upright surfaces.
     if(abs(N.z)<.55 && d<85.){
       float slope=dot(abs(N.xy),vec2(1.))/max(.4,abs(dot(N,vec3(1.05882,-.87582,1.))));
       bias=max(bias,2.06*min(slope,1.65)*light.z/float(textureSize(depthMap,0).x)/640.);
     }
     s=texture(depthMap,vec3(sunCoord.xy,sunCoord.z-bias));
   }
   int tag=int(m.a+.5);
   vec3 al=m.rgb/255.;
   float nd=max(dot(N,sun),0.);
   if(waterPass==1){
     if(p.z<.08||tag==1)discard;
     float l=tag==2?.47+.42*abs(dot(N,sun)):.61+.42*nd;
     color=vec4(mix(al*l,vec3(.67,.79,.87),1.-exp(-d*.0014)),1.);
     return;
   }
   float h=N.z*.5+.5;
   vec3 amb=mix(vec3(.135,.114,.092),vec3(.34,.435,.558),h)*(.72+.28*h);
   vec3 key=vec3(1.54,1.228,.845);
   vec2 uv=abs(N.z)>.55?p.xy:vec2(abs(N.x)>.65?p.y:p.x,p.z);
   float tex=(noise(uv*.9)-.5)*.3+(noise(uv*11.)-.5)*.23;
   tex*=mix(1.,.24,smoothstep(35.,170.,d));
   float closeUp=1.-smoothstep(12.,66.,d);
   float grit=(noise(uv*73.)-.5)*closeUp;
   if(tag==2||tag==11){
     nd=.17+.76*abs(dot(N,sun));
     amb*=.72+.31*h;
     key+=vec3(.69,.62,.11)*max(0.,-dot(N,sun));
     tex+=.23*(noise(p.xy*.24)-.5);
   }
   if(tag==3){
     float patchiness=noise(uv*.22)-.5;
     tex+=.38*patchiness+.66*grit+.33*(noise(uv*vec2(38.,12.))-.5)*closeUp;
     al=mix(al,vec3(.31,.445,.234),.42)+patchiness*vec3(.072,.008,-.036);
   }
   if(tag==4)tex+=.62*grit+.19*(noise(uv*.32)-.5);
   if(tag==9)tex+=.42*(noise(uv*vec2(34.,2.8))-.5)*closeUp;
   if(tag==6){
     float t=noise(uv*vec2(2.8,1.7));
     float vein=noise(uv*vec2(.6,4.7)+t*.65);
     tex+=(t-.5)*.22+.29*grit-.13*smoothstep(.67,.95,vein);
     al=mix(al,vec3(.90,.84,.76),smoothstep(.52,.80,t)*.19);
   }
   if(tag==9)al=mix(vec3(.735,.712,.62),al,smoothstep(1.55,1.59,p.z));
   if(tag==5||tag==10){
     bool brick=tag==10;
     vec2 tile=brick?vec2(.24,.078):vec2(.8,.50);
     vec2 k=uv/tile,footprint=max(fwidth(uv),vec2(.0002));
     k.x+=.5*mod(floor(k.y),2.);
     vec2 edge=(.5-abs(fract(k)-.5))*tile;
     float grout=brick?.0045:.003;
     vec2 seam=1.-smoothstep(grout-.52*footprint,grout+.52*footprint,edge);
     float fade=1.-smoothstep(.18,.85,max(footprint.x/tile.x,footprint.y/tile.y));
     float joint=max(seam.x,seam.y)*fade;
     float tint=textureLod(grain,(floor(k)+.5)/256.,0.).r-.5;
     tex+=tint*(brick?.32:.16)*fade+grit*(brick?.42:.32);
     if(brick){
       al+=vec3(.027,-.012,-.017)*tint*fade;
       al=mix(al,mix(al,vec3(.61,.52,.43),.67),joint);
     }else tex-=.46*joint;
   }
   float occ=mix(.73,1.,smoothstep(0.,1.2,p.z));
   if(tag==6||distance(p.xy,vec2(0.,-33.))<3.9)occ*=1.21;
   if(tag==4)occ*=1.16;
   vec3 c=pow(al,vec3(2.16))*(1.+tex)*(amb*(.80+.20*s)*occ+key*nd*s);
   // The paved square reflects warm light onto the shaded relief and coat.
   if(${meta===areas[0]} && tag==0 && abs(p.x)<1.89 && abs(p.y-198.55)<1.89 && p.z>.79 && p.z<10.15){
     float bounce=max(0.,dot(N,normalize(vec3(-.53,-.76,.36))));
     c+=pow(al,vec3(2.16))*vec3(1.,.95,.82)*(.16+.79*bounce)*(1.-.74*s);
   }
   if(tag==7)c+=(.1+.46*pow(max(0.,1.-abs(dot(v,N))),4.))*mix(vec3(.07,.1,.09),vec3(.49,.68,.8),smoothstep(-.12,.3,reflect(v,N).z));
   if(tag==12)c+=al;
   float high=smoothstep(35.,480.,abs(eye.z));
   vec3 reflected=vec3(0.);
   float reflection=0.;
   if(tag==1){
     vec2 ripple=vec2(noise(uv*vec2(2.,14.)),noise(uv*vec2(4.,23.)+uv.yx*1.8))-.5;
     float grazing=pow(1.-abs(v.z),3.);
     c=mix(vec3(.025,.092,.073),vec3(.19,.34,.39),.19+.42*grazing+ripple.x*.21)*(.5+.5*s);
     if(waterPass==2){
       vec2 offset=ripple*vec2(.009,.042)+.008*(noise(uv*vec2(.6,5.))-.5);
       reflected=texture(shore,gl_FragCoord.xy/viewport+offset).rgb;
       reflection=(.16+.62*grazing)*(1.-smoothstep(65.,145.,d));
     }
     c=mix(c,vec3(.032,.148,.176)+.034*noise(uv),smoothstep(30.,220.,eye.z));
   }
   float haze=1.-exp(-.00076*d*max(.69,1.-.0017*p.z)/(1.+abs(eye.z)*.0145));
   c=mix(c,vec3(.61,.751,.86)+vec3(.43,.266,.12)*pow(max(0.,dot(sun,v)),3.),haze);
   if(eye.z>290.){
     float inside=texture(campus,(p.xy+vec2(1600.,700.))/vec2(3000.,3200.)).r;
     vec3 outer=vec3(.032,.047,.052)+vec3(.245,.31,.353)*dot(vec3(.27,.61,.12),c)+.046*c;
     c=mix(c,outer,(1.-inside)*smoothstep(480.,1200.,eye.z)*.92);
   }
   color=vec4(mix(tone(c-vec3(.024,.029,.03)*high),reflected,reflection),1.);
 }`;
 function program(fs){
   const p=gl.createProgram();
   for(let [kind,code] of [[gl.VERTEX_SHADER,vertex],[gl.FRAGMENT_SHADER,fs]]){
     const s=gl.createShader(kind);gl.shaderSource(s,code);gl.compileShader(s);
     if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));
     gl.attachShader(p,s);gl.deleteShader(s);
   }
   gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));
   return p;
 }
 const scene=program(frag),shade=program('#version 300 es\nprecision highp float;void main(){}');
 const size=Math.min(mobile?1024:2048,gl.getParameter(gl.MAX_TEXTURE_SIZE));
 const loc=(p,key)=>gl.getUniformLocation(p,key);
 function tex(n,w,h,arr){
   const t=gl.createTexture(),target=gl.TEXTURE_2D;
   gl.activeTexture(gl.TEXTURE0+n);gl.bindTexture(target,t);
   for(let i of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(target,i,gl.LINEAR);
   for(let i of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(target,i,n===2?gl.REPEAT:gl.CLAMP_TO_EDGE);
   if(arr)gl.texImage2D(target,0,gl.R8,w,h,0,gl.RED,gl.UNSIGNED_BYTE,arr);
   else{
     gl.texImage2D(target,0,gl.DEPTH_COMPONENT24,w,h,0,gl.DEPTH_COMPONENT,gl.UNSIGNED_INT,null);
     gl.texParameteri(target,gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE);
     gl.texParameteri(target,gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL);
   }
   return t;
 }
 const depth=tex(0,size,size,null);
 const mapTex=tex(1,1500,1600,new Uint8Array(bytes,meta.mask));
 // Keep the same stone grain and brick colours when revisiting a campus.
 let seed=12345;
 const noiseTex=tex(2,256,256,Uint8Array.from({length:65536},()=>((seed=Math.imul(seed,1664525)+1013904223)>>>24)));
 gl.generateMipmap(gl.TEXTURE_2D);
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);
 const fbo=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,fbo);
 gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,depth,0);
 gl.drawBuffers([gl.NONE]);gl.readBuffer(gl.NONE);
 if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)throw Error('depth texture');
 gl.useProgram(scene);['depthMap','campus','grain','shore'].forEach((name,i)=>gl.uniform1i(loc(scene,name),i));
 // Use only nearby water triangles to decide whether a mirrored view is useful.
 const water=[],view=new Float32Array(bytes,0,meta.trees.grove02[0]*4),tags=new Uint8Array(bytes);
 for(let i=0;i<view.length;i+=12)if(tags[i*4+15]===1){
   const a=[view[i],view[i+4],view[i+8]],b=[view[i+1],view[i+5],view[i+9]];
   water.push([Math.min(...a),Math.max(...a),Math.min(...b),Math.max(...b),view[i+2]]);
 }
 const mirror=gl.createFramebuffer(),shore=gl.createTexture(),zBuffer=gl.createRenderbuffer();
 const rw=mobile?320:576,rh=mobile?224:352;
 gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,shore);
 gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA8,rw,rh,0,gl.RGBA,gl.UNSIGNED_BYTE,null);
 gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
 for(const param of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,param,gl.CLAMP_TO_EDGE);
 gl.bindRenderbuffer(gl.RENDERBUFFER,zBuffer);
 gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT16,rw,rh);
 gl.bindFramebuffer(gl.FRAMEBUFFER,mirror);
 gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,shore,0);
 gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,zBuffer);
 const mirrorReady=gl.checkFramebufferStatus(gl.FRAMEBUFFER)===gl.FRAMEBUFFER_COMPLETE;
 const verts=gl.createBuffer(),inst=gl.createBuffer();
 gl.bindBuffer(gl.ARRAY_BUFFER,verts);gl.bufferData(gl.ARRAY_BUFFER,new Uint8Array(bytes,0,Object.values(meta.pos)[0][0]),gl.STATIC_DRAW);
 gl.enableVertexAttribArray(0);gl.enableVertexAttribArray(1);
 gl.vertexAttribPointer(0,3,gl.FLOAT,false,16,0);
 gl.vertexAttribPointer(1,4,gl.UNSIGNED_BYTE,false,16,12);
 gl.bindBuffer(gl.ARRAY_BUFFER,inst);
 gl.vertexAttribPointer(2,4,gl.FLOAT,false,24,0);gl.vertexAttribPointer(3,2,gl.FLOAT,false,24,16);
 gl.vertexAttribDivisor(2,1);gl.vertexAttribDivisor(3,1);
 gl.enable(gl.DEPTH_TEST);
 const trees=Object.entries(meta.pos).map(([name,[off,n]])=>[name,new Float32Array(bytes,off,n*6)]);
 const batches=Object.fromEntries(Object.keys(meta.trees).map(k=>[k,{v:new Float32Array((k.startsWith("far")?12000:3500)*6),n:0}]));
 let light=null;
 function draw(eye,tar,lens,moving){
   let ratio=canvas.clientWidth/canvas.clientHeight,scale=Math.min(1.5,devicePixelRatio,Math.sqrt((moving?(mobile?355000:870000):(mobile?960000:2020000))/(canvas.clientWidth*canvas.clientHeight)));
   let W=Math.round(canvas.clientWidth*scale),H=Math.round(canvas.clientHeight*scale);
   if(!W||!H)return;
   if(canvas.width!==W||canvas.height!==H){canvas.width=W;canvas.height=H}
   const dir=unit(sub(tar,eye)),side=unit(cross(dir,[0,0,1])),up=cross(side,dir),dist=Math.hypot(...sub(eye,tar));
   const f=lens/18*Math.min(1,1.8/ratio)*Math.max(1,1.15/ratio),fy=f*ratio;
   const width=eye[2]>570?1870:eye[2]>180?620:eye[2]>75?310:eye[2]>20?150:69;
   const center=eye.map((v,i)=>v+dir[i]*Math.min(width*.58,Math.max(30,eye[2])));
   function visible(x,y,z,r,shadow){
     if(shadow)return Math.abs(x-light[0])<light[2]+r+80&&Math.abs(y-light[1])<light[2]+r+80;
     x-=eye[0];y-=eye[1];z-=eye[2];
     const dep=x*dir[0]+y*dir[1]+z*dir[2];
     return dep>-r&&Math.abs(x*side[0]+y*side[1])*f<dep+r*(1+f)&&Math.abs(x*up[0]+y*up[1]+z*up[2])*fy<dep+r*(1+fy)
   }
   let level=null;
   if(mirrorReady&&eye[2]<145)for(const [xmin,xmax,ymin,ymax,z] of water){
     const dx=eye[0]-clamp(eye[0],xmin,xmax),dy=eye[1]-clamp(eye[1],ymin,ymax);
     if(dx*dx+dy*dy+eye[2]*eye[2]<145*145&&visible((xmin+xmax)/2,(ymin+ymax)/2,z,Math.hypot(xmax-xmin,ymax-ymin)*.5,false)){
       level=z;break;
     }
   }
   function pass(shadow,reflect=false){
     const prog=shadow?shade:scene;
     gl.bindFramebuffer(gl.FRAMEBUFFER,shadow?fbo:reflect?mirror:null);
     gl.viewport(0,0,shadow?size:reflect?rw:W,shadow?size:reflect?rh:H);
     if(reflect)gl.clearColor(.69,.83,.91,1);else gl.clearColor(0,0,0,0);
     gl.clear(shadow?gl.DEPTH_BUFFER_BIT:gl.DEPTH_BUFFER_BIT|gl.COLOR_BUFFER_BIT);gl.useProgram(prog);
     if(!shadow){
       gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,reflect?noiseTex:shore);
       gl.uniform1i(loc(scene,'waterPass'),reflect?1:level===null?0:2);
       gl.uniform2f(loc(scene,'viewport'),W,H);
     }
     gl.uniform1i(loc(prog,'shadow'),+shadow);
     for(let [k,v] of Object.entries({eye,side,up,dir,light,camera:[f,fy,Math.max(.09,Math.min((air?eye[2]:1.84)*.085,dist*.12))]}))gl.uniform3fv(loc(prog,k),v);
     gl.disableVertexAttribArray(2);gl.disableVertexAttribArray(3);
     gl.vertexAttrib4f(2,0,0,0,1);gl.vertexAttrib2f(3,1,0);
     for(const a of meta.world){
       let [first,n,x,y,z,r]=a;if(!visible(x,y,z,r,shadow))continue;
       const d=shadow?width*.84:Math.max(reflect?145:0,(Math.hypot(x-eye[0],y-eye[1],z-eye[2])-r)/f);
       if(reflect&&d>520)continue;
       if(!shadow&&eye[2]<20&&d>940)continue;const count=d>1550?a[6]:d>495?a[7]:d>145?a[8]:d>50?a[9]:d>12?a[10]:n;
       if(count)gl.drawArrays(gl.TRIANGLES,first,count);
     }
     gl.enableVertexAttribArray(2);gl.enableVertexAttribArray(3);
     for(const [name,a] of trees){
       const seed=name.slice(-1),palm=name.startsWith('palm'),bush=name.startsWith('bush'),flower=name.startsWith('flower');
       for(let i=0;i<a.length;i+=6){
         let x=a[i],y=a[i+1],h=a[i+3],z=a[i+2]+5*h;
         if(!visible(x,y,z,8*h,shadow))continue;
         const dx=x-eye[0],dy=y-eye[1],dz=z-eye[2];
         if(shadow&&width>400&&h<.45)continue;const d=(shadow?width*.55:Math.sqrt(dx*dx+dy*dy+dz*dz)/f)/Math.max(.32,h);
         if(d>(eye[2]>325?3400:eye[2]>40?1380:670)||bush&&d>520)continue;
         if(reflect&&(d>385||h<.42))continue;
         const nearPlaza=!reflect&&active>0&&Math.abs(x)<90&&y<310&&d<235&&!mobile;
         const key=palm||bush||flower ? name+(d<32?'1':'2')
             : reflect ? (d<175?'grove'+seed+'2':'far'+seed)
             : d<(mobile?14:25) ? 'tree'+seed+'1'
             : d<(mobile?49:76)||nearPlaza ? 'tree'+seed+'2'
             : d<(mobile?110:175) ? 'grove'+seed+'2' : 'far'+seed;
         const b=batches[key];if(b.n+6>b.v.length)continue;for(let j=0;j<6;j++)b.v[b.n++]=a[i+j];
       }
     }
     for(let [k,b] of Object.entries(batches))if(b.n){
       gl.bufferData(gl.ARRAY_BUFFER,b.v.subarray(0,b.n),gl.STREAM_DRAW);
       gl.drawArraysInstanced(gl.TRIANGLES,...meta.trees[k],b.n/6);b.n=0;
     }
   }
   if(!light||width!==light[2]||Math.hypot(center[0]-light[0],center[1]-light[1])>width*.36){
     light=[center[0],center[1],width];pass(true);
   }
   if(level!==null){
     // Reflect the camera basis across the lake, then restore it for the main scene.
     const height=eye[2];
     eye[2]=2*level-height;dir[2]*=-1;up[2]*=-1;
     pass(false,true);
     eye[2]=height;dir[2]*=-1;up[2]*=-1;
   }
   pass(false)
 }
 draw.release=()=>{
   gl.useProgram(null);gl.bindFramebuffer(gl.FRAMEBUFFER,null);
   gl.deleteFramebuffer(fbo);gl.deleteFramebuffer(mirror);gl.deleteRenderbuffer(zBuffer);
   [depth,mapTex,noiseTex,shore].forEach(t=>gl.deleteTexture(t));
   gl.deleteBuffer(verts);gl.deleteBuffer(inst);gl.deleteProgram(scene);gl.deleteProgram(shade);
 };return draw;
}
