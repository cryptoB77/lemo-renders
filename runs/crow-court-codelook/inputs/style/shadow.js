const GEL={red:'rgb(214,40,24)',green:'rgb(92,150,62)',skin:'rgb(255,176,112)',beak:'rgb(255,150,40)'};
function painter(p,g){const both=[p,g];const cutp=(c,fn)=>{c.save();c.globalCompositeOperation='destination-out';c.fillStyle='#000';fn(c);c.fill();c.restore()};
 const gel=(fn,n)=>{cutp(p,fn);cutp(g,fn);g.save();g.fillStyle=GEL[n];fn(g);g.fill();g.restore()};
 return{push(x,y,s,r=0,d=1){both.forEach(c=>{c.save();c.translate(x,y);c.rotate(r);c.scale(s*d,s)})},pop(){both.forEach(c=>c.restore())},
 ink:fn=>{p.save();p.fillStyle=INK;fn(p);p.fill();p.restore()},white:fn=>{cutp(p,fn);cutp(g,fn)},skin:fn=>gel(fn,'skin'),col:gel,beak:fn=>gel(fn,'beak'),
 line:(fn,w)=>{p.save();p.lineWidth=w;p.lineCap='round';p.lineJoin='round';p.strokeStyle=INK;fn(p);p.stroke();p.restore()},
 halo:fn=>both.forEach(c=>{c.save();c.globalCompositeOperation='destination-out';c.lineWidth=14;fn(c);c.stroke();c.fill();c.restore()}),
 shade:R=>{p.save();p.fillStyle=INK;for(let i=0;i<9;i++){const a=.15+i*.16;tear(p,Math.cos(a)*(R-8),Math.sin(a)*(R-8),26,9,a+Math.PI)}p.restore()},
 feathers:()=>{both.forEach(c=>{c.save();c.globalCompositeOperation='destination-out';c.fillStyle='#000'});for(let row=0;row<4;row++)for(let i=0;i<4;i++)for(const c of both)tear(c,-42+i*27-row*8,-34+row*30,22,9,1.9);both.forEach(c=>c.restore())}}}
function frame(ctx,t){const st=begin(W,HH),P0=lay('P',W,HH),p=P0.getContext('2d'),g=st.G.getContext('2d'),A=painter(p,g);
 lamp(ctx,W,HH,t,1.08,.0);
 const z=1+.03*seg(t,0,1.4)+.2*E.inOut(seg(t,1.45,2.2))*(1-E.inOut(seg(t,2.75,3.4)))+.05*sm(3.5,D,t);
 [p,g].forEach(c=>{c.save();c.translate(600,760);c.scale(z,z);c.translate(-600,-760)});
 const mv=E.inOut(seg(t,2.5,3.25)),fx=H.lerp(420,540,mv),fy=H.lerp(640,900,mv),scold=t<1.5?Math.abs(Math.sin(t*13)):0;
 const clipB=()=>[p,g].forEach(c=>{c.save();c.beginPath();c.rect(-300,-900,1800,2104);c.clip()}),unclip=()=>[p,g].forEach(c=>c.restore());clipB();
 // clothes travel on their own rods
 const rods=[],q=clothes(t);if(q.a)outfit(A,0,fx,fy,1,{...q.a,bodyOnly:1});if(q.b)outfit(A,1,fx,fy,1,{...q.b,bodyOnly:1});
 unclip();
 // poster drops on its cords
 const pd=E.out(seg(t,3.2,3.5)),py=H.lerp(-1000,350,pd),sw=t>3.45?.035*Math.exp(-(t-3.45)*2.2)*Math.sin((t-3.45)*13):0;
 if(pd>0){A.push(540,py,1,sw);A.line(c=>{c.beginPath();c.moveTo(-220,30);c.lineTo(-220,-900);c.moveTo(220,30);c.lineTo(220,-900)},5);A.ink(P.rect(-316,10,632,860,14));
  for(let i=0;i<25;i++){A.ink(P.circ(-312+i*26,10,15));A.ink(P.circ(-312+i*26,870,15))}for(let i=1;i<33;i++){A.ink(P.circ(-316,10+i*26,15));A.ink(P.circ(316,10+i*26,15))}
  A.col(P.rect(-262,284,524,506,8),'red');A.pop();
  [p].forEach(c=>{c.save();c.translate(540,py);c.rotate(sw);c.globalCompositeOperation='destination-out';c.fillStyle='#000';c.textAlign='center';c.textBaseline='middle';c.font='400 126px "IM Fell English SC"';c.fillText('Wanted',0,122);c.lineWidth=3;c.strokeText('Wanted',0,122);c.font='400 66px "IM Fell English SC"';c.fillText('for crownapping',0,226);c.lineWidth=1.6;c.strokeText('for crownapping',0,226);for(let i=0;i<21;i++)for(const y of [44,824]){c.beginPath();c.arc(-270+i*27,y,4,0,TAU);c.fill()}c.restore()});}
 thief(A,fx,fy,H.lerp(1,.98,mv),{look:t<1.5?.9:H.lerp(.6,-.2,mv),rot:(t<1.5?Math.sin(t*20)*.012:0)+sw,curls:curlsAt(t,mv),sad:t>1.4});
 if(t<1.2)rods.push([fx+40,fy+165,6]);
 if(q.a)outfit(A,0,fx,fy,1,{...q.a,hatOnly:1});if(q.b)outfit(A,1,fx,fy,1,{...q.b,hatOnly:1});
 // perch
 A.ink(P.rect(-200,1198,1500,40));for(let x=-20;x<1120;x+=30)A.white(P.circ(x,1218,5));for(let x=0;x<1100;x+=60){A.ink(P.circ(x,1238,24));A.white(P.circ(x,1243,7))}
 crow(A,872+48*mv,1200-46*Math.sin(Math.PI*mv),1,-1,{open:scold,bob:-scold*9,rot:-scold*.05,look:11,ly:-4});rods.push([880+48*mv,1090,6]);
 if(t<1.5)for(let i=0;i<3;i++){const a=-2.75+i*.34;A.line(c=>{c.beginPath();c.moveTo(664+Math.cos(a)*26,925+Math.sin(a)*26);c.lineTo(664+Math.cos(a)*(56+30*scold),925+Math.sin(a)*(56+30*scold))},9)}
 GANG.forEach(q=>{const v=arrive(A,q,t);if(v&&q[1]>900)rods.push([v[0],v[1]-70,5])});
 [p,g].forEach(c=>c.restore());
 rods.forEach(([x,y,w])=>st.rods.push([600+(x-600)*z,760+(y-760)*z,w]));
 const s=st.S.getContext('2d');s.drawImage(P0,0,0);
 // the poster hides the rods behind it by design: rods only drop below the perch
 st.rods=st.rods.map(r=>[r[0],Math.max(r[1],1240),r[2]]);
 const v=valance(W);s.drawImage(v,0,0,W,80,0,0,W*1,96);s.save();s.translate(0,HH-260);s.scale(1,2.4);s.drawImage(ground(W),0,0);s.restore();
 end(ctx,st,t);caption(ctx,t)}
function hatOnly(A,k,x,y,hy,rot){outfit(A,k,x,y,1,{hy,hrot:rot,hatOnly:1})}
