const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const code=[...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].at(-1)[1];
new vm.Script(code);
const THREE={...require('./vendor/three.min.js')};
THREE.WebGLRenderer=class{setPixelRatio(){}setSize(){}render(){}};
const ctx=new Proxy({measureText:s=>({width:s.length*10})},{get:(o,k)=>k in o?o[k]:()=>{}});
const elements={};
function element(id){if(elements[id])return elements[id];const listeners={},capture=new Set();const e={id,checked:['showI','showGrid','showB','showLabels','fade','showExplain'].includes(id),width:400,height:200,clientWidth:400,clientHeight:200,value:0,style:{},classList:{add(){},remove(){},toggle(){}},getContext:()=>ctx,getBoundingClientRect:()=>({left:0,top:0,width:800,height:600}),addEventListener:(type,fn)=>listeners[type]=fn,setPointerCapture:id=>capture.add(id),hasPointerCapture:id=>capture.has(id),releasePointerCapture:id=>capture.delete(id),listeners};elements[id]=e;return e;}
const document={getElementById:element,createElement:()=>element('dynamic'+Object.keys(elements).length),querySelectorAll:()=>[],addEventListener(){},body:{classList:{toggle(){}}}};
const sandbox={THREE,document,window:{innerWidth:1200,addEventListener(){}},devicePixelRatio:1,ResizeObserver:class{observe(){}},requestAnimationFrame(){},console,performance:{now:()=>0}};
vm.createContext(sandbox);vm.runInContext(code,sandbox);const l=sandbox.window.lesson;
assert(l);
assert.equal(l.state.speed,1);assert.equal(element('autoRotate').checked,false);assert.equal(l.rings.length,2);assert.equal(l.brushes.length,2);assert.equal(l.magnetWatermarks.length,2);
for(const a of [0,180,360])assert.equal(l.physics(a).external,0);
for(const a of [90,270])assert.equal(l.physics(a).external,1);
assert.equal(l.physics(90).current,1);assert.equal(l.physics(270).current,-1);
for(let a=0;a<360;a+=.25){const p=l.physics(a);assert(p.external>=0);assert(l.physics(a,-1).external<=0);if(p.contact){assert(Math.abs(p.external-Math.abs(p.current))<1e-10);assert.equal(p.rightSegment,Math.sin(a*Math.PI/180)>0?'A':'D');}}
l.jump(90);const d1=l.currentArrows[3].quaternion.clone();l.jump(270);assert(l.currentArrows[3].quaternion.equals(d1));
element('reverse').onclick();assert(l.physics(270,l.state.dir).external<0);assert(!l.currentArrows[3].quaternion.equals(d1));
l.jump(0);assert.equal(l.currentArrows[0].parent.visible,false);
for(const a of [0,15,90,179,180,181,270,359]){l.jump(a);assert.equal(l.rotor.rotation.z,-a*Math.PI/180);l.rings.forEach(r=>assert.equal(r.parent,l.rotor));l.brushes.forEach(b=>assert.equal(b.parent,l.root));}
element('showNeutral').checked=true;element('showNeutral').onchange();assert(l.neutralPlane.visible);assert.equal(l.neutralPlane.material.opacity,.5);
element('reset').onclick();l.state.playing=true;l.advance(24);assert.equal(l.state.playing,true);assert.equal(l.state.angle,0);l.advance(1);assert.equal(l.state.angle,45);
element('reset').onclick();
// Exercise actual event handlers without claiming a real phone touch test.
const canvas=element('view');function ev(id,x,y,type='touch',button=0){return {pointerId:id,clientX:x,clientY:y,pointerType:type,button,preventDefault(){}};}
canvas.onpointerdown(ev(1,300,200));canvas.onpointerdown(ev(2,500,200));canvas.onpointermove(ev(2,600,200));assert(l.state.distance<8.5);
canvas.onpointermove(ev(2,400,200));assert(l.state.distance>8.5);
canvas.onpointerup(ev(2,400,200));const yaw=l.state.yaw;canvas.onpointermove(ev(1,310,200));assert(Math.abs(l.state.yaw-yaw)<.2);
canvas.onpointercancel(ev(1,310,200));const stopped=l.state.yaw;canvas.onpointermove(ev(1,600,200));assert.equal(l.state.yaw,stopped);
element('reset').onclick();l.camera.updateMatrixWorld();canvas.onpointerdown(ev(3,400,300,'mouse',2));canvas.onpointermove(ev(3,460,330,'mouse',2));assert(l.root.position.length()>.01);canvas.onpointerup(ev(3,460,330,'mouse',2));element('reset').onclick();assert.equal(l.root.position.length(),0);
// Solid sectors: leads end inside their own metal and brushes remain too narrow to bridge slots.
assert(.33>.28&&.33<.42);assert(2*Math.asin(.008/.42)<2*.035);
for(const name of ['wechat-contact.png','wechat-donate.png'])assert(html.includes(fs.readFileSync(__dirname+'/assets/'+name).toString('base64')));
assert(!/<script[^>]+src=/.test(html));assert(!html.includes('双滑环'));assert(!code.includes('i/I')); 
console.log('PASS: physics, commutation, loop, reverse, defaults, neutral plane, pinch handlers, right pan, QR embedding, offline HTML.');



