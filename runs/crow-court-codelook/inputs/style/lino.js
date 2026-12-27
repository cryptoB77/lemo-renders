const LX0=44,LY0=128,LX1=1036,LY1=1600;let C=null;
const OCHRE=[226,172,74];
function painter(k,rd,oc){const all=[k,rd,oc];const out=(c,fn)=>{c.save();c.globalCompositeOperation='destination-out';c.fillStyle='#000';c.strokeStyle='#000';fn(c);c.fill();c.restore()};
 const fill=(c,fn)=>{c.save();c.fillStyle='#000';fn(c);c.fill();c.restore()};
 return{push(x,y,s,r=0,d=1){all.forEach(c=>{c.save();c.translate(x,y);c.rotate(r);c.scale(s*d,s)})},pop(){all.forEach(c=>c.restore())},
 ink:fn=>fill(k,fn),white:fn=>{all.forEach(c=>out(c,fn))},skin:fn=>{all.forEach(c=>out(c,fn))},col:(fn,n)=>{all.forEach(c=>out(c,fn));fill(n==='green'?oc:rd,fn)},beak:fn=>{out(k,fn);out(oc,fn);fill(rd,fn)},
 line:(fn,w)=>{k.save();k.lineWidth=w;k.lineCap='round';k.lineJoin='round';k.strokeStyle='#000';fn(k);k.stroke();k.restore()},
 halo:fn=>all.forEach(c=>{c.save();c.globalCompositeOperation='destination-out';c.lineWidth=26;c.lineJoin='round';fn(c);c.stroke();c.fill();c.restore()}),
 shade:R=>{k.save();k.fillStyle='#000';const r=H.rng(5);for(let i=0;i<15;i++){const a=-.55+i*.125,q=R-10,l=34+22*Math.sin(i*.7)+r()*12;tapered(k,line(Math.cos(a)*q,Math.sin(a)*q,Math.cos(a+.05)*(q-l),Math.sin(a+.05)*(q-l),.04),7,s=>1-s,6)}k.restore()},
 feathers:()=>{all.forEach(c=>{c.save();c.globalCompositeOperation='destination-out'});const r=H.rng(9);for(let row=0;row<4;row++)for(let i=0;i<4;i++){const x=-44+i*26-row*9,y=-34+row*30;for(const c of all)tapered(c,line(x,y,x-10-row*2,y+25,.18),8.5,lens,7)}all.forEach(c=>c.restore())}}}
