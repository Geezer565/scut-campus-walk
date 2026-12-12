'use strict';
const $=s=>document.querySelector(s),canvas=$('canvas'),mobile=matchMedia('(pointer:coarse)').matches||innerWidth<700;
const tours=[[
 ['gate','南门',-5,-49,0,.018],
 ['wstone','南门题字',0,-39.6,-.013,-.064],
 ['inscribed','南门碑记',0,-28.4,Math.PI,-.173],
 ['zhixin','华园印记',6,-129,-.149,-.624,30],
 ['avenue','林荫道',6.6,35,.075,.04],
 ['bike','树下单车',10.5,50.5,.385,-.198],
 ['roadplate','林荫路牌',8.62,65.46,.084,.253],
 ['zhongshan','中山像',2.8,180.3,-.152,.162],
 ['hall','一号楼',10,237,-.145,.14],
 ['hallmark','一号楼校训',-16.5,260.32,0,-.025],
 ['court','红楼庭院',4,368,0,.1],
 ['steps','百步梯',-107.68,245.99,-1.4925,.267],
 ['hilltop','梯顶广场',-212,256,-1.971,.083],
 ['twelve','十二号楼',-221.6,254.2,0,.16],
 ['sundial','日晷台',-224.11,233.83,.309,-.548,25.9],
 ['lake','东湖',0,493,.02,.09],
 ['mottoname','校训石',2.5,577.08,0,-.022],
 ['tower','励吾楼',5,609,0,.205],
 ['island','湖中亭',-430,513,1.66,.125],
 ['arch','金银岛桥',-426.7,484.21,1.647,.09],
 ['field','运动场',-719,210,-.55,.04],
 ['north','北湖',-484,1653,.18,.035],
 ['all','全校鸟瞰',832,1260,-1.926,-.978,1620]
],townPlaces,gzicPlaces];
townPlaces.splice(2,0,['stone','校名石',-29,-201.52,0,.013]);
townPlaces.splice(5,0,['westtower','图书馆西塔',-53.5,246.9,-.134,.775]);
gzicPlaces.splice(2,0,['namewall','校名墙',-29,-23.9,0,-.005],['crest','校徽',-38.88,-10.18,0,-.009]);
gzicPlaces.splice(5,0,['directory','图书馆入口',10.89,261.8,.19,.015]);
townPlaces.splice(-1,0,['boxue','博学桥',234.38,305.81,-1.96,-.032],['qinhu','琴湖',477,351,1.89,.012]);
gzicPlaces.splice(-1,0,['eastbridge','东侧步桥',63,450,-1.42,.034],['e5court','双创圆庭',48,526,-.46,-.84,67]);
const campuses=[...document.querySelectorAll('.campuses button')],partsByArea=[["campus.bin", "park.bin"], ["town.bin"], ["gzic.bin"]];
const names=['五山校区','大学城校区','广州国际校区'],slugs=['wushan','town','gzic'];
let mouseLook=false,turning=false;
let active=-1,places=[],tabs=[],busy=false;
// Same local axes, four runs and eased shoulders as modeling/wushan/hill.py.
function hillside(x,y){
 if(x<=-385||x>=-116||y<=139||y>=386)return 0;
 const a=Math.atan2(6.59,84),c=Math.cos(a),s=Math.sin(a),t=-(x+117.39)*c+(y-245.592)*s;
 if(t<=0)return 0;
 const v=(x+117.39)*s+(y-245.592)*c,w=Math.abs(v);
 const sat=u=>clamp(u,0,1),ease=u=>{u=sat(u);return u*u*(3-2*u)};
 let north=16.7*ease((t+1)/37);
 if(v<0)north=Math.max(north,16.7*ease(t/16.5)*ease((y-151)/46));
 let q=north;
 if(w<19){
   const base=3.8*sat(t/6.5)+4.3*(sat((t-9.6)/7.5)+sat((t-20.2)/7.5)+sat((t-30.8)/7.5));
   const top=Math.max(base,north,Math.min(16.7,base+4.82*Math.sin(Math.PI*sat(t/38.3))**.7));
   q=base+(top-base)*sat((w-2.83)/6.75);
   if(w>11)q+=(north-q)*ease((w-11)/8);
 }
 return q*ease((x+385)/90)*ease((y-148)/51)*ease((385-y)/68)
}
function floorZ(){
 if(active===0){
   if(Math.abs(x)<25.5 && y>174.75 && y<230.55)return 1.84+.26*Math.min(1,(y-174.75)/.5,(230.55-y)/.55);
   const dx=x+221.1,dy=y-243.39,r=Math.hypot(dx,dy);
   const u=x+416.14;
   if(u>=-12 && u<=8.14 && Math.abs(y-483.66+.076*u+.0062*Math.max(-u-4.3,0)**2)<1.18)
     return 1.84+.879*clamp((u+12)/3.14,0,1)+1.326*Math.max(0,1-(u/4.81)**2)**2;
   if(x>=-412 && x<-372 && y>457 && y<489.3)return 1.84+.81;
   const ground=1.84+hillside(x,y);
   if(r<10.5) return ground+.142*clamp((10.5-r)/.86,0,1)+.883*clamp((7.34-r)/1.86,0,1)+.878*clamp((4.84-r)/1.86,0,1);
   if(x>=-420 && x<=-407.3 && Math.abs(y-511.35)<(x< -412.6?1.04:2.6)){
     return 1.84+.54*clamp((x+420)/1.54,0,1)+1.03*clamp((x+418.46)/5.84,0,1)
   }
   return ground;
 }
 if(active===2 && (Math.abs(x+60.22)<3.2 || Math.abs(x-63)<3.2) && y>=433 && y<=487)return 1.93;
 if(active===1 && Math.abs(x)<11.55)return 1.84+3.18*clamp((y-271)/19,0,1)*(y<=290?1:0);
 if(active===2 && Math.abs(x)<12.88)return 1.84+5.64*clamp((y-222)/43.6,0,1)*(y<=265.6?1:0);
 return 1.84;
}

