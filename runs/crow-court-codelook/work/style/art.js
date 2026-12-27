// Shared drawing for both looks: same thief, same crow, same timing. Only the material changes.
const W=1080,HH=1920,D=6.2,TAU=Math.PI*2;
const cl=H.clamp,sm=H.smooth,E=H.ease,seg=(t,a,b)=>cl((t-a)/(b-a));
const WORDS=[['Their',0],['clothes',.27],['made',.6],['no',.85],['difference',1.05],['To',1.6],['a',1.8],['crow,',1.98],['that',2.4],['face',2.62],['is',2.95],['like',3.12],['a',3.32],['wanted',3.46],['poster,',3.84],['and',4.25],['some',4.45],['other',4.7],['crows',4.95],['learned',5.2],['it',5.5],['too',5.68]];
function caption(c,t){let w=WORDS[0];for(const x of WORDS)if(t>=x[1])w=x;const u=cl((t-w[1])/.1),s=.86+.14*E.back(u);
 c.save();c.translate(540,1344);c.scale(s,s);c.font='400 104px "Lilita One"';c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=24;c.strokeStyle='#140d0b';c.strokeText(w[0],0,0);c.fillStyle='#fff';c.fillText(w[0],0,0);c.restore();}
// A = painter: ink(fn) paper(fn) col(fn,name); fn(ctx) builds a path or fills by itself
const P={
 circ:(x,y,r)=>c=>{c.beginPath();c.arc(x,y,r,0,TAU)},
 ell:(x,y,a,b,r=0)=>c=>{c.beginPath();c.ellipse(x,y,a,b,r,0,TAU)},
 poly:(pts)=>c=>{c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath()},
 rect:(x,y,w,h,r=0)=>c=>{c.beginPath();c.roundRect(x,y,w,h,r)},
 curve:(f)=>c=>{c.beginPath();f(c)}
};
function thief(A,x,y,s,o={}){ // head centre x,y ; R=170*s
 A.push(x,y,s,o.rot||0);
 const R=170;
 if(o.curls!==0){for(const [dx,l,d] of [[-62,70,-1],[0,104,1],[66,74,1]]){A.line(P.curve(c=>{c.moveTo(dx,-R+16);const h=l*(o.curls||1);c.bezierCurveTo(dx-d*8,-R-h*.55,dx+d*10,-R-h,dx+d*38,-R-h+4);c.bezierCurveTo(dx+d*70,-R-h+16,dx+d*50,-R-h*.4,dx+d*24,-R-h*.55)}),15)}}
 A.ink(P.circ(0,0,R+9));A.skin(P.circ(0,0,R-5));A.shade(R);
 // ears are left out on purpose: the cast has none
 for(const sx of [-1,1]){A.ink(P.ell(sx*62,-28,40,50));A.white(P.ell(sx*62,-28,31,41));
  const lx=(o.look||0)*15,ly=(o.ly||0)*14;A.ink(P.circ(sx*62+lx,-24+ly,17));A.white(P.circ(sx*62+lx-6,-31+ly,6));}
 const b=o.brow||0;for(const sx of [-1,1])A.line(P.curve(c=>{c.moveTo(sx*26,-92+b);c.quadraticCurveTo(sx*66,-124-b,sx*112,-92)}),20);
 // big moustache, curled ends
 A.ink(P.curve(c=>{c.moveTo(0,34);c.bezierCurveTo(-34,12,-78,30,-98,58);c.bezierCurveTo(-112,74,-138,70,-140,44);c.bezierCurveTo(-154,92,-108,118,-66,100);c.bezierCurveTo(-34,88,-14,76,0,64);c.bezierCurveTo(14,76,34,88,66,100);c.bezierCurveTo(108,118,154,92,140,44);c.bezierCurveTo(138,70,112,74,98,58);c.bezierCurveTo(78,30,34,12,0,34);c.closePath()}));
 A.line(P.curve(c=>{c.moveTo(-34,118);c.quadraticCurveTo(4,o.sad?104:138,38,o.sad?120:112)}),10);
 A.pop();
}
const torso=c=>{c.moveTo(-96,150);c.bezierCurveTo(-170,190,-214,330,-226,760);c.lineTo(226,760);c.bezierCurveTo(214,330,170,190,96,150);c.closePath()};
function outfit(A,k,x,y,s,o={}){ // k 0: top hat + cape coat ; k 1: sun hat + striped jumper
 const hy=o.hy||0,by=o.by||0,hx=o.hx||0,bx=o.bx||0;
 if(!o.hatOnly){A.push(x+bx,y+by,s,o.brot||0);
 A.ink(c=>{c.save();c.beginPath();torso(c);c.restore()});
 if(k===0){A.col(c=>{c.beginPath();c.moveTo(-90,170);c.bezierCurveTo(-154,210,-194,340,-204,740);c.lineTo(-40,740);c.lineTo(-14,250);c.closePath()},'red');A.col(c=>{c.beginPath();c.moveTo(90,170);c.bezierCurveTo(154,210,194,340,204,740);c.lineTo(40,740);c.lineTo(14,250);c.closePath()},'red');
  A.white(P.poly([[-60,168],[60,168],[0,330]]));A.ink(P.poly([[-26,186],[26,186],[12,220],[22,300],[0,326],[-22,300],[-12,220]]));
  for(let i=0;i<4;i++)A.white(P.circ(0,392+i*86,13));
  for(const sx of [-1,1])for(let i=0;i<5;i++)A.white(P.ell(sx*(118+i*13),330+i*78,8,24,sx*-.15));
 }else{const r=H.rng(21);A.col(c=>{c.save();c.translate(0,14);c.scale(.93,.985);c.beginPath();torso(c);c.restore()},'green');
  for(let y=0;y<8;y++)for(let x=-3;x<4;x++){const yy=236+y*66,xx=x*62+(y%2)*31,w=[120,150,172,186,194,198,200,202][y];if(Math.abs(xx)<w-8)A.white(P.circ(xx,yy,15));}
  A.ink(P.ell(0,176,124,42));A.white(P.ell(0,172,108,30));for(let i=-3;i<4;i++)A.ink(P.circ(i*28,174+Math.abs(i)*-3,8));}
 A.pop();}
 if(o.bodyOnly)return;
 A.push(x+hx,y+hy,s,(o.hrot||0));
 if(k===0){A.push(0,-26,1);A.ink(P.rect(-140,-150,280,46,8));A.ink(P.poly([[96,-190],[150,-330],[196,-372],[204,-300],[168,-226],[120,-176]]));A.col(P.poly([[116,-200],[158,-318],[184,-346],[188,-300],[156,-234]]),'green');
  A.ink(P.curve(c=>{c.moveTo(-140,-130);c.bezierCurveTo(-150,-330,150,-330,140,-130);c.closePath()}));A.col(P.curve(c=>{c.moveTo(-139,-176);c.quadraticCurveTo(0,-146,139,-176);c.lineTo(140,-136);c.quadraticCurveTo(0,-108,-140,-136);c.closePath()}),'red');A.ink(P.curve(c=>{c.moveTo(-206,-146);c.quadraticCurveTo(0,-70,206,-146);c.quadraticCurveTo(190,-96,0,-90);c.quadraticCurveTo(-190,-96,-206,-146);c.closePath()}));A.white(P.ell(-84,-226,9,36,.5));A.pop();}
 else{A.ink(P.ell(0,-190,150,96));A.ink(P.ell(0,-128,276,50));A.white(P.ell(0,-131,256,36));A.ink(P.ell(0,-150,146,28));A.col(P.ell(0,-206,130,72),'green');for(let i=0;i<7;i++)A.ink(P.curve(c=>{c.moveTo(-120+i*40,-206);c.lineTo(-112+i*40,-206);c.lineTo(-104+i*36,-160);c.lineTo(-114+i*36,-160);c.closePath()}));
  for(const [dx,dy] of [[-96,-176],[0,-160],[98,-176]]){A.ink(P.circ(dx,dy,44));for(let i=0;i<6;i++)A.white(P.circ(dx+Math.cos(i*TAU/6)*25,dy+Math.sin(i*TAU/6)*25,15));A.col(P.circ(dx,dy,12),'red');}}
 A.pop();
}
// scruffy card crow; feet at 0,0 ; faces right when dir=1
function crow(A,x,y,s,dir,o={}){
 A.push(x,y,s,o.rot||0,dir);
 const op=o.open||0,f=o.flap||0,bob=o.bob||0;
 A.halo(c=>{c.beginPath();c.ellipse(0,-128+bob,104,112,-.12,0,TAU);c.moveTo(118,-240+bob);c.arc(24,-240+bob,94,0,TAU)});
 for(const lx of [-26,24]){A.line(P.curve(c=>{c.moveTo(lx,-40);c.lineTo(lx+4,-4);c.moveTo(lx+4,-4);c.lineTo(lx+30,0);c.moveTo(lx+4,-4);c.lineTo(lx-18,2)}),9)}
 // tail, one feather bent
 A.ink(P.poly([[-60,-120+bob],[-190,-60+bob],[-176,-34+bob],[-40,-70+bob]]));A.ink(P.poly([[-70,-100+bob],[-170,-24+bob],[-150,-4+bob],[-30,-60+bob]]));
 A.ink(P.poly([[-80,-122+bob],[-158,-118+bob],[-176,-176+bob],[-198,-166+bob],[-176,-94+bob],[-70,-86+bob]]));
 A.ink(P.ell(0,-128+bob,92,100,-.12));
 // scruff
 const sc=[];for(let i=0;i<=14;i++){const a=Math.PI*(.02+i/14*.96),r=i%2?104:78;sc.push([14+Math.cos(a)*r*.92,-196+bob+Math.sin(a)*r*.42])}sc.push([-60,-240+bob],[90,-240+bob]);A.ink(P.poly(sc));
 A.ink(P.circ(24,-240+bob,82));
 for(const [a,l] of [[-1.9,44],[-1.6,58],[-1.3,40]])A.ink(P.poly([[24+Math.cos(a-.14)*74,-240+bob+Math.sin(a-.14)*74],[24+Math.cos(a)*(82+l),-240+bob+Math.sin(a)*(82+l)],[24+Math.cos(a+.14)*74,-240+bob+Math.sin(a+.14)*74]]));
 // beak
 A.ink(P.poly([[84,-262+bob],[196,-232+bob-op*26],[88,-216+bob]]));A.beak(P.poly([[92,-251+bob],[176,-233+bob-op*24],[94,-228+bob]]));
 A.ink(P.poly([[84,-226+bob],[172,-214+bob+op*34],[80,-190+bob]]));A.beak(P.poly([[92,-216+bob],[154,-211+bob+op*28],[90,-200+bob]]));
 // eyes with a permanent frown
 for(const [ex,r] of [[0,25],[54,27]]){A.white(P.circ(ex,-254+bob,r));A.ink(P.circ(ex+(o.look==null?9:o.look),-250+bob+(o.ly||0),12));A.white(P.circ(ex+(o.look==null?9:o.look)-4,-255+bob+(o.ly||0),4));}
 const fr=o.calm?-12:4;A.ink(P.poly([[-32,-292+bob],[28,-262+bob+fr],[28,-292+bob]]));A.ink(P.poly([[88,-294+bob],[28,-262+bob+fr],[28,-296+bob]]));
 // wing
 A.push(-14,-150+bob,1,-f*2.1);
 if(f>.02)A.ink(P.curve(c=>{c.moveTo(20,-34);c.bezierCurveTo(-60,-50,-170,-20,-230,40);c.lineTo(-186,44);c.lineTo(-190,78);c.lineTo(-140,66);c.lineTo(-138,98);c.lineTo(-92,76);c.bezierCurveTo(-40,86,20,60,30,10);c.closePath()}));
 A.feathers(f);A.pop();A.pop();
}
// who arrives when: x,y,scale,dir,time,look,calm
const GANG=[[126,1200,.78,1,4.45,9,0],[322,1200,.52,1,4.98,-10,1],[330,374,.44,1,4.72,9,0],[742,374,.44,-1,5.25,-10,1]];

