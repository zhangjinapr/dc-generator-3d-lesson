from pathlib import Path
import base64
root=Path(__file__).resolve().parent
page=r'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>直流发电机 · 3D交互课件</title>
<style>
:root{color-scheme:dark;--bg:#080c12;--panel:#111923;--line:#273341;--text:#eef3f8;--muted:#9eafbf;--yellow:#ffd654;--cyan:#68dfd1}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font-family:"Microsoft YaHei",system-ui,sans-serif}button,input,select{font:inherit}button{background:#1a2633;color:var(--text);border:1px solid #354556;border-radius:7px;padding:10px 14px;cursor:pointer}button:hover{background:#283b4d}button:focus-visible,input:focus-visible{outline:2px solid var(--yellow);outline-offset:3px}button.active{border-color:var(--cyan);color:var(--cyan);background:#16302f}header{height:85px;display:flex;align-items:center;justify-content:space-between;padding:0 28px;border-bottom:1px solid var(--line)}h1{margin:0;font-size:28px;letter-spacing:2px}header p{margin:5px 0 0;color:var(--muted);font-size:13px}.header-actions{display:flex;gap:8px}main{display:grid;grid-template-columns:minmax(0,1fr) 310px;height:calc(100vh - 85px);min-height:0}.stage{position:relative;min-width:0;display:flex;flex-direction:column;min-height:0}.scene{position:relative;flex:1;min-height:0;overflow:hidden;background:#06090e}#view{width:100%;height:100%;display:block;touch-action:none}.caption{position:absolute;top:20px;left:25px;color:#9eafbf;font-size:14px;pointer-events:none}.legend{position:absolute;bottom:20px;left:25px;display:flex;gap:20px;flex-wrap:wrap;font-size:14px;color:var(--muted);pointer-events:none}.legend b{display:inline-block;width:18px;height:3px;vertical-align:middle;margin-right:7px}.angle-badge{position:absolute;right:22px;top:20px;color:var(--yellow);font-size:25px;pointer-events:none}.controls{border-top:1px solid var(--line);padding:16px 24px 18px;background:#0e151e}.row{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.row+.row{margin-top:13px}#play{background:var(--cyan);color:#073a35;border-color:var(--cyan);min-width:120px;font-weight:700}.progress{flex:1;min-width:160px;accent-color:var(--yellow)}.small{color:var(--muted);font-size:13px}.speed{width:100px;accent-color:var(--cyan)}aside{background:var(--panel);border-left:1px solid var(--line);padding:18px 22px;overflow-y:auto}h2{margin:0 0 12px;font-size:19px}h3{font-size:16px;margin:22px 0 12px}.switch{display:flex;gap:11px;align-items:center;margin:8px 0;font-size:15px;cursor:pointer}.switch input{width:18px;height:18px;accent-color:var(--cyan)}.switch em{font-family:Georgia,serif;color:var(--yellow);font-size:20px}.section{border-top:1px solid var(--line);margin-top:16px;padding-top:14px}#chart{width:100%;height:130px;background:#0a1119;border-radius:5px}.chart-label{color:#9eafbf;font-size:12px;line-height:1.6;margin-top:7px}.formula{line-height:1.8;font-size:16px}.formula b{color:var(--cyan)}.explanation{font-size:13px;color:var(--muted);line-height:1.8}.hide{display:none!important}body.focus main{grid-template-columns:minmax(0,1fr) 310px}body.focus aside{display:flex}body.focus aside>div:not(#chartPanel){display:none}body.focus header p{display:none}.key{color:var(--cyan)}.error{position:absolute;inset:0;display:grid;place-content:center;text-align:center;padding:25px;font-size:18px;background:#101722}.phone{display:none}@media(min-width:1000px){.scene{height:calc(100vh - 240px)}}@media(max-width:900px){main{grid-template-columns:1fr;height:auto}aside{border-left:0;border-top:1px solid var(--line);display:grid;grid-template-columns:1fr 1fr;gap:25px}.section{margin-top:0}header{padding:12px 18px;height:auto;gap:15px}h1{font-size:23px}.scene{height:58vh;min-height:360px}.controls{padding:14px}header p{display:none}.header-actions button{font-size:13px;padding:9px}}@media(max-width:540px){aside{display:block}aside .section{margin-top:20px}.caption{font-size:12px;left:12px}.legend{left:12px;gap:10px;font-size:12px}.header-actions{gap:4px}h1{font-size:19px;letter-spacing:0}#focus{display:none}.angle-badge{font-size:20px;right:12px}.row button{padding:9px 11px;font-size:14px}}

.viewport-wrap{position:absolute;inset:0 0 0 230px}.projections{position:absolute;left:18px;top:53px;bottom:48px;width:205px;display:flex;flex-direction:column;gap:12px}.projection{flex:1;min-height:0;background:#0b131dde;border:1px solid #283846;border-radius:6px;overflow:hidden;display:flex;flex-direction:column}.projection h3{font-size:13px;font-weight:500;color:#b7c9d9;margin:0;padding:8px 10px;border-bottom:1px solid #22303e}.projection canvas{width:100%;flex:1;min-height:0;display:block}.ring-note{position:absolute;left:250px;bottom:44px;color:#9eafbf;font-size:12px;pointer-events:none}.formula b{color:#ff5265}@media(max-width:900px){.viewport-wrap{left:190px}.projections{left:12px;width:170px}.scene{min-height:420px}.ring-note{left:205px}}@media(max-width:540px){.scene{min-height:600px;height:75vh}.viewport-wrap{inset:0 0 190px 0}.projections{left:12px;right:12px;top:auto;bottom:42px;width:auto;height:150px;flex-direction:row;gap:8px}.projection{width:50%}.ring-note{display:none}.legend{bottom:13px}.projection h3{font-size:12px;padding:6px}}

.watermark{position:absolute;right:22px;bottom:66px;font-size:26px;font-weight:700;letter-spacing:3px;color:rgba(224,237,247,.32);pointer-events:none;user-select:none;z-index:3;text-shadow:0 1px 3px #06090e}@media(max-width:540px){.watermark{right:16px;bottom:205px;font-size:21px}}
.contact-footer{border-top:1px solid #273341;background:#0e151e;padding:30px 24px 34px;text-align:center}.contact-footer h2{font-size:20px;margin:0 0 24px;letter-spacing:2px}.qr-pair{display:flex;justify-content:center;gap:64px;flex-wrap:wrap}.qr-item{margin:0}.qr-item img{display:block;width:210px;height:210px;object-fit:contain;background:white;border:8px solid white;border-radius:5px}.qr-item figcaption{font-size:16px;margin-top:14px;color:#e4edf5;line-height:1.8}@media(max-width:540px){.contact-footer{padding:26px 12px}.qr-pair{gap:24px}.qr-item img{width:148px;height:148px;border-width:6px}.qr-item figcaption{font-size:14px}}

.viewport-wrap{display:flex;flex-direction:column}.viewport-wrap #view{flex:1;min-height:0;height:0}aside{display:flex;flex-direction:column;gap:0}.chart-panel{flex:none;width:100%;height:170px;margin:0 0 22px;background:#0a1119;border:1px solid #233341;border-radius:5px;padding:7px 8px}.chart-title{font-size:14px;color:#e6edf4;text-align:center;height:22px;white-space:nowrap}.chart-title span{font-size:12px;color:#9eafbf;margin-left:8px}.chart-panel #chart{height:133px;background:transparent}#view.dragging{cursor:grabbing}@media(max-width:900px){body.focus main{grid-template-columns:1fr}aside{display:flex;max-width:none}.chart-panel{max-width:440px;align-self:center}}@media(max-width:540px){.chart-panel{height:170px;margin:0 0 22px}.chart-panel #chart{height:133px}.scene{min-height:680px}}
.speed-control{display:inline-flex;align-items:center;gap:8px}.mobile-gesture{display:none}@media(max-width:540px){.desktop-gesture{display:none}.mobile-gesture{display:inline}.scene{flex:none;height:clamp(500px,72svh,620px);min-height:500px}.controls .row button{min-height:44px}.switch{min-height:38px}.controls .row{gap:8px}.controls{padding:12px}.speed{width:90px}aside{padding:18px 16px}.chart-panel{max-width:440px}}
.wave-hint{font-size:11px;color:#9eafbf;text-align:center;height:15px}.chart-panel{height:227px}.chart-panel #chart{height:172px}.comm-panel{border:1px solid #233341;background:#0a1119;border-radius:6px;padding:8px;margin-bottom:20px}.comm-panel h3{margin:0 0 2px;text-align:center;font-size:14px}.comm-panel canvas{display:block;width:100%;height:165px}.comm-panel p{margin:2px 0 0;font-size:12px;color:#9eafbf;text-align:center}.ring-note{max-width:65%;font-size:12px}body.focus aside{display:flex;flex-direction:column}body.focus aside>.comm-panel{display:block}@media(max-width:540px){.wave-hint{font-size:11px;color:#9eafbf;text-align:center;height:15px}.chart-panel{height:227px}.chart-panel #chart{height:172px}.comm-panel{width:100%;max-width:440px;align-self:center}}
</style></head><body>
<header><div><h1>直流发电机</h1><p>旋转线圈 · 换向器 · 脉动直流</p></div><div class="header-actions"><button id="focus">专注演示</button><button id="fullscreen">全屏</button></div></header>
<main><section class="stage"><div class="scene" id="scene"><div class="viewport-wrap" id="viewportWrap"><canvas id="view" aria-label="可旋转的直流发电机三维模型"></canvas></div><div class="projections"><div class="projection"><h3>实时正视图（沿转轴观察）</h3><canvas id="frontProjection" aria-label="转子实时正视图"></canvas></div><div class="projection"><h3>实时俯视图</h3><canvas id="topProjection" aria-label="转子实时俯视图"></canvas></div></div><div class="ring-note" id="ringNote">两半环随线圈转动 · 电刷静止</div><div class="watermark">张专注物理</div><div class="caption"><span class="desktop-gesture">左键旋转 · 右键平移发电机 · 滚轮缩放</span><span class="mobile-gesture">单指旋转 · 双指缩放</span></div><div class="angle-badge" id="angleBadge">θ = 0°</div><div class="legend"><span><b style="background:#c3d0da"></b>磁场 B：N → S</span><span id="vLegend" class="hide"><b style="background:#ffd654"></b>瞬时速度 v</span><span id="iLegend" class="hide"><b style="background:#ff5265"></b>感应电流 i</span></div></div>
<div class="controls"><div class="row"><button id="play">开始转动</button><button id="step">前进 15°</button><button id="reset">复位</button><span class="speed-control"><label class="small" for="speed">转速</label><input class="speed" id="speed" type="range" min="0.2" max="2" step="0.1" value="1.0"><span class="small" id="speedLabel">1.0×</span></span><button id="reverse">反向转动</button></div><div class="row"><span class="small">转角 θ</span><input class="progress" type="range" id="angle" min="0" max="360" step="0.1" value="0" aria-label="转角"><span class="small" id="angleLabel">0°</span></div><div class="row" id="positions"><button data-angle="0">0° 中性面</button><button data-angle="90">90° 最大</button><button data-angle="180">180° 中性面</button><button data-angle="270">270° 再次最大</button><span style="flex:1"></span><button id="front">俯视</button><button id="end">沿轴观察</button><button id="perspective">立体视角</button></div></div></section>
<aside><div id="chartPanel" class="chart-panel"><div class="chart-title">外电路电流图像</div><div class="wave-hint">脉动直流 · 理想换向</div><canvas id="chart" aria-label="外电路脉动直流随转角变化曲线"></canvas></div><div class="comm-panel"><h3>换向器近看（沿轴观察）</h3><canvas id="commView" aria-label="两半环和固定电刷的实时接触关系"></canvas><p>两半环互相绝缘 · 两电刷固定不动</p></div><div><h2>演示选项</h2><label class="switch"><input id="autoRotate" type="checkbox">自动旋转</label><label class="switch"><input id="showV" type="checkbox">显示速度 <em>v</em></label><label class="switch"><input id="showI" type="checkbox" checked>显示电流 <em style="color:#ff5265">i</em></label><label class="switch"><input id="showNeutral" type="checkbox">中性面</label><label class="switch"><input id="showB" type="checkbox" checked>显示磁感线</label><label class="switch"><input id="showLabels" type="checkbox" checked>显示结构标注</label><label class="switch"><input id="fade" type="checkbox" checked>磁极半透明</label><label class="switch"><input id="showGrid" type="checkbox" checked>显示地面网格</label><label class="switch"><input id="showExplain" type="checkbox" checked>显示讲解</label></div>
<div id="explain" class="section"><details><summary style="cursor:pointer;color:#9eafbf;font-size:14px">原理与操作帮助</summary><p class="explanation">线圈中的感应电流每半周改变方向。换向器由两个相互绝缘的金属半环组成，分别连接线圈两端，每半周交换与电刷的接触，使外电路电流保持同一方向。</p><p class="explanation">这是单线圈直流发电机：输出为脉动直流，方向不变，大小周期变化，并非恒定电流。反转时外电路电流的方向也反转。图像忽略窄绝缘缝造成的短暂断流；缝隙正对电刷时不显示电流箭头。</p><p class="explanation">红、蓝色只用于区分两片金属半环。θ 为线圈法线与磁场的夹角。⊙ 朝向观察者，⊗ 远离观察者。<br>手机：单指旋转 · 双指缩放。<br>电脑：左键旋转 · 右键平移发电机 · 滚轮缩放。<br>空格：播放/暂停；← / →：步进；F：全屏。</p></details></div></aside></main>
<footer class="contact-footer" id="contactFooter"><h2>张专注物理</h2><div class="qr-pair"><figure class="qr-item"><img src="data:image/png;base64,__WECHAT_CONTACT__" alt="张专注物理微信联系二维码" width="210" height="210"><figcaption>获取更多课件和资料<br>可微信扫码添加好友</figcaption></figure><figure class="qr-item"><img src="data:image/png;base64,__WECHAT_DONATE__" alt="张专注物理微信收款二维码" width="210" height="210"><figcaption>如果这份课件帮助到了你<br>欢迎打赏</figcaption></figure></div></footer>
<script>/*THREE_BUNDLE*/</script>
<script>
'use strict';
const $=s=>document.getElementById(s),T=THREE;
const S={angle:0,playing:false,speed:1.0,dir:1,yaw:.55,pitch:.28,distance:8.5,last:0};
const scene=new T.Scene();scene.background=new T.Color('#06090e');
const camera=new T.PerspectiveCamera(38,1,.1,100);
let renderer;
try{renderer=new T.WebGLRenderer({canvas:$('view'),antialias:true});renderer.setPixelRatio(Math.min(devicePixelRatio,2));}catch(e){$('scene').insertAdjacentHTML('beforeend','<div class="error">此浏览器未启用 WebGL。<br>请使用 Chrome 或 Edge 打开此文件，并启用硬件加速。</div>');throw e;}
renderer.outputColorSpace=T.SRGBColorSpace;
scene.add(new T.AmbientLight(0xffffff,1.5));const light=new T.DirectionalLight(0xffffff,2.6);light.position.set(-3,6,8);scene.add(light);const fill=new T.DirectionalLight(0x609cff,1);fill.position.set(4,1,-4);scene.add(fill);

// Continuous world-space grid; its 2 km extent is beyond every permitted camera view.
const ground=new T.Mesh(new T.PlaneGeometry(2000,2000),new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,extensions:{derivatives:true},vertexShader:`varying vec3 worldPos;void main(){vec4 w=modelMatrix*vec4(position,1.0);worldPos=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`,fragmentShader:`varying vec3 worldPos;void main(){vec2 p=worldPos.xz;vec2 fw=max(fwidth(p),vec2(0.0001));vec2 g=abs(fract(p-0.5)-0.5)/fw;float small=1.0-min(min(g.x,g.y),1.0);vec2 b=abs(fract(p/5.0-0.5)-0.5)/(fw/5.0);float major=1.0-min(min(b.x,b.y),1.0);float fade=1.0-smoothstep(12.0,80.0,length(worldPos-cameraPosition));float a=(small*0.15+major*0.24)*fade;gl_FragColor=vec4(0.27,0.39,0.49,a);}`}));ground.rotation.x=-Math.PI/2;ground.position.y=-2.4;ground.renderOrder=-1;scene.add(ground);
const root=new T.Group();scene.add(root);const rotor=new T.Group();root.add(rotor);const field=new T.Group();root.add(field);const vGroup=new T.Group();root.add(vGroup);const iGroup=new T.Group();root.add(iGroup);const labels=[];const magnetMats=[];
const vec=a=>new T.Vector3(...a),white=0xe5ebf0,yellow=0xffd654,cyan=0xff5265;
function mat(color,extra={}){return new T.MeshStandardMaterial({color,roughness:.38,metalness:.18,...extra});}
function wire(a,b,color=white,r=.024,parent=root){const av=vec(a),bv=vec(b),d=bv.clone().sub(av);const m=new T.Mesh(new T.CylinderGeometry(r,r,d.length(),12),mat(color));m.position.copy(av.add(bv).multiplyScalar(.5));m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());parent.add(m);return m;}
// A single rounded tube avoids visible seams between separate cylinders at bends.
const conductorPaths=[];
function conductor(points,color,r,parent,round=.055){
 const p=points.map(vec),path=new T.CurvePath();let start=p[0];
 for(let j=1;j<p.length-1;j++){const corner=p[j],radius=Math.min(round,corner.distanceTo(p[j-1])*.3,corner.distanceTo(p[j+1])*.3),before=corner.clone().add(p[j-1].clone().sub(corner).normalize().multiplyScalar(radius)),after=corner.clone().add(p[j+1].clone().sub(corner).normalize().multiplyScalar(radius));
  if(start.distanceTo(before)>1e-8)path.add(new T.LineCurve3(start,before));path.add(new T.QuadraticBezierCurve3(before,corner,after));start=after;
 }
 path.add(new T.LineCurve3(start,p[p.length-1]));
 const mesh=new T.Mesh(new T.TubeGeometry(path,Math.max(128,points.length*40),r,16,false),mat(color));parent.add(mesh);conductorPaths.push({mesh,path,points:p});return mesh;
}
function box(x,y,z,sx,sy,sz,color,parent=root){const m=new T.Mesh(new T.BoxGeometry(sx,sy,sz),mat(color));m.position.set(x,y,z);parent.add(m);return m;}
function textLabel(text,position,color='#eef3f8',scale=.32,parent=root,struct=true){const c=document.createElement('canvas');c.width=Math.max(256,text.length*100);c.height=128;const cx=c.getContext('2d');cx.font='bold 90px Microsoft YaHei, Arial';cx.textAlign='center';cx.textBaseline='middle';cx.fillStyle=color;cx.fillText(text,c.width/2,64);const texture=new T.CanvasTexture(c);const m=new T.Sprite(new T.SpriteMaterial({map:texture,depthTest:false,transparent:true}));m.position.copy(vec(position));m.scale.set(scale*c.width/128,scale,1);parent.add(m);if(struct)labels.push(m);return m;}
function arrow(origin,direction,len,color,parent){const a=new T.ArrowHelper(vec(direction).normalize(),vec(origin),len,color,.14,.085);a.line.material.depthTest=false;a.cone.material.depthTest=false;parent.add(a);return a;}
// Surface decal is a child of the magnet, not a camera-facing label or screen overlay.
const magnetWatermarks=[];
function addMagnetWatermark(magnetMesh,sign){
 const c=document.createElement('canvas');c.width=1024;c.height=256;const cx=c.getContext('2d');cx.font='bold 185px Microsoft YaHei, Arial';cx.textAlign='center';cx.textBaseline='middle';cx.fillStyle='#eef3f8';cx.fillText('张专注物理',512,128);
 const texture=new T.CanvasTexture(c);texture.colorSpace=T.SRGBColorSpace;
 const decal=new T.Mesh(new T.PlaneGeometry(1.48,.36),new T.MeshBasicMaterial({map:texture,transparent:true,opacity:.72,depthWrite:false,side:T.FrontSide,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1}));
 decal.position.set(sign*2.353,.72,0);decal.rotation.y=sign*Math.PI/2;magnetMesh.add(decal);magnetWatermarks.push(decal);
}
function magnet(sign,color){const shape=new T.Shape();const pts=sign<0?[[-2.35,-1.25],[-1.55,-1.25],[-1.78,-.85],[-1.87,-.42],[-1.9,0],[-1.87,.42],[-1.78,.85],[-1.55,1.25],[-2.35,1.25]]:[[2.35,-1.25],[1.55,-1.25],[1.78,-.85],[1.87,-.42],[1.9,0],[1.87,.42],[1.78,.85],[1.55,1.25],[2.35,1.25]];pts.forEach((p,i)=>i?shape.lineTo(...p):shape.moveTo(...p));shape.closePath();const geo=new T.ExtrudeGeometry(shape,{depth:1.7,bevelEnabled:false});geo.translate(0,0,-.85);const material=mat(color,{transparent:true,opacity:.72,depthWrite:false});magnetMats.push(material);const m=new T.Mesh(geo,material);root.add(m);addMagnetWatermark(m,sign);const edge=new T.LineSegments(new T.EdgesGeometry(geo,25),new T.LineBasicMaterial({color}));root.add(edge);textLabel(sign<0?'N':'S',[sign*2.05,0,.94],'#ffffff',.55,root,false);}
magnet(-1,0xe73a56);magnet(1,0x168fde);
// Neutral plane is fixed in the generator frame: vertical yz plane, perpendicular to B.
const neutralPlane=new T.Mesh(new T.PlaneGeometry(2.15,2.6),new T.MeshBasicMaterial({color:0x999999,transparent:true,opacity:.5,side:T.DoubleSide,depthWrite:false}));
neutralPlane.rotation.y=Math.PI/2;neutralPlane.visible=false;root.add(neutralPlane);
for(const y of [-.85,-.42,0,.42,.85])for(const z of [-.6,.6]){wire([-1.8,y,z],[1.8,y,z],0x637783,.006,field);arrow([.1,y,z],[1,0,0],.42,0x9cabb5,field);}
textLabel('磁场 B',[.1,1.60,-.4],'#9eafbf',.24,field,false);
// Coil rotates about z. AB and CD are parallel to the shaft.
conductor([[0,.18,.90],[0,.18,.78],[0,1,.78],[0,1,-.78],[0,-1,-.78],[0,-1,.78],[0,-.18,.78],[0,-.18,.90]],white,.033,rotor);
// Both coil terminals connect to separate, insulated half-cylinders at the same z.
const commZ=1.9,commR=.42,commInner=.28,commDepth=.48,commGap=.035;
conductor([[0,.18,.88],[0,.18,commZ],[0,.33,commZ]],0xf14359,.026,rotor,.035);
conductor([[0,-.18,.88],[0,-.18,commZ],[0,-.33,commZ]],0x1b9fec,.026,rotor,.035);
const rings=[],brushes=[];
function sectorShape(inner,outer,start,end){const sh=new T.Shape();sh.absarc(0,0,outer,start,end,false);sh.lineTo(inner*Math.cos(end),inner*Math.sin(end));sh.absarc(0,0,inner,end,start,true);sh.closePath();return sh;}
for(const [start,color] of [[0,0xf14359],[Math.PI,0x1b9fec]]){
 const ringGroup=new T.Group();ringGroup.position.z=commZ;rotor.add(ringGroup);rings.push(ringGroup);
 const shape=sectorShape(commInner,commR,start+commGap,start+Math.PI-commGap);
 const geometry=new T.ExtrudeGeometry(shape,{depth:commDepth,bevelEnabled:false,curveSegments:72});geometry.translate(0,0,-commDepth/2);
 const material=new T.MeshStandardMaterial({color,roughness:.28,metalness:.45});
 const ring=new T.Mesh(geometry,material);ringGroup.add(ring);ringGroup.userData={ring,baseColor:color};
}
// Narrow carbon brushes face the two sides of the same cylinder; they never bridge a gap.
for(const sign of [1,-1]){
 const sh=new T.Shape();sh.moveTo(sign*.56,-.008);sh.lineTo(sign*.56,.008);
 for(let j=0;j<=16;j++){const y=.008-j*.016/16;sh.lineTo(sign*Math.sqrt(commR*commR-y*y),y);}sh.closePath();
 const geometry=new T.ExtrudeGeometry(sh,{depth:.28,bevelEnabled:false,curveSegments:24});geometry.translate(0,0,-.14);
 const brush=new T.Mesh(geometry,mat(0x9ba6af,{roughness:.85,metalness:.04}));brush.position.z=commZ;root.add(brush);brushes.push(brush);
}
textLabel('A',[0,1.18,.85],'#ffffff',.28,rotor);textLabel('B',[0,1.18,-.88],'#ffffff',.28,rotor);textLabel('C',[0,-1.18,-.88],'#ffffff',.28,rotor);textLabel('D',[0,-1.18,.82],'#ffffff',.28,rotor);
// Simple U-shaped load circuit: each fixed brush connects to the resistor on its own side.
conductor([[.54,0,commZ],[.8,0,commZ],[.8,-1.8,2.55],[.27,-1.8,2.55]],0xe29ca5,.021,root);
conductor([[-.54,0,commZ],[-.8,0,commZ],[-.8,-1.8,2.55],[-.27,-1.8,2.55]],0x86c7e9,.021,root);
// Axial resistor: rounded ceramic body, painted color bands and metallic leads.
const resistor=new T.Group();resistor.position.set(0,-1.8,2.55);root.add(resistor);
const resistorTextureCanvas=document.createElement('canvas');resistorTextureCanvas.width=64;resistorTextureCanvas.height=512;
const resistorTextureContext=resistorTextureCanvas.getContext('2d');resistorTextureContext.fillStyle='#cbb589';resistorTextureContext.fillRect(0,0,64,512);
for(const [fraction,color] of [[.23,'#673c25'],[.37,'#24201c'],[.51,'#b5312a'],[.77,'#b89845']]){resistorTextureContext.fillStyle=color;resistorTextureContext.fillRect(0,Math.round(fraction*512),64,27);}
const resistorTexture=new T.CanvasTexture(resistorTextureCanvas);resistorTexture.colorSpace=T.SRGBColorSpace;
const resistorProfile=[[.032,-.27],[.065,-.263],[.095,-.248],[.112,-.227],[.12,-.20],[.117,-.16],[.106,-.12],[.103,0],[.106,.12],[.117,.16],[.12,.20],[.112,.227],[.095,.248],[.065,.263],[.032,.27]].map(([radius,along])=>new T.Vector2(radius,along));
const resistorBody=new T.Mesh(new T.LatheGeometry(resistorProfile,48),new T.MeshStandardMaterial({map:resistorTexture,color:0xffffff,roughness:.65,metalness:.02}));resistorBody.rotation.z=-Math.PI/2;resistor.add(resistorBody);
for(const sign of [-1,1]){const lead=wire([sign*.245,0,0],[sign*.43,0,0],0xc7ccd1,.018,resistor);lead.material.roughness=.22;lead.material.metalness=.82;}
textLabel('外电路（电阻）',[0,-2.08,2.6],'#b7c5d3',.20);
textLabel('换向器（两半环）',[.15,.67,2.12],'#b7c5d3',.18);textLabel('电刷',[.86,-.27,2.1],'#b7c5d3',.18);
const velocityArrows=[arrow([0,0,0],[1,0,0],.7,yellow,vGroup),arrow([0,0,0],[-1,0,0],.7,yellow,vGroup)];
const velocityLabels=[textLabel('v',[0,0,0],'#ffd654',.28,vGroup,false),textLabel('v',[0,0,0],'#ffd654',.28,vGroup,false)];
const currentArrows=[arrow([0,0,0],[0,0,1],.6,cyan,iGroup),arrow([0,0,0],[0,0,-1],.6,cyan,iGroup),arrow([0,0,0],[0,1,0],.6,cyan,iGroup),arrow([0,0,0],[1,0,0],.4,cyan,iGroup)];
const currentLabels=[textLabel('i',[0,0,0],'#ff5265',.38,iGroup,false),textLabel('i',[0,0,0],'#ff5265',.38,iGroup,false),textLabel('i',[0,-1.57,2.55],'#ff5265',.30,iGroup,false)];
function setCamera(){const target=new T.Vector3(0,-.4,.65),distance=S.distance*Math.max(1,(window.innerWidth<=540?1.65:1.35)/camera.aspect);camera.position.set(distance*Math.sin(S.yaw)*Math.cos(S.pitch),distance*Math.sin(S.pitch),distance*Math.cos(S.yaw)*Math.cos(S.pitch));camera.position.add(target);camera.lookAt(target);}
function resize(){const b=$('view').getBoundingClientRect();renderer.setSize(b.width,b.height,false);camera.aspect=b.width/b.height;camera.updateProjectionMatrix();setCamera();drawChart();drawProjections();}
const clean=x=>Math.abs(x)<1e-8?0:x;
function physics(deg,dir=1){const r=deg*Math.PI/180,s=Math.sin(r),angle=((r%Math.PI)+Math.PI)%Math.PI;const contact=angle>commGap-Math.asin(.008/commR)&&angle<Math.PI-commGap+Math.asin(.008/commR);return {current:contact?clean(dir*s):0,external:contact?clean(dir*Math.abs(s)):0,idealExternal:clean(dir*Math.abs(s)),rightSegment:Math.abs(s)<1e-8?null:(s>0?'A':'D'),contact,q:[s,Math.cos(r),0],v:[dir*Math.cos(r),-dir*Math.sin(r),0]};}
function update(){const r=S.angle*Math.PI/180,p=physics(S.angle,S.dir),q=vec(p.q),vel=vec(p.v);rotor.rotation.z=-r;
 velocityArrows.forEach((a,j)=>{const sign=j===0?1:-1;const origin=q.clone().multiplyScalar(sign);origin.z=0;a.position.copy(origin);a.setDirection(vel.clone().multiplyScalar(sign));velocityLabels[j].position.copy(origin.clone().add(vel.clone().multiplyScalar(sign*.83)));});
 const i=p.current,positive=i>=0;currentArrows[0].position.copy(q.clone().add(new T.Vector3(0,0,positive?-.4:.4)));currentArrows[0].setDirection(new T.Vector3(0,0,positive?1:-1));currentArrows[1].position.copy(q.clone().negate().add(new T.Vector3(0,0,positive?.4:-.4)));currentArrows[1].setDirection(new T.Vector3(0,0,positive?-1:1));currentArrows[2].position.copy(q.clone().multiplyScalar(positive?-.3:.3).add(new T.Vector3(0,0,-.78)));currentArrows[2].setDirection(q.clone().multiplyScalar(positive?1:-1));currentArrows[3].position.set(S.dir>0?.61:-.61,-1.8,2.55);currentArrows[3].setDirection(new T.Vector3(S.dir>0?-1:1,0,0));currentArrows[3].setLength(.4,.12,.075);
 currentLabels[0].position.copy(q.clone().add(new T.Vector3(.12,.12,.12)));currentLabels[1].position.copy(q.clone().negate().add(new T.Vector3(.12,.12,.12)));ground.visible=$('showGrid').checked;neutralPlane.visible=$('showNeutral').checked;
 $('ringNote').textContent='两半环随线圈转动 · 电刷静止';
 vGroup.visible=$('showV').checked;iGroup.visible=$('showI').checked&&Math.abs(i)>1e-5;field.visible=$('showB').checked;labels.forEach(a=>a.visible=$('showLabels').checked);magnetMats.forEach(m=>{m.opacity=$('fade').checked?.72:1;m.depthWrite=!$('fade').checked;});
 $('vLegend').classList.toggle('hide',!$('showV').checked);$('iLegend').classList.toggle('hide',!$('showI').checked);$('explain').classList.toggle('hide',!$('showExplain').checked);
 $('angle').value=S.angle;$('angleLabel').textContent=Math.round(S.angle)+'°';$('angleBadge').textContent='θ = '+Math.round(S.angle)+'°';
 document.querySelectorAll('[data-angle]').forEach(b=>b.classList.toggle('active',Math.abs(S.angle-Number(b.dataset.angle))<.1));$('play').textContent=S.playing?'暂停转动':'开始转动';drawChart();drawProjections();}

function drawProjections(){
 const p=physics(S.angle,S.dir),qx=p.q[0],qy=p.q[1],showV=$('showV').checked,showI=$('showI').checked&&Math.abs(p.current)>1e-5,showLabels=$('showLabels').checked;
 for(const id of ['frontProjection','topProjection']){
  const c=$(id),w=c.clientWidth||205,h=c.clientHeight||130,d=Math.min(devicePixelRatio,2);c.width=w*d;c.height=h*d;const cx=c.getContext('2d');cx.scale(d,d);const k=Math.min((w-18)/5.0,(h-16)/(id==='topProjection'?3.7:3.4));const ox=w/2,oy=id==='topProjection'?h*.29:h/2;
  const pt=(x,y)=>[ox+x*k,oy-y*k];
  function line(a,b,color,width=2){cx.strokeStyle=color;cx.lineWidth=width;cx.beginPath();cx.moveTo(...a);cx.lineTo(...b);cx.stroke();}
  function arr(a,b,color){const dx=b[0]-a[0],dy=b[1]-a[1],len=Math.hypot(dx,dy);if(len<2){cx.fillStyle=color;cx.beginPath();cx.arc(a[0],a[1],2.5,0,Math.PI*2);cx.fill();return;}line(a,b,color,1.8);const u=dx/len,v=dy/len;cx.fillStyle=color;cx.beginPath();cx.moveTo(...b);cx.lineTo(b[0]-7*u+3*v,b[1]-7*v-3*u);cx.lineTo(b[0]-7*u-3*v,b[1]-7*v+3*u);cx.closePath();cx.fill();}
  function label(t,x,y,color='#eef3f8'){cx.font='italic 13px Georgia,serif';cx.fillStyle=color;cx.textAlign='center';cx.fillText(t,x,y);}
  const top=id==='topProjection';
  for(const [sign,color,l] of [[-1,'#d1324e','N'],[1,'#138ada','S']]){const xy=pt(sign*2.02,top?0:0);cx.fillStyle=color;cx.fillRect(xy[0]-.3*k,xy[1]-(top?.9:1.18)*k,.6*k,(top?1.8:2.36)*k);cx.fillStyle='#e5eef5';cx.font='16px Arial';cx.textAlign='center';cx.fillText(l,xy[0],xy[1]+6);}
  if($('showB').checked)for(const y of [-.7,0,.7]){const yy=top?y*.85:y;line(pt(-1.68,yy),pt(1.68,yy),'#637784',1);arr(pt(.25,yy),pt(.65,yy),'#9babb8');}
  if(!top){
   line(pt(-qx,-qy),pt(qx,qy),'#edf3f7',3);
   cx.strokeStyle='#98a7b5';cx.lineWidth=1;cx.beginPath();cx.arc(ox,oy,k,0,Math.PI*2);cx.stroke();
   for(const [start,col] of [[0,'#f14359'],[Math.PI,'#1b9fec']]){cx.strokeStyle=col;cx.lineWidth=5;cx.beginPath();cx.arc(ox,oy,.35*k,-start-Math.PI+commGap+S.angle*Math.PI/180,-start-commGap+S.angle*Math.PI/180);cx.stroke();}
   cx.fillStyle='#b1bec8';cx.fillRect(ox+.35*k,oy-2,7,4);cx.fillRect(ox-.35*k-7,oy-2,7,4);
   if(showLabels){label('A / B',...pt(qx*1.2,qy*1.2+.1));label('D / C',...pt(-qx*1.2,-qy*1.2-.22));}
   if(showV)for(const sign of [1,-1]){const a=pt(sign*qx,sign*qy),b=pt(sign*(qx+p.v[0]*.7),sign*(qy+p.v[1]*.7));arr(a,b,'#ffd654');label('v',b[0]+7,b[1]-4,'#ffd654');}
   if(showI)for(const sign of [1,-1]){const a=pt(sign*qx,sign*qy);cx.strokeStyle='#ff5265';cx.lineWidth=1.5;cx.beginPath();cx.arc(a[0],a[1],5,0,Math.PI*2);cx.stroke();if(sign*p.current>0){cx.fillStyle='#ff5265';cx.beginPath();cx.arc(a[0],a[1],1.8,0,Math.PI*2);cx.fill();}else{line([a[0]-3,a[1]-3],[a[0]+3,a[1]+3],'#ff5265',1.3);line([a[0]-3,a[1]+3],[a[0]+3,a[1]-3],'#ff5265',1.3);}label('i',a[0]+13,a[1]+13,'#ff5265');}
  }else{
   const A=pt(qx,-.78),B=pt(qx,.78),C=pt(-qx,.78),D=pt(-qx,-.78);
   line(A,B,'#edf3f7',2.4);line(B,C,'#edf3f7',2.4);line(C,D,'#edf3f7',2.4);line(A,pt(qx*.18,-.78),'#edf3f7',2.4);line(D,pt(-qx*.18,-.78),'#edf3f7',2.4);
   line(pt(qx*.18,-.78),pt(qx*.18,-commZ),'#ff6477',1.8);line(pt(-qx*.18,-.78),pt(-qx*.18,-commZ),'#37b4ff',1.8);
   const sectors=[[0,'#f14359'],[Math.PI,'#1b9fec']].sort((a,b)=>Math.sin(a[0]+Math.PI/2-S.angle*Math.PI/180)-Math.sin(b[0]+Math.PI/2-S.angle*Math.PI/180));
   for(const [start,col] of sectors){const xs=[];for(let j=0;j<=72;j++){const phi=start+commGap+(Math.PI-2*commGap)*j/72-S.angle*Math.PI/180;xs.push(commR*Math.cos(phi),commInner*Math.cos(phi));}const left=Math.min(...xs),right=Math.max(...xs),v=pt(left,-commZ+.24);cx.fillStyle=col;cx.fillRect(v[0],v[1],Math.max(1,(right-left)*k),.48*k);}
   for(const [sign,col] of [[1,'#ff6477'],[-1,'#37b4ff']])line(pt(sign*qx*.18,-commZ),pt(sign*qx*.33,-commZ),col,1.8);
   for(const sign of [1,-1]){const v=pt(sign*.44,-commZ);cx.fillStyle='#9faebc';cx.fillRect(v[0]-3,v[1]-.14*k,6,.28*k);}
   if(showLabels){label('A',A[0]+8,A[1]+15);label('B',B[0]+8,B[1]-5);label('C',C[0]-8,C[1]-5);label('D',D[0]-8,D[1]+15);}
   if(showV)for(const sign of [1,-1]){const a=pt(sign*qx,0),b=pt(sign*(qx+p.v[0]*.72),0);if(Math.abs(p.v[0])<.001){cx.strokeStyle='#ffd654';cx.lineWidth=1.5;cx.beginPath();cx.arc(a[0],a[1],5,0,Math.PI*2);cx.stroke();if(sign*p.v[1]>0){cx.fillStyle='#ffd654';cx.beginPath();cx.arc(a[0],a[1],1.8,0,Math.PI*2);cx.fill();}else{line([a[0]-3,a[1]-3],[a[0]+3,a[1]+3],'#ffd654',1.3);line([a[0]-3,a[1]+3],[a[0]+3,a[1]-3],'#ffd654',1.3);}}else arr(a,b,'#ffd654');label('v',b[0]+8,b[1]-8,'#ffd654');}
   if(showI)for(const sign of [1,-1]){const positive=sign*p.current>0,a=pt(sign*qx,positive?.35:-.35),b=pt(sign*qx,positive?-.35:.35);arr(a,b,'#ff5265');label('i',b[0]+9,b[1]+5,'#ff5265');}
  }
 }
}

function drawComm(){
 const c=$('commView'),w=c.clientWidth,h=c.clientHeight,d=Math.min(devicePixelRatio,2);c.width=w*d;c.height=h*d;const cx=c.getContext('2d');cx.scale(d,d);
 const ox=w/2,oy=h*.53,R=Math.min(w*.23,h*.32),r=S.angle*Math.PI/180;
 cx.fillStyle='#26313b';cx.beginPath();cx.arc(ox,oy,R*.67,0,Math.PI*2);cx.arc(ox,oy,R*.26,0,Math.PI*2,true);cx.fill();
 for(const [start,col,name] of [[0,'#f14359','A'],[Math.PI,'#1b9fec','D']]){
  cx.strokeStyle=col;cx.lineWidth=R*.33;cx.beginPath();cx.arc(ox,oy,R*.83,r-start-Math.PI+commGap,r-start-commGap);cx.stroke();
  const phi=r-start-Math.PI/2;cx.fillStyle='#eef3f8';cx.font='bold 14px Arial';cx.textAlign='center';cx.fillText(name,ox+R*.8*Math.cos(phi),oy+R*.8*Math.sin(phi)+5);
 }
 for(const sign of [1,-1]){cx.fillStyle='#9ba6af';cx.fillRect(ox+sign*R-(sign<0?20:0),oy-3,20,6);cx.fillStyle='#9eafbf';cx.font='12px Microsoft YaHei';cx.textAlign='center';cx.fillText('电刷',ox+sign*(R+22),oy-13);}
 cx.strokeStyle='#7e8e9c';cx.lineWidth=1;cx.beginPath();cx.moveTo(ox,oy-R-2);cx.lineTo(ox,15);cx.stroke();cx.fillStyle='#9eafbf';cx.font='12px Microsoft YaHei';cx.textAlign='center';cx.fillText('接线圈 A 端 / D 端',ox,11);
 if($('showI').checked&&Math.abs(physics(S.angle,S.dir).external)>1e-5){const y=h-18,sign=-S.dir;cx.strokeStyle='#ff5265';cx.fillStyle='#ff5265';cx.lineWidth=2;cx.beginPath();cx.moveTo(ox-sign*27,y);cx.lineTo(ox+sign*27,y);cx.stroke();cx.beginPath();cx.moveTo(ox+sign*27,y);cx.lineTo(ox+sign*20,y-4);cx.lineTo(ox+sign*20,y+4);cx.fill();cx.font='12px Microsoft YaHei';cx.textAlign='center';cx.fillText('外电路 i',ox,y-8);}
}
function drawChart(){
 const c=$('chart'),w=Math.max(c.clientWidth,240),h=c.clientHeight,d=Math.min(devicePixelRatio,2);c.width=w*d;c.height=h*d;const cx=c.getContext('2d');cx.scale(d,d);
 const x0=43,x1=w-24,y=S.dir>0?h-26:29,a=h-66;
 cx.strokeStyle='#293b4b';cx.lineWidth=1;cx.beginPath();cx.moveTo(x0,16);cx.lineTo(x0,h-22);cx.moveTo(x0,y);cx.lineTo(x1,y);cx.stroke();cx.font='italic 14px Georgia';cx.fillStyle='#9eafbf';cx.fillText('i',x0-2,12);cx.fillText('θ',x1+5,y+4);
 cx.font='14px Georgia';if(S.dir<0)cx.fillText('−',0,y+a+4);cx.font='italic 14px Georgia';cx.fillText('i',S.dir>0?7:11,y-S.dir*a+4);cx.font='9px Arial';cx.fillText('max',S.dir>0?12:16,y-S.dir*a+7);cx.font='11px Arial';cx.fillText('0',x0-13,y+4);
 for(let t=0;t<=360;t+=90){const x=x0+(x1-x0)*t/360;cx.fillText(t+'°',x-(t===360?20:8),h-4);cx.beginPath();cx.moveTo(x,y-3);cx.lineTo(x,y+3);cx.stroke();}
 cx.strokeStyle='#ff5265';cx.lineWidth=2.5;cx.beginPath();for(let t=0;t<=360;t++){const x=x0+(x1-x0)*t/360,yy=y-a*physics(t,S.dir).idealExternal;t?cx.lineTo(x,yy):cx.moveTo(x,yy);}cx.stroke();
 const x=x0+(x1-x0)*S.angle/360,yy=y-a*physics(S.angle,S.dir).idealExternal;cx.strokeStyle='#ffd654';cx.lineWidth=1;cx.beginPath();cx.moveTo(x,18);cx.lineTo(x,h-22);cx.stroke();cx.fillStyle='#ffd654';cx.beginPath();cx.arc(x,yy,4,0,Math.PI*2);cx.fill();drawComm();
}
function jump(a){S.playing=false;S.angle=((a%360)+360)%360;update();}
function toggle(){S.playing=!S.playing;update();}
function reset(){root.position.set(0,0,0);S.angle=0;S.playing=false;S.dir=1;S.yaw=.55;S.pitch=.28;S.distance=8.5;$('reverse').classList.remove('active');setCamera();update();}
async function full(){try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen();}catch(e){$('fullscreen').textContent='请按 F11 全屏';}}
$('play').onclick=toggle;$('step').onclick=()=>jump(S.angle+15*S.dir);$('reset').onclick=reset;$('angle').oninput=e=>jump(Number(e.target.value));$('speed').oninput=e=>{S.speed=Number(e.target.value);$('speedLabel').textContent=S.speed.toFixed(1)+'×';};$('reverse').onclick=()=>{S.dir*=-1;$('reverse').classList.toggle('active',S.dir<0);update();};
document.querySelectorAll('[data-angle]').forEach(b=>b.onclick=()=>jump(Number(b.dataset.angle)));['showNeutral','showV','showI','showB','showLabels','fade','showExplain','showGrid'].forEach(id=>$(id).onchange=update);
$('front').onclick=()=>{S.yaw=0;S.pitch=0;setCamera();};$('end').onclick=()=>{S.yaw=0;S.pitch=0;setCamera();};$('perspective').onclick=()=>{S.yaw=.55;S.pitch=.28;setCamera();};
// Front view is perpendicular to the shaft; end view looks down the shaft.
$('front').onclick=()=>{S.yaw=0;S.pitch=1.5;setCamera();};
$('focus').onclick=()=>{document.body.classList.toggle('focus');$('focus').textContent=document.body.classList.contains('focus')?'退出专注':'专注演示';resize();};$('fullscreen').onclick=full;
let drag=null;const canvas=$('view'),touchPointers=new Map();
function beginTouchGesture(){const p=[...touchPointers.values()];if(p.length>=2)drag={kind:'pinch',spacing:Math.max(1,Math.hypot(p[1].x-p[0].x,p[1].y-p[0].y)),distance:S.distance};else if(p.length===1)drag={kind:'view',x:p[0].x,y:p[0].y};else drag=null;}
const dragRaycaster=new T.Raycaster(),dragPlane=new T.Plane();
function planePoint(e){const b=canvas.getBoundingClientRect();dragRaycaster.setFromCamera(new T.Vector2((e.clientX-b.left)/b.width*2-1,1-(e.clientY-b.top)/b.height*2),camera);return dragRaycaster.ray.intersectPlane(dragPlane,new T.Vector3());}
canvas.oncontextmenu=e=>e.preventDefault();
canvas.onpointerdown=e=>{
 if(e.pointerType==='touch'){e.preventDefault();touchPointers.set(e.pointerId,{x:e.clientX,y:e.clientY});canvas.setPointerCapture(e.pointerId);beginTouchGesture();return;}
 if(e.button!==0&&e.button!==2)return;
 if(e.button===2){e.preventDefault();dragPlane.setFromNormalAndCoplanarPoint(camera.getWorldDirection(new T.Vector3()),root.position);const start=planePoint(e);if(!start)return;drag={kind:'model',start,origin:root.position.clone()};canvas.classList.add('dragging');}
 else drag={kind:'view',x:e.clientX,y:e.clientY};
 canvas.setPointerCapture(e.pointerId);
};
canvas.onpointermove=e=>{
 if(e.pointerType==='touch'){if(!touchPointers.has(e.pointerId))return;e.preventDefault();touchPointers.set(e.pointerId,{x:e.clientX,y:e.clientY});if(touchPointers.size>=2&&drag?.kind==='pinch'){const p=[...touchPointers.values()],spacing=Math.max(1,Math.hypot(p[1].x-p[0].x,p[1].y-p[0].y));S.distance=Math.max(5.5,Math.min(15,drag.distance*drag.spacing/spacing));setCamera();return;}}
 if(!drag)return;
 if(drag.kind==='model'){const hit=planePoint(e);if(hit)root.position.copy(drag.origin).add(hit.sub(drag.start));}
 else if(drag.kind==='view'){S.yaw-=(e.clientX-drag.x)*.007;S.pitch=Math.max(-1.5,Math.min(1.5,S.pitch+(e.clientY-drag.y)*.007));drag.x=e.clientX;drag.y=e.clientY;setCamera();}
};
function finishModelDrag(e){if(e.pointerType==='touch'){if(!touchPointers.has(e.pointerId))return;touchPointers.delete(e.pointerId);beginTouchGesture();if(canvas.hasPointerCapture(e.pointerId))canvas.releasePointerCapture(e.pointerId);return;}drag=null;canvas.classList.remove('dragging');if(canvas.hasPointerCapture(e.pointerId))canvas.releasePointerCapture(e.pointerId);}
canvas.onpointerup=canvas.onpointercancel=canvas.onlostpointercapture=finishModelDrag;
canvas.onwheel=e=>{e.preventDefault();S.distance=Math.max(5.5,Math.min(15,S.distance+e.deltaY*.006));setCamera();};
canvas.ondblclick=()=>{S.yaw=.55;S.pitch=.28;S.distance=8.5;setCamera();};

document.addEventListener('keydown',e=>{if(/INPUT|SELECT|TEXTAREA/.test(e.target.tagName))return;if(e.code==='Space'){e.preventDefault();toggle();}if(e.code==='ArrowRight'){e.preventDefault();jump(S.angle+15);}if(e.code==='ArrowLeft'){e.preventDefault();jump(S.angle-15);}if(e.key.toLowerCase()==='f')full();});
function advance(dt){if(S.playing){S.angle=((S.angle+dt*45*S.speed*S.dir)%360+360)%360;update();}}
function animate(t){requestAnimationFrame(animate);const dt=S.last?Math.min((t-S.last)/1000,.08):0;S.last=t;advance(dt);if($('autoRotate').checked&&!drag){S.yaw+=dt*.18;setCamera();}renderer.render(scene,camera);}
new ResizeObserver(resize).observe($('scene'));window.addEventListener('resize',resize);setCamera();resize();update();requestAnimationFrame(animate);
window.lesson={state:S,physics,jump,update,renderer,scene,root,camera,rotor,neutralPlane,velocityArrows,currentArrows,rings,brushes,conductorPaths,magnetWatermarks,advance};
</script></body></html>'''
page=page.replace('__WECHAT_CONTACT__',base64.b64encode((root/'assets/wechat-contact.png').read_bytes()).decode()).replace('__WECHAT_DONATE__',base64.b64encode((root/'assets/wechat-donate.png').read_bytes()).decode())
bundle=(root/'vendor/three.min.js').read_text(encoding='utf-8')
(root/'index.html').write_text(page.replace('/*THREE_BUNDLE*/',bundle),encoding='utf-8')
print('HTML written, bytes:',(root/'index.html').stat().st_size)