function scene(si,t){const kc=H.layer(W,HH),k=kc.getContext('2d'),rc=H.layer(W,HH),rd=rc.getContext('2d');const oc=H.layer(W,HH),o=oc.getContext('2d');const A=painter(k,rd,o);
 // camera: never still
 const z=1+.03*seg(t,0,1.4)+.2*E.inOut(seg(t,1.45,2.2))*(1-E.inOut(seg(t,2.75,3.4)))+.05*sm(3.5,D,t);
 [k,rd,o].forEach(c=>{c.save();c.beginPath();c.rect(LX0,LY0,LX1-LX0,LY1-LY0);c.clip();c.save();c.translate(600,760);c.scale(z,z);c.translate(-600,-760)});
 const mv=E.inOut(seg(t,2.5,3.25)),fx=H.lerp(420,540,mv),fy=H.lerp(640,900,mv);
 // red sun with hand-cut rays
 o.fillStyle='#000';const n=22,spin=Math.floor(t*12)/12*.05;for(let i=0;i<n;i++){const a=i/n*TAU+spin,h=TAU/n*.27;o.beginPath();o.moveTo(fx+Math.cos(a)*250,fy+Math.sin(a)*250);o.lineTo(fx+Math.cos(a-h)*1500,fy+Math.sin(a-h)*1500);o.lineTo(fx+Math.cos(a+h)*1500,fy+Math.sin(a+h)*1500);o.closePath();o.fill()}
 const r=H.rng(40);k.fillStyle='#000';for(let i=0;i<70;i++){const a=r()*TAU,q=300+r()*r()*620,l=16+r()*26;tapered(k,line(fx+Math.cos(a)*q,fy+Math.sin(a)*q,fx+Math.cos(a)*(q+l),fy+Math.sin(a)*(q+l),.03),3+r()*3,lens,5)}
 const scold=t<1.5?Math.abs(Math.sin(t*13)):0;
 if(si===1){ // the poster
  const sw=.03*Math.exp(-(t-3.3)*3)*Math.sin((t-3.3)*16);A.push(540,350,1,sw);A.halo(P.rect(-300,20,600,832,6));A.ink(P.rect(-300,20,600,832,6));A.white(P.rect(-282,38,564,796));
  [k].forEach(c=>{c.fillStyle='#000';c.fillRect(-262,58,524,142);c.save();c.globalCompositeOperation='destination-out';carveText(c,'WANTED','400 96px "Archivo Black"',0,132,'center',2,4);c.restore();carveText(c,'FOR CROWNAPPING','400 45px "Archivo Black"',0,240,'center',0,8)});
  rd.fillStyle='#000';rd.fillRect(-262,284,524,506);A.pop();thief(A,540,900,.98,{look:-.2,sad:1,curls:.62,rot:sw});
 }else{const q=clothes(t);if(q.a)outfit(A,0,fx,fy,1,{...q.a,bodyOnly:1});if(q.b)outfit(A,1,fx,fy,1,{...q.b,bodyOnly:1});
  thief(A,fx,fy,H.lerp(1,.98,mv),{look:t<1.5?.9:H.lerp(.6,-.2,mv),rot:t<1.5?Math.sin(t*20)*.012:0,curls:curlsAt(t,mv),sad:t>1.4});
  if(q.a)outfit(A,0,fx,fy,1,{...q.a,hatOnly:1});if(q.b)outfit(A,1,fx,fy,1,{...q.b,hatOnly:1})}
 // rail
 k.fillStyle='#000';[rd,o].forEach(c=>{c.save();c.globalCompositeOperation='destination-out';c.fillRect(-200,1190,1600,900);c.restore()});k.fillRect(-200,1196,1600,900);
 k.save();k.globalCompositeOperation='destination-out';const g=H.rng(3);for(let i=0;i<46;i++){const x=g()*1200-60,y=1212+g()*40,l=60+g()*120;tapered(k,line(x,y,x+l,y+g()*4,.01),3+g()*3,lens,8)}
 k.fillRect(-200,1262,1600,7);for(let x=20;x<1100;x+=148)k.fillRect(x,1269,6,700);for(let i=0;i<120;i++){const x=g()*1100,y=1290+g()*320;if(y<1420&&x>120&&x<960)continue;tapered(k,line(x,y,x+g()*5,y+24+g()*46,.03),3+g()*3,lens,6)}k.restore();
 crow(A,872+48*mv,1200-46*Math.sin(Math.PI*mv),1,-1,{open:scold,bob:-scold*9,rot:-scold*.05,look:t>1.5&&t<2.3?8:11,ly:t<1.5?-3:-4});
 if(t<1.5)for(let i=0;i<3;i++){const a=-2.75+i*.34,u=scold;k.fillStyle='#000';tapered(k,line(664+Math.cos(a)*24,925+Math.sin(a)*24,664+Math.cos(a)*(56+30*u),925+Math.sin(a)*(56+30*u),0),12,lens,8)}
 GANG.forEach(q=>arrive(A,q,t));
 [k,rd,o].forEach(c=>{c.restore();c.restore()});
 [rd,o].forEach(c=>{c.save();c.globalCompositeOperation='destination-out';c.fillRect(0,0,W,LY0+14);c.fillRect(LX1-14,0,60,HH);c.fillRect(0,0,LX0+8,HH);c.restore()});
 k.lineWidth=16;k.strokeStyle='#000';k.strokeRect(LX0+8,LY0+8,LX1-LX0-16,LY1-LY0-16);
 const blur=(c,dx,dy,b)=>{const o=H.layer(W,HH),x=o.getContext('2d',{willReadFrequently:true});x.filter=`blur(${b}px)`;x.drawImage(c,dx,dy);return x.getImageData(0,0,W,HH).data};
 return{km:blur(kc,0,0,1.3),rm:blur(rc,4,-3,1.6),om:blur(oc,-3,3,1.6)}}