// one shared clothes change, so the two tests differ only in material
function clothes(t){const o1=E.in(seg(t,.42,.74)),i2=E.out(seg(t,.56,.86)),o2=E.in(seg(t,1.0,1.36));return{
 a:o1<1?{by:o1*900,brot:-o1*.4,hx:-o1*900,hy:-o1*260,hrot:-o1*1.1}:null,b:i2>0&&o2<1?{by:(1-i2)*800+o2*900,brot:o2*.4,hy:-(1-i2)*760-o2*300,hx:o2*1000,hrot:o2*1.1+(1-i2)*.4}:null}}
const curlsAt=(t,mv)=>mv>0?H.lerp(1,.62,mv):t<1.12?.55:Math.max(.5,1+.5*Math.exp(-(t-1.12)*6)*Math.sin((t-1.12)*26));
function arrive(A,q,t){const t0=q[4]-.34,u=E.out(seg(t,t0,q[4]+.02));if(u<=0)return null;const x=H.lerp(q[0]-q[3]*620,q[0],u),y=H.lerp(q[1]-300,q[1],u);crow(A,x,y,q[2],q[3],{look:q[5],calm:q[6],flap:u<1?.45+.45*Math.sin(t*34):0,bob:u<1?0:-6*Math.abs(Math.sin((t-q[4])*5))});return[x,y]}
