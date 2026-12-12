'use strict';

function createGuide(){
 const atlas=$('#atlas'),map=$('#atlas-map'),base=$('#base-map'),markers=$('#markers');
 const search=$('#search'),matches=$('#matches'),locationPin=$('#location');
 const areaTabs=[...document.querySelectorAll('#areas button')];
 const itinerary=$('#itinerary'),next=$('#next-stop'),back=$('#back-stop');
 const routes=[
  [
   ['南门到十二号楼','steps',[
    ['gate','从校名石旁望向林荫道。'],
    ['avenue','沿树荫往前走，留意路边的单车。'],
    ['zhongshan','看花坛中央的中山像和石座。'],
    ['hall','抬头看看一号楼的红墙与屋檐。'],
    ['steps','沿扶手拾级而上，试着回头看。'],
    ['hilltop','面前是 23 号楼，转身看 22 号楼，沿右手边的小路去清清文理楼。'],
    ['sundial','从空中看日晷台四面的台阶。'],
    ['twelve','走近正门，找找门上的楼名。']
   ]],
   ['东湖到金银岛','island',[
    ['lake','站在湖边，转身看看两岸的树。'],
    ['mottoname','从校训石前抬头看励吾楼。'],
    ['tower','退后几步，看看楼顶的轮廓。'],
    ['arch','走到石拱桥的最高处看西湖。'],
    ['island','沿着水上小桥走进湖中亭。']
   ]]
  ],[
   ['沿中轴去图书馆','town0',[
    ['town1','从正南门往校园里看。'],
    ['stone','近看石面上的校名题字。'],
    ['town2','沿两排棕榈树走向中心广场。'],
    ['town0','绕着圆形草坪看图书馆的弧线。'],
    ['town3','走上台阶，回望来时的大道。'],
    ['westtower','抬头看西塔上的竖排题字。']
   ]],
   ['韵湖与琴湖','boxue',[
    ['town6','先看看大讲堂入口的题字。'],
    ['town4','从 A1 教学楼旁转向湖边。'],
    ['town5','顺着水岸找一找博学桥。'],
    ['boxue','在桥上转一圈，看两岸的教学楼。'],
    ['qinhu','沿岸边的小路再走一段。']
   ]]
  ],[
   ['红砖与拱廊','gzic3',[
    ['gzic1','从南门远望校园中轴线。'],
    ['namewall','走近红砖墙上的校名。'],
    ['crest','看看砖墙上校徽的细节。'],
    ['gzic0','从广场看图书馆舒展的两翼。'],
    ['gzic2','走上台阶，看看入口的挑檐。'],
    ['gzic3','穿过拱门，看看光影的变化。']
   ]],
   ['过桥看圆庭','e5court',[
    ['gzic4','从曲水步桥望向北岸。'],
    ['gzic5','沿花园的岸线看看两侧的步桥。'],
    ['eastbridge','试着从东侧步桥走到对岸。'],
    ['gzic6','从双创中心前看两侧的玻璃连廊。'],
    ['e5court','从上方看圆形庭院和周围的楼群。']
   ]]
  ]
 ];
 const aliases={
  hilltop:'百步梯顶 日晷广场 22号楼 23号楼 24号楼 37号楼 清清文理楼 工商管理学院 工管',
  wstone:'南门校名石',inscribed:'石碑 碑文',zhixin:'知新园',hall:'1号楼',hallmark:'1号楼 校训',
  zhongshan:'中山广场 孙中山',steps:'百步梯 100步梯',twelve:'12号楼',island:'西湖 金银岛',arch:'西湖 石拱桥',
  tower:'励吾科技楼',mottoname:'励吾楼',town5:'人工湖',stone:'正南门题字',
  boxue:'韵湖',namewall:'南门题字',gzic6:'E5',e5court:'E5 双创中心',gzic4:'曲水桥'
 };
 const normalize=s=>s.normalize('NFKC').toLowerCase().replace(/\s+/g,'');
 const entries=tours.flatMap((places,id)=>places.map(([key,label,x,y],index)=>({
  key,label,x,y,id,index,photo:albums[id].some(p=>p[0]===key),
  terms:[...(aliases[key]||'').split(' '),key].filter(Boolean).map(normalize)
 })));
 let campus,trip=null,tripCampus,step=0,target;
 const bearing=$('#next-stop svg'),distance=$('#distance');
 function orient(){
  if(!target)return;
  const dx=target[2]-x,dy=target[3]-y,d=Math.round(Math.hypot(dx,dy));
  const text=d<4?'就在附近':'约 '+d+' 米';
  if(distance.textContent!==text)distance.textContent=text;
  bearing.style.transform='rotate('+(Math.atan2(dx,dy)-yaw)+'rad)';
  bearing.style.visibility=d<4?'hidden':'visible';
 }
 function end(){
  if(!trip)return;
  trip=null;
  target=null;
  document.body.classList.remove('guiding');
  itinerary.hidden=true;
  tabs[lastLabel]?.scrollIntoView({block:'nearest',inline:'nearest'});
 }
 function visit(id,key,guided=false){
  if(atlas.open)atlas.close();
  jump(id,key,guided);
 }
 function stopAt(i){
  if(!trip||busy)return;
  const [title,,stops]=trip;
  step=i;
  const [key,note]=stops[i],place=k=>tours[tripCampus].find(p=>p[0]===k);
  $('#stage').textContent=title+' · '+(i+1)+' / '+stops.length;
  $('#stop-name').textContent=place(key)[1];
  $('#detail').textContent=note;
  back.disabled=i===0;
  target=stops[i+1]&&place(stops[i+1][0]);
  $('#destination').textContent=target?'下一站 · '+target[1]:'完成游览 ✓';
  distance.hidden=!target;
  bearing.style.display=target?'':'none';
  next.title=target?'箭头指向下一个观景点，距离为模型内直线距离。点击直接前往。':'结束路线，继续自由漫游';
  document.body.classList.add('guiding');
  itinerary.hidden=false;
  visit(tripCampus,key,true);
 }
 back.onclick=()=>stopAt(step-1);
 next.onclick=()=>step+1<trip[2].length?stopAt(step+1):end();
 $('#end-trip').onclick=end;

 function button(key,label,detail,action){
  const b=document.createElement('button'),img=new Image(),s=document.createElement('span'),small=document.createElement('small');
  img.alt='';img.src=thumbnail(key);
  s.textContent=label;
  if(detail){small.textContent=detail;s.append(small)}
  b.append(img,s);b.onclick=action;
  return b;
 }
 function list(){
  const q=normalize(search.value).replace('校区','').replace(/^国际/,'广州国际');
  const area=names.findIndex(n=>q.startsWith(n.slice(0,-2)));
  const term=area<0?q:q.slice(names[area].length-2);
  const rank=p=>normalize(p.label)===term?0:p.terms.includes(term)?1:normalize(p.label).includes(term)?2:3;
  const hits=q?entries.filter(p=>(area<0||area===p.id)&&(rank(p)<3||p.terms.some(t=>t.includes(term))))
    .sort((a,b)=>rank(a)-rank(b)):entries.filter(p=>p.id===campus);
  $('#trips').hidden=!!q;
  atlas.classList.toggle('searching',!!q);
  $('#result-title').textContent=(q?'三校区搜索结果':names[campus])+' · '+hits.length+' 个视角';
  matches.replaceChildren(...hits.map(p=>{
   const here=active===p.id&&lastLabel===p.index;
   const b=button(p.key,p.label,[q?names[p.id]:'',here?'当前位置':'',p.photo?'有实景对照':'',p.index===tours[p.id].length-1?'全景':''].filter(Boolean).join(' · '),()=>visit(p.id,p.key));
   b.setAttribute('aria-current',String(here));
   return b;
  }));
  if(!hits.length){
   const note=document.createElement('p');
   note.textContent='没找到这个地点。试试“南门”“图书馆”或“运动场”。';
   matches.append(note);
  }
  $('#results').scrollTop=0;
 }
 search.oninput=list;
 search.onkeydown=e=>{
  if(e.isComposing)return;
  if(e.key==='Enter'&&search.value.trim())matches.querySelector('button')?.click();
  if(e.key==='Escape'&&search.value){e.preventDefault();search.value='';list()}
 };

 // Origins in tools/maps.py. The Y axis points into campus, not true north.
 const maps=[
  [-1100,2300,1800,2800,-315,323,1200,1070,'gate twelve island tower hall field lake north steps zhongshan arch avenue'],
  [-600,1100,1600,1600,155,312,1200,1230,'town0 town1 town5 qinhu town7 town3 town6 town4 town2 boxue'],
  [-1000,1200,1600,1600,-120,420,1080,1070,'gzic1 gzic2 gzic3 gzic6 gzic7 gzic4 gzic0 eastbridge e5court']
 ];
 const mapURL=key=>'maps/'+key+'.webp?v=107';
 let cx,cy,scale,minScale,labels=[];
 function insideMap(){
  const [left,top,w,h]=maps[campus];
  return active===campus&&z<=650&&x>=left&&x<=left+w&&y<=top&&y>=top-h;
 }
 function drawMap(){
  if(!atlas.open)return;
  const [left,top,w,h]=maps[campus],W=map.clientWidth,H=map.clientHeight;
  if(!H||!W)return;
  cx=clamp(cx,left+Math.min(w/2,W*.32/scale),left+w-Math.min(w/2,W*.32/scale));
  cy=clamp(cy,top-h+Math.min(h/2,H*.32/scale),top-Math.min(h/2,H*.32/scale));
  const px=a=>Math.round(W/2+(a-cx)*scale),py=b=>Math.round(H/2+(cy-b)*scale);
  const position=(el,u,v)=>{el.style.left=u+'px';el.style.top=v+'px'};
  position(base,px(left),py(top));
  base.style.width=w*scale+'px';base.style.height=h*scale+'px';
  const taken=[[W-59,H-137,W,H],[0,H-24,210,H]];
  locationPin.hidden=!insideMap();
  if(!locationPin.hidden){
   const u=px(x),v=py(y);
   position(locationPin,u,v);locationPin.style.transform='rotate('+yaw+'rad)';
   taken.push([u-15,v-15,u+15,v+15]);
  }
  for(const {p,b} of labels){
   const u=px(p.x),v=py(p.y),width=b.offsetWidth,height=b.offsetHeight;
   let visible=false;
   if(u>=8&&u<=W-8&&v>16&&v<H-16){
    const near=!locationPin.hidden&&Math.hypot(x-p.x,y-p.y)*scale<15;
    const d=near?21:10;
    for(const west of [u>W*.62,u<=W*.62]){
     const l=west?u-d-width:u+d,r=l+width,t=v-height/2;
     const a=west?l:u-7,c=west?u+7:r;
     if(l<5||r>W-5||taken.some(([L,T,R,B],i)=>!(near&&i===2)&&a<R+4&&c>L-4&&t<B+5&&t+height>T-5))continue;
     taken.push([a,t,c,t+height]);
     b.classList.toggle('west',west);
     b.classList.toggle('near',near);
     position(b,l,t);visible=true;break;
    }
   }
   b.style.visibility=visible?'visible':'hidden';
  }
  $('#closer').disabled=scale>=minScale*20;
  $('#farther').disabled=scale<=minScale;
 }
 function resetMap(){
  if(!atlas.open||!map.clientHeight)return;
  const [,,w,h,u,v,fw,fh]=maps[campus],W=map.clientWidth,H=map.clientHeight;
  minScale=Math.min(W/w,H/h);
  scale=Math.max(minScale,Math.min((W-38)/fw,(H-58)/fh));
  cx=u;cy=v;
  if(insideMap()){
   const rx=W*.37/scale,ry=H*.36/scale;
   cx=clamp(cx,x-rx,x+rx);cy=clamp(cy,y-ry,y+ry);
  }
  drawMap();
 }
 function zoom(factor,u=map.clientWidth/2,v=map.clientHeight/2){
  const old=scale;
  scale=clamp(old*factor,minScale,minScale*20);
  cx+=(u-map.clientWidth/2)*(1/old-1/scale);
  cy-=(v-map.clientHeight/2)*(1/old-1/scale);
  drawMap();
 }
 $('#closer').onclick=()=>zoom(1.65);
 $('#farther').onclick=()=>zoom(1/1.65);
 $('#recenter').onclick=resetMap;
 map.onwheel=e=>{
  e.preventDefault();
  const box=map.getBoundingClientRect();
  zoom(Math.exp(clamp(-e.deltaY*.003,-.6,.6)),e.clientX-box.left,e.clientY-box.top);
 };
 const fingers=new Map();
 map.onpointerdown=e=>{
  if(e.button||e.target.closest('button,a'))return;
  map.setPointerCapture(e.pointerId);
  fingers.set(e.pointerId,[e.clientX,e.clientY]);
 };
 map.onpointermove=e=>{
  if(!fingers.has(e.pointerId))return;
  const [a,b]=fingers.get(e.pointerId),u=e.clientX,v=e.clientY;
  fingers.set(e.pointerId,[u,v]);
  if(fingers.size===2){
   const [m,n]=fingers.get([...fingers.keys()].find(id=>id!==e.pointerId));
   const box=map.getBoundingClientRect();
   zoom(Math.hypot(u-m,v-n)/Math.max(1,Math.hypot(a-m,b-n)),m-box.left,n-box.top);
  }else{
   cx-=(u-a)/scale;cy+=(v-b)/scale;drawMap();
  }
 };
 map.onlostpointercapture=map.onpointerup=map.onpointercancel=e=>fingers.delete(e.pointerId);
 new ResizeObserver(resetMap).observe(map);

 function showArea(id){
  campus=id;search.value='';
  areaTabs.forEach((b,i)=>b.setAttribute('aria-pressed',String(id===i)));
  base.alt=names[id]+'模型导览图';base.src=mapURL(slugs[id]);
  const order=maps[id][8].split(' ');
  const rank=p=>active===id&&lastLabel===p.index?-1:order.includes(p.key)?order.indexOf(p.key):100;
  labels=entries.filter(p=>p.id===id&&p.index<tours[id].length-1).sort((a,b)=>rank(a)-rank(b)).map(p=>{
   const b=document.createElement('button');
   b.textContent=p.label;b.onclick=()=>visit(p.id,p.key);
   b.setAttribute('aria-current',String(rank(p)===-1));
   return {p,b};
  });
  markers.replaceChildren(...labels.map(l=>l.b));
  $('#routes').replaceChildren(...routes[id].map(route=>{
   const [title,key,stops]=route;
   const b=button(key,title,stops.length+' 站　出发 →',()=>{
    tripCampus=id;trip=route;stopAt(0);
   });
   b.title=stops.map(([k])=>tours[id].find(p=>p[0]===k)[1]).join(' → ');
   return b;
  }));
  list();resetMap();
 }
 function open(){
  if(busy||atlas.open)return;
  stop();
  atlas.showModal();
  showArea(Math.max(0,active));
 }
 areaTabs.forEach((b,i)=>b.onclick=()=>showArea(i));
 $('#atlas-start').onclick=$('#atlas-open').onclick=open;
 return {open,end,orient,isStop:key=>trip?.[2][step][0]===key};
}