function outfitHat(A,k,x,y){outfit(A,k,x,y,1,{hatOnly:1})}
const PULL=[0,3.3],PEEL=.34;
function frame(ctx,t){
 if(!C){const p=H.layer(W,HH),x=p.getContext('2d'),r=H.rng(12);x.fillStyle=`rgb(${PAPER})`;x.fillRect(0,0,W,HH);for(let i=0;i<900;i++){const x0=r.range(-40,W),y0=r.range(-40,HH),a=r()*TAU,l=r.range(30,170);x.strokeStyle=r.chance(.65)?`rgba(255,252,240,${r.range(.25,.6)})`:`rgba(150,128,90,${r.range(.08,.2)})`;x.lineWidth=r.range(.5,1.8);x.beginPath();x.moveTo(x0,y0);x.quadraticCurveTo(x0+Math.cos(a)*l*.5+r.range(-15,15),y0+Math.sin(a)*l*.5+r.range(-15,15),x0+Math.cos(a)*l,y0+Math.sin(a)*l);x.stroke()}
  C={paper:x.getImageData(0,0,W,HH).data,f1:lowField(W,HH,31,120,213,.09),f2:lowField(W,HH,57,360,640,.35)}}
 let cur=0;PULL.forEach((p,i)=>{if(t>=p)cur=i});const peel=cur>0&&t<PULL[cur]+PEEL,front=peel?E.inOut(seg(t,PULL[cur],PULL[cur]+PEEL))*2250-80:1e9;
 const A=scene(cur,t),B=peel?scene(cur-1,t):null,{paper,f1,f2}=C,img=ctx.createImageData(W,HH),d=img.data,step=Math.floor(t*12);
 for(let y=0,i=0;y<HH;y++)for(let x=0;x<W;x++,i+=4){let cr=paper[i],cg=paper[i+1],cb=paper[i+2];const tooth=(f2[i]-128)/128,broad=(f1[i]-128)/128,streak=(f1[i+1]-128)/128,fine=(f2[i+2]-128)/128,hh=lhash(x,y,1),pg=1+(hh-.5)*.05+tooth*.015+streak*.018+broad*.012;cr*=pg;cg*=pg;cb*=pg;
  const u=x*.85+y*.55;if(peel){const dd=u-front;if(dd>-26&&dd<0){const v=1.04;d[i]=cr*v;d[i+1]=cg*v;d[i+2]=cb*v;d[i+3]=255;continue}if(dd<=-26&&dd>-90){const s=1-.3*(1+(dd+26)/64);cr*=s;cg*=s;cb*=s}}
  const M=u<front?A:B;const oa=M.om[i+3]/255;if(oa>.02){let cov=cl((oa-(.5+fine*.22))*4+.5)*cl(.82+broad*.12-(tooth>.7?.5:0));cr=cr*(1-cov)+cr*OCHRE[0]/255*cov;cg=cg*(1-cov)+cg*OCHRE[1]/255*cov;cb=cb*(1-cov)+cb*OCHRE[2]/255*cov}const ra=M.rm[i+3]/255;
  if(ra>.02){let cov=cl((ra-(.5+fine*.22))*4+.5),den=.86+broad*.12+(lhash(x,y,2+step)-.5)*.14;if(tooth+(lhash(x>>1,y>>1,3)-.5)*.9>.72)den*=.35;cov*=cl(den);cr=cr*(1-cov)+cr*RED[0]/255*cov;cg=cg*(1-cov)+cg*RED[1]/255*cov;cb=cb*(1-cov)+cb*RED[2]/255*cov}
  const ka=M.km[i+3]/255;if(ka>.02){let cov=cl((ka-(.5+fine*.25+(hh-.5)*.12))*4.5+.5),den=.96+broad*.05+streak*.04+(lhash(x,y,4+step)-.5)*.06;const salt=tooth*.75+(lhash(x>>1,y,5)-.5)*.7+Math.max(0,broad)*.35;if(salt>.78)den*=.2;else if(salt>.64)den*=.75;cov*=cl(den);cr=cr*(1-cov)+INKK[0]*cov;cg=cg*(1-cov)+INKK[1]*cov;cb=cb*(1-cov)+INKK[2]*cov}
  d[i]=cr;d[i+1]=cg;d[i+2]=cb;d[i+3]=255}
 ctx.putImageData(img,0,0);caption(ctx,t)}