let blocked,draw,x,y,z,yaw,pitch,air=false,raf=0,interval=0,last=0,stickX=0,stickY=0,lift=0,helpTimer=0,settle=0,press=null,look=null,lastLabel=-2;
const keys=new Set(),nav=$('nav'),tip=$('#tip'),stick=$('#stick');
const thumbnail=name=>name+'.webp?v=107';
function landmarks(){nav.replaceChildren();tabs=places.map(([name,label],i)=>{
 const b=document.createElement('button'),img=new Image();img.src=thumbnail(name);img.alt='';b.append(img,label);b.onclick=()=>go(i);nav.append(b);return b;
});nav.scrollLeft=0}
function hint(html,duration=3900){
 tip.innerHTML=html;tip.classList.remove('faded');clearTimeout(helpTimer);
 helpTimer=setTimeout(()=>tip.classList.add('faded'),duration);
}
function instructions(){
 if(air)hint(mobile?'摇杆移动 · 拖动转向 · 加减调高度':'滚轮升降　·　拖动转向　·　WASD 移动');
 else hint(mobile?'左手摇杆移动 · 右手滑动转向':'点击画面后移动鼠标转头　·　<kbd>WASD</kbd>移动　·　Shift 快走',5800)
}
function free(a,b){
 if(active>0){
   if(active===1?(a< -424||a>800||b< -263||b>965):(a< -850||a>390||b< -65||b>1000))return false;
   const n=Math.round((a+1200)*2)+4800*Math.round((b+500)*2);
   return !(blocked[n>>3]&(128>>(n&7)))
 }
 if(a< -1020||a>414||b< -211||b>2190)return false;
 const n=Math.round((a+1100)*2)+3200*Math.round((b+250)*2);
 return !blocked||!(blocked[n>>3]&(128>>(n&7)))
}
function land(){
 if(free(x,y))return;
 for(let r=.75;r<220;r+=.75)for(let t=0;t<6.28;t+=.15){
   let a=x+r*Math.cos(t),b=y+r*Math.sin(t);
   if(free(a,b)){x=a;y=b;return}
 }
 [,,x,y,yaw]=places[0];
}
function mode(){
 $('#walk').setAttribute('aria-pressed',String(!air));$('#fly').setAttribute('aria-pressed',String(air));
 $('#up').hidden=$('#down').hidden=!air;
}
function change(to){
 if(air===to)return;
 stop();air=to;
 if(to){z=96;pitch=-.69}
 else{if(lastLabel===places.length-1 && z>650){[,,x,y,yaw]=places[active?0:places.findIndex(p=>p[0]==='lake')]}land();z=floorZ();pitch=.04;closest()}
 mode();instructions();request()
}
function mark(i){
 if(lastLabel===i)return;lastLabel=i;
 tabs.forEach((b,j)=>b.setAttribute('aria-current',String(i===j)));
 $('#where').textContent=i<0?names[active]:places[i][1];
}
function go(i,guided=false){
 if(!guided)guidebook.end();
 stop();[, ,x,y,yaw,pitch,z=1.84]=places[i];air=z>8;
 if(innerWidth<innerHeight){
   const portrait={
     gate:[-5,-61,.12,.018],wstone:[0,-45.5,0,-.032],inscribed:[0,-23.65,Math.PI,-.085],
     zhongshan:[2.1,176.6,-.095,.128],roadplate:[8.81,64.48,0,.166],hallmark:[-16.5,249,0,0],mottoname:[2.5,570,0,-.02],
     town1:[-21,-217,-.33,.02],stone:[-29,-208.7,0,.018],
     gzic1:[-21,-47,-.19,0],namewall:[-29,-44,0,0]
   };
   const view=portrait[places[i][0]];
   if(view)[x,y,yaw,pitch]=view;
 }
 if(!air){land();z=floorZ()}
 mode();mark(i);request();
 const route='#'+slugs[active]+(i?'/'+places[i][0]:'');
 if(location.hash!==route)try{history.replaceState(null,'',route)}catch{}
 document.title='云游华园 · '+names[active]+(i?' · '+places[i][1]:'');
 tabs[i].scrollIntoView({behavior:'smooth',block:'nearest',inline:'nearest'});
 if(draw)instructions()
}
function closest(){
 if(z>650)return mark(places.length-1);
 let best=active?88:128,idx=-1;
 for(let j=0;j<places.length-1;j++){let d=Math.hypot(x-places[j][2],y-places[j][3]);if(d<best){best=d;idx=j}}
 mark(idx)
}
function request(){if(draw&&!raf)raf=requestAnimationFrame(frame)}
function has(a,b){return keys.has(a)||keys.has(b)?1:0}
function frame(t){
 raf=0;
 const dt=last?Math.min(.115,(t-last)/1000):.016;last=t;
 const forward=has('KeyW','ArrowUp')-has('KeyS','ArrowDown')-stickY;
 const right=has('KeyD','ArrowRight')-has('KeyA','ArrowLeft')+stickX;
 const vertical=air?has('KeyE','Equal')-has('KeyQ','Minus')+lift:0;
 const walking=!!(forward||right||vertical),moving=walking||look!==null||turning;
 turning=false;
 const sn=Math.sin(yaw),cs=Math.cos(yaw);
 if(walking){
   const speed=air?clamp(z*.72,18,320):2.45;
   const step=dt*speed*(has('ShiftLeft','ShiftRight')?2.45:1)/Math.max(1,Math.hypot(forward,right));
   let dx=(sn*forward+cs*right)*step,dy=(cs*forward-sn*right)*step;
   if(air){
     x=clamp(x+dx,-1340,1200);y=clamp(y+dy,-510,2440);
     z=clamp(z+vertical*dt*Math.max(22,z*1.15),Math.max(9.2,floorZ()+1),2000)
   }else{
     let n=Math.ceil(step/.18)||1;
     for(let i=0;i<n;i++){if(free(x+dx/n,y))x+=dx/n;if(free(x,y+dy/n))y+=dy/n}
   }
   closest();
 }
 if(!air)z=floorZ();
 guidebook.orient();
 const d=air?Math.max(70,z):32,cp=Math.cos(pitch),aim=[x+sn*cp*d,y+cs*cp*d,z+Math.sin(pitch)*d];
 const spot=places[lastLabel];
 const extra=spot?.[0]==='crest'?(innerWidth>innerHeight?38:18):spot?.[0]==='westtower'?14:0;
 const focus=extra?extra*clamp(1-Math.hypot(x-spot[2],y-spot[3])/3,0,1):0;
 const lens=air&&z>650?20:air?24:21+focus;
 canvas.style.backgroundPosition='center '+(50+pitch*36)+'%';
 draw([x,y,z],aim,lens,moving);
 if(walking)request();else last=0;
 if(moving){clearTimeout(settle);settle=setTimeout(()=>{if(!raf&&!look)request()},160)}
}
function stickOff(){stickX=stickY=0;press=null;$('#nub').style.transform='none'}
function releaseMouse(){
 mouseLook=false;
 if(document.pointerLockElement===canvas)document.exitPointerLock()
}
function stop(){releaseMouse();keys.clear();look=null;stickOff();lift=0;last=0}
function steer(e){
 const b=stick.getBoundingClientRect(),a=e.clientX-b.x-b.width/2,c=e.clientY-b.y-b.height/2;
 const r=Math.max(33,Math.hypot(a,c));stickX=a/r;stickY=c/r;
 $('#nub').style.transform='translate('+stickX*32+'px,'+stickY*32+'px)';request()
}
stick.onpointerdown=e=>{if(press!==null)return;stick.setPointerCapture(press=e.pointerId);steer(e)};
stick.onpointermove=e=>{if(e.pointerId===press)steer(e)};
stick.onlostpointercapture=stick.onpointerup=stick.onpointercancel=e=>{if(e.pointerId===press)stickOff()};
canvas.onpointerdown=e=>{
 if(look||e.button!==0||mouseLook)return;
 canvas.setPointerCapture(e.pointerId);look=[e.pointerId,e.clientX,e.clientY,0]
};
canvas.onpointermove=e=>{
 if(!look||look[0]!==e.pointerId)return;
 const k=mobile?.005:.004;
 look[3]+=Math.hypot(e.clientX-look[1],e.clientY-look[2]);
 yaw-=(e.clientX-look[1])*k;pitch=clamp(pitch+(e.clientY-look[2])*k,-1.535,1.41);
 look[1]=e.clientX;look[2]=e.clientY;request()
};
canvas.onlostpointercapture=canvas.onpointerup=canvas.onpointercancel=e=>{
 if(!look||look[0]!==e.pointerId)return;
 const clicked=e.type==='pointerup'&&e.pointerType==='mouse'&&look[3]<5;
 look=null;request();
 if(air||!clicked||!draw)return;
 mouseLook=true;
 hint('移动鼠标转头　·　按 <kbd>Esc</kbd> 释放鼠标');
 // Without pointer lock, mouse movement still works within the canvas.
 canvas.requestPointerLock?.()?.catch(()=>{})
};
document.onpointerlockchange=()=>{
 if(document.pointerLockElement===canvas){
   if(!mouseLook||air)releaseMouse()
 }else if(mouseLook){mouseLook=false;instructions()}
};
canvas.onmousemove=e=>{
 if(!mouseLook||air||!(e.movementX||e.movementY))return;
 yaw+=e.movementX*.0022;
 pitch=clamp(pitch-e.movementY*.0022,-1.535,1.41);
 turning=true;request()
};
canvas.onwheel=e=>{if(air){e.preventDefault();z=clamp(z*Math.exp(clamp(e.deltaY*.0013,-.45,.45)),Math.max(9.2,floorZ()+1),2000);closest();request()}};
for(const [id,value] of [['#up',1],['#down',-1]]){
 let b=$(id);b.style.touchAction='none';
 b.onpointerdown=e=>{b.setPointerCapture(e.pointerId);lift=value;request()};
 b.onlostpointercapture=b.onpointerup=b.onpointercancel=()=>{lift=0};
 b.onclick=e=>{if(e.detail===0){z=clamp(z*(value>0?1.25:.8),Math.max(9.2,floorZ()+1),2000);request()}}
}
window.onkeydown=e=>{
 if(e.code==='Escape'&&mouseLook){releaseMouse();instructions();return}
 if($('dialog[open]')||busy||e.metaKey||e.ctrlKey||e.altKey)return;
 if(e.code==='KeyM'&&!e.repeat){guidebook.open();return}
 if(/^Digit[123]$/.test(e.code)){jump(+e.code.slice(-1)-1);return}
 if(!draw)return;
 if(e.code==='KeyR'){go(0);return}
 if(/^(Arrow(Left|Up|Right|Down)|Key[WASDEQ]|Shift(Left|Right)|Equal|Minus)$/.test(e.code)){
   e.preventDefault();if(!e.repeat){keys.add(e.code);request()}
 }
};
window.onkeyup=e=>{keys.delete(e.code)};
window.onblur=stop;document.onvisibilitychange=stop;window.onresize=request;
$('#walk').onclick=()=>change(false);$('#fly').onclick=()=>change(true);$('#home').onclick=()=>go(0);
$('#help').onclick=()=>{stop();$('#guide').showModal()};$('#dismiss').onclick=()=>$('#guide').close();
function showContribution(){
 if(busy||!draw)return;
 stop();
 if($('#guide').open)$('#guide').close();
 const [key,label]=places[lastLabel]||['','自由漫游'];
 const near=names[active]+' · '+label;
 const url='https://scut.bbroot.com/#'+slugs[active]+(key?'/'+key:'');
 const bearing=(Math.round(yaw*180/Math.PI)%360+360)%360;
 const direction=['北','东北','东','东南','南','西南','西','西北'][Math.round(bearing/45)%8];
 const view=(air?'鸟瞰':'步行')+'，模型朝向'+direction+'（'+bearing+'°）';
 const coords=[x,y,z].map(v=>v.toFixed(2)).join(', ');
 $('#place-info').textContent=near+'　'+view;
 const body=['**所在校区和附近地标**　'+near,url,'漫游位置（模型内）　'+coords+'　'+view,'','**实景中这里是什么样的？**','','','**参考照片或链接（选填）**','<!-- 请只分享自己拍摄或获授权的照片，遮住个人信息。 -->'].join('\n');
 const query=new URLSearchParams({title:'【地标】'+near+'　',body});
 $('#send-place').href='https://github.com/Geezer565/scut-campus-walk/issues/new?'+query;
 $('#participate').showModal();
}
$('#contribute').onclick=$('#guide-contribute').onclick=showContribution;
$('#leave-join').onclick=()=>$('#participate').close();
const albums=[
 [["twelve", "十二号楼", 2019, "十二号楼与日晷", "SCUT_Building_No._12.jpg"], ["mottoname", "校训石", 2020, "校训石与励吾楼", "SCUT_New_Motto_Stone.jpg"], ["island", "金银岛", 2019, "西湖金银岛与湖中亭", "SCUT_Treasure_Island.jpg"]],
 [["stone", "校名石", 2016, "正南门校名石", "SCUT_University_Town_Campus_Namestone.jpg"], ["town0", "中心广场", 2022, "中心广场与图书馆", "华南理工大学大学城校区中心广场_20220212.jpg"], ["town5", "韵湖", 2017, "教学区湖畔的黄昏", "SCUT_Lake_at_dusk.jpg"]],
 [["namewall", "校名墙", 2022, "南门校名墙", "SCUT_GZIC_South_Entrance_20220918-2.jpg"], ["gzic0", "礼仪广场", 2022, "从南门望向校园中轴线", "SCUT_GZIC_South_Entrance_20220918-1.jpg"], ["gzic2", "E3 图书馆", 2022, "建设中的 E3 图书馆", "SCUT_GZIC_E3_20220227.jpg"]]
];
const photoURL=key=>'photos/'+key+'.jpg';
const viewURL=key=>'views/'+key+'.jpg';
const album=$('#album');
$('#photos').onclick=()=>{
 stop();
 const photos=albums[active],choices=$('#album .choices'),campus=active;
 $('#album-title').textContent=names[campus]+' · 实景对照';
 const select=i=>{
   const [key,label,year,desc,file]=photos[i];
   $('#photo').alt=desc;
   $('#photo').src=photoURL(key);
   $('#year').textContent=year+' 年实景';
   $('#rendered').src=viewURL(key);
   $('#rendered').alt=label+'三维漫游截图';
   $('#photo-desc').textContent=desc+' · 两幅画面的取景角度可能不同';
   $('#photo-source').textContent='Tim Wu 摄于 '+year+' 年 ↗';
   $('#photo-source').href='https://commons.wikimedia.org/wiki/File:'+file;
   [...choices.children].forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
   $('#visit').textContent='去漫游里看'+label+' →';
   $('#visit').onclick=()=>{album.close();jump(campus,key,guidebook.isStop(key))};
 };
 choices.replaceChildren(...photos.map(([,label],i)=>{
   const b=document.createElement('button');b.textContent=label;b.onclick=()=>select(i);return b;
 }));
 select(Math.max(0,photos.findIndex(([key])=>key===places[lastLabel]?.[0])));
 album.showModal();
};
$('#blender').onclick=()=>{
 stop();
 document.querySelectorAll('#models .file').forEach((link,i)=>{
   const img=link.querySelector('img');
   if(!img.src)img.src=thumbnail(img.dataset.photo);
   link.setAttribute('aria-current',String(i===active));
 });
 $('#models').showModal();
};
$('#toggle').onclick=()=>$('#toggle').setAttribute('aria-expanded',String(!document.body.classList.toggle('clean')));
if(!document.fullscreenEnabled)$('#full').hidden=true;
$('#full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();
nav.onwheel=e=>{if(nav.scrollWidth>nav.clientWidth&&Math.abs(e.deltaY)>Math.abs(e.deltaX)){e.preventDefault();nav.scrollLeft+=e.deltaY}};
function failure(){
 stop();$('#load').hidden=false;$('progress').hidden=true;$('#retry').hidden=false;
 $('#msg').textContent='未能加载校园。请检查网络，或用开启图形加速的新版浏览器打开。'
}
$('#retry').onclick=()=>location.reload();
async function data(id,meta){
 const packed=$('#offline'+id);
 if(packed){
   $('progress').value=60;
   const str=packed.textContent;
   return Uint8Array.fromBase64?Uint8Array.fromBase64(str):Uint8Array.from(atob(str),c=>c.charCodeAt(0))
 }
 let n=0;
 const parts=await Promise.all(partsByArea[id].map(async url=>{
   const r=await fetch(url+(id===0?'?v=107':'?v=105'));if(!r.ok)throw Error(url);
   const reader=r.body.getReader(),blocks=[];
   while(true){
     const {done,value}=await reader.read();if(done)break;
     n+=value.byteLength;blocks.push(value);$('progress').value=n/meta.total*93
   }
   return new Blob(blocks)
 }));
 if(n!==meta.total)throw Error('模型尚未下载完整');
 return new Blob(parts)
}

canvas.addEventListener('webglcontextlost',e=>{e.preventDefault();failure()});
async function jump(id,place,guided=false){
 if(busy||id<0||id>2)return;
 if($('#atlas').open)$('#atlas').close();
 const index=Math.max(0,tours[id].findIndex(([key])=>key===place));
 if(active===id){go(index,guided);return}
 busy=true;stop();clearTimeout(settle);cancelAnimationFrame(raf);raf=0;
 $('#tour').inert=true;$('#starts').hidden=true;$('progress').hidden=false;
 $('#load').hidden=false;$('progress').value=0;
 $('#msg').textContent='正在前往'+names[id];
 if(draw){draw.release();draw=null;blocked=null}
 try{
   const raw=await data(id,areas[id]);$('progress').value=95;
   draw=await renderer(canvas,raw,areas[id]);
   active=id;places=tours[id];lastLabel=-2;
   campuses.forEach((b,j)=>b.setAttribute('aria-pressed',String(active===j)));
   landmarks();go(index,guided);$('progress').value=100;
   await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
   $('#load').hidden=true;$('#tour').inert=false;instructions()
 }catch(e){console.error(e);failure()}finally{busy=false}
}
campuses.forEach((b,i)=>b.onclick=()=>jump(i));
const guidebook=createGuide();
function openRoute(){
 const [campus,place]=location.hash.slice(1).split('/');
 const id=slugs.indexOf(campus);
 jump(Math.max(0,id),id<0?undefined:place);
}
window.addEventListener('hashchange',openRoute);
if(location.hash)openRoute();
else document.querySelectorAll('#starts button').forEach((b,i)=>{
 const image=b.querySelector('img');
 image.src=thumbnail(image.dataset.cover);
 b.onclick=()=>jump(i);
});
