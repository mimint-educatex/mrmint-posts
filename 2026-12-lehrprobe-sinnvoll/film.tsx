// Lehrprobe: 20 Stunden fuer eine Stunde. Ein Motiv traegt alles: der Turm aus Vorbereitungsstunden.
// Bauen: bash tools/reel_remotion/bauen.sh 2026-12-lehrprobe-sinnvoll
import React from 'react';
import {AbsoluteFill,Easing,DG,WHITE,MINT,INK,GREY,RED,GOLD,HOLZ,BODENH,BODEND,L,lade,T,sp,lin,Zug,Tx,Pop,Figur,Svg,Box,txt,Kam,Titel,Haken,Blatt,reel} from './basis';
import worte from './worte.json';
lade(worte);

const F=['#4682a0','#2ca89e','#cd825f'];
// n Stundenbloecke auf dem Boden bei y=b
const Turm=({x,b,n,w=230,h=30,c,strich=false}:any)=><g>{[...Array(Math.ceil(n))].map((_,i)=>{const q=Math.min(1,n-i);
 return <rect key={i} x={x-w/2+Math.sin(i*2.3)*5} y={b-(i+1)*h-(1-q)*60} width={w} height={h-3} rx={6} opacity={q} fill={strich?'none':c||(i%2?'#f4efe0':'#dfe9e5')} stroke={strich?GREY:INK} strokeWidth={4} strokeDasharray={strich?'10 9':undefined}/>;})}</g>;
const Stunde=({x,b,w=150,h=46,p=1}:any)=><Pop p={p} x={x} y={b}><rect x={x-w/2} y={b-h} width={w} height={h} rx={9} fill={GOLD} stroke={INK} strokeWidth={5}/></Pop>;

// 1: Der Turm waechst, die Kamera faehrt zurueck, daneben eine einzige Stunde
const S1=({t}:{t:number})=>{const te=T(1,'eine'); const n=lin(t,-0.1,1.75,4,20,Easing.linear), k=lin(t,0,1.9);
 const z=2.1-1.1*k, std=Math.round(n);
 return <AbsoluteFill style={{background:'linear-gradient(#0a2f26 0%,#104839 45%,#175241 100%)'}}>
  <Kam z={z} cx={670-130*k} cy={1058-172*k}><Svg><rect x={-600} y={1212} width={2400} height={1200} fill={BODEND}/>
   <Turm x={800} b={1212} n={n}/>
   <Figur x={505} y={1212-82} s={150} c={MINT} t={t} look={1} art={t<1?'oh':t<te?'neutral':'muede'}/>
   <Stunde x={190} b={1212} p={sp(t,te-0.05,10,200)}/>
  </Svg></Kam>
  <Box x={0} y={0} w={1080} h={640} style={{background:'linear-gradient(rgba(10,47,38,1) 80%,rgba(10,47,38,0))'}}/>
  <Titel s={'10 bis 20 Stunden'} y={305} size={106}/><Titel s={'für EINE Lehrprobe.'} y={425} size={98} c={GOLD}/>
  <Svg><g opacity={lin(t,1.1,1.6)}><Tx x={485} y={720} s={88} c={WHITE}>{std} Std.</Tx><Tx x={485} y={792} s={42} c="#bfe0d7">Vorbereitung</Tx></g>
   <g opacity={lin(t,te,te+0.3)}><Tx x={190} y={1040} s={64} c={GOLD}>1 Std.</Tx><Tx x={190} y={1100} s={40} c="#bfe0d7">Unterricht</Tx></g></Svg>
 </AbsoluteFill>;};

// Die drei Schichten des Turms. auf: 0 geschlossen, 1 geoeffnet; an[i]: Schicht ist benannt
const Schicht=({x,y,w,h,c,an,children}:any)=><g><path d={`M ${x} ${y} l 34 -26 h ${w} l -34 26 Z`} fill={c} stroke={INK} strokeWidth={5} strokeLinejoin="round" opacity={1}/><path d={`M ${x+w} ${y} l 34 -26 v ${h} l -34 26 Z`} fill={c} stroke={INK} strokeWidth={5} strokeLinejoin="round"/><path d={`M ${x+w} ${y} l 34 -26 v ${h} l -34 26 Z`} fill="#000" opacity={0.22}/>
 <rect x={x} y={y} width={w} height={h} fill={c} stroke={INK} strokeWidth={5}/><g opacity={1-an}><rect x={x+3} y={y+3} width={w-6} height={h-6} fill="#e7eeea"/>{[1,2,3,4,5].map(i=><path key={i} d={`M ${x} ${y+h*i/6} h ${w}`} stroke={INK} strokeWidth={4}/>)}</g><g opacity={an}>{children}</g></g>;
const S2=({t}:{t:number})=>{const tz=T(2,'Ziel'),ts=T(2,'sehen'),ta=T(2,'Aufbau'),tm=T(2,'Methoden'),tk=T(2,'kennt'); const auf=sp(t,T(2,'viel')-0.05,16,70);
 const x=130,w=760,h=196; const y=(i:number)=>1212-h-i*(h+46*auf)-6;
 return <AbsoluteFill style={{background:'#dcf0ea'}}><Titel s="Was steckt da drin?" c={DG} size={98}/>
  <Svg><rect x={0} y={1212} width={1080} height={708} fill={BODENH}/>
   <Schicht x={x} y={y(0)} w={w} h={h} c={F[0]} an={lin(t,tz-0.1,tz+0.2)}><Tx x={x+50} y={y(0)+h/2} s={92} c={WHITE} a="start">Ziel</Tx>
     {[74,50,26].map((r,i)=><circle key={r} cx={x+600} cy={y(0)+h/2} r={r} fill={i%2?WHITE:RED}/>)}
     {t>ts-0.25&&<g transform={`translate(${(1-lin(t,ts-0.25,ts,0,1,Easing.in(Easing.quad)))*260} ${-(1-lin(t,ts-0.25,ts,0,1,Easing.in(Easing.quad)))*200})`}><path d={`M ${x+600} ${y(0)+h/2} l 96 -70`} stroke={INK} strokeWidth={10} strokeLinecap="round"/><path d={`M ${x+680} ${y(0)+h/2-58} l 42 -6 m -42 6 l 10 -42`} stroke={GOLD} strokeWidth={10} strokeLinecap="round"/></g>}</Schicht>
   <Schicht x={x} y={y(1)} w={w} h={h} c={F[1]} an={lin(t,ta-0.15,ta+0.15)}><Tx x={x+50} y={y(1)+h/2} s={92} c={WHITE} a="start">Aufbau</Tx>
     {[0,1,2].map(i=>{const p=sp(t,ta+0.1+i*0.18,12,200);return <Pop key={i} p={p} x={x+470+i*100} y={y(1)+150}><rect x={x+425+i*100} y={y(1)+118-i*40} width={92} height={46+i*40} rx={8} fill={GOLD} stroke={INK} strokeWidth={5}/></Pop>;})}</Schicht>
   <Schicht x={x} y={y(2)} w={w} h={h} c={F[2]} an={lin(t,tm-0.15,tm+0.15)}><Tx x={x+40} y={y(2)+h/2} s={80} c={WHITE} a="start">Methoden</Tx>
     {[0,1,2].map(i=><Figur key={i} x={x+525+i*88} y={y(2)+h-58} schatten={false} s={88} c={['#e6be5a','#4682a0','#968cbe'][i]} t={t} phase={i} art={t>tk-0.5+i*0.12?'froh':'neutral'}/>)}</Schicht>
  </Svg></AbsoluteFill>;};

// 3: Das Arbeitsblatt kippt um und liegt als duennes Blatt obenauf
const S3=({t}:{t:number})=>{const ta=T(3,'Arbeitsblatt'),tu=T(3,'Unwichtigste'); const k=lin(t,ta+0.55,tu-0.1,0,1,Easing.inOut(Easing.cubic));
 const x=150,w=560,h=128; const top=1212-3*h;
 return <AbsoluteFill style={{background:'#dcf0ea'}}><Titel s={'Und das perfekte\nArbeitsblatt?'} c={DG} size={88}/>
  <Svg><rect x={0} y={1212} width={1080} height={708} fill={BODENH}/>
   {['Ziel','Aufbau','Methoden'].map((s,i)=><Schicht key={s} x={x} y={1212-(i+1)*h} w={w} h={h} c={F[i]} an={1}><Tx x={x+w/2} y={1212-(i+0.5)*h} s={66} c={WHITE}>{s}</Tx></Schicht>)}
   <Figur x={900} y={1212-80} s={145} c={MINT} t={t} look={-1} art={t>tu?'froh':'neutral'}/></Svg>
  <div style={{position:'absolute',left:0,top:0,width:1080,perspective:1500,perspectiveOrigin:'447px 700px'}}>
   <Box x={250} y={445+k*(top-445-222)} w={380} h={400} style={{transform:`rotateX(${k*86}deg) scale(${1+0.35*k},1)`}}><svg width={380} height={400} style={{overflow:'visible'}}><Blatt x={0} y={0} w={380} h={400} n={6} fuell={lin(t,-0.1,ta+0.5,0.15,1,Easing.linear)}/>
     {[0,1,2,3].map(i=><rect key={i} x={-34} y={i*100} width={30} height={100} fill={GOLD} stroke={INK} strokeWidth={3}/>)}</svg></Box></div>
 </AbsoluteFill>;};

// 4: Schwenk vom Alltag (kleine Stunden) zur Lehrprobe (Turm und Pruefer)
const S4=({t}:{t:number})=>{const tn=T(4,'niemand'),tp=T(4,'Aber'),tk=T(4,'kannst'),tz=T(4,'Zeit'); const k=lin(t,tp-0.1,tp+0.85);
 const art=t>tk?'froh':'neutral';
 return <AbsoluteFill style={{background:'#dcf0ea',overflow:'hidden'}}><div style={{position:'absolute',left:-1080*k,top:0,width:2160,height:1920}}>
  <Titel s="Im Alltag?" c={DG} size={104}/><div style={{position:'absolute',left:1080,top:0}}><Titel s="In der Lehrprobe" c={DG} size={104}/></div>
  <svg width={2160} height={1920} style={{position:'absolute',left:0,top:0}}><rect x={0} y={1212} width={2160} height={708} fill={BODENH}/>
   <Figur x={760} y={1018} s={190} schatten={false} c={MINT} t={t} look={-1} art={t>tn?'froh':'neutral'}/>
   {['Mo','Di','Mi','Do','Fr'].map((d,i)=>{const x=150+i*195;return <g key={d}><Tx x={x} y={1168} s={46} c={DG}>{d}</Tx><path d={`M ${x-80} 1130 h 160`} stroke={HOLZ} strokeWidth={12} strokeLinecap="round"/><Stunde x={x} b={1124} w={140} h={44} p={sp(t,-0.1+i*0.08,13,190)}/></g>;})}
   <g opacity={lin(t,0.3,0.7)}><Turm x={345} b={1076} n={18} w={140} strich/></g>
   <Zug d="M 235 960 L 455 660" t={t} at={tn-0.05} dur={0.25} c={RED} w={22}/><Zug d="M 235 660 L 455 960" t={t} at={tn+0.15} dur={0.25} c={RED} w={22}/>
   <Turm x={1260} b={1212} n={20} w={190}/>
   <Figur x={1490} y={1212-94} s={170} c={MINT} t={t} look={1} art={art as any}/>
   {[0,1,2].map(i=><Figur key={i} x={1750+i*135} y={1090-(i%2)*6} s={112} c={['#4682a0','#968cbe','#cd825f'][i]} t={t} phase={i} look={-1} art={t>tz?'froh':'neutral'}/>)}
   <rect x={1665} y={1128} width={440} height={84} rx={10} fill={HOLZ} stroke={INK} strokeWidth={6}/><Tx x={1885} y={1170} s={48} c={WHITE}>Prüfer</Tx>
   {t>tk-0.15&&<Pop p={sp(t,tk-0.1,11,190)} x={1540} y={960}><path d="M 1430 640 h 560 a 30 30 0 0 1 30 30 v 130 a 30 30 0 0 1 -30 30 h -380 l -60 62 l 4 -62 h -124 a 30 30 0 0 1 -30 -30 v -130 a 30 30 0 0 1 30 -30 Z" fill={WHITE} stroke={MINT} strokeWidth={8}/><Tx x={1710} y={736} s={62} c={DG}>Das kann ich!</Tx></Pop>}
  </svg></div></AbsoluteFill>;};

// 5: Der Turm wird von Stunde zu Stunde niedriger, gut bleiben alle
const S5=({t}:{t:number})=>{const tp=T(5,'plant'),tg=T(5,'gute'); const H=[20,13,8,5,3];
 const weg=lin(t,0.5,2.7,0,4,Easing.linear), i0=Math.min(3,Math.floor(weg)), q=weg-i0; const X=(i:number)=>130+i*205, Y=(i:number)=>1212-H[i]*30;
 const px=X(i0)+(X(i0+1)-X(i0))*q, py=Y(i0)+(Y(i0+1)-Y(i0))*Math.pow(q,1.6)-Math.sin(Math.PI*q)*46;
 return <AbsoluteFill style={{background:'#dcf0ea'}}><Titel s={'Und danach?'} c={DG} size={108}/>
  <Svg><rect x={0} y={1212} width={1080} height={708} fill={BODENH}/>
   {H.map((n,i)=><g key={i} opacity={i?lin(t,0.3+i*0.5-0.35,0.3+i*0.5):1}><Turm x={X(i)} b={1212} n={n} w={165} c={i?undefined:'#cfdcd7'}/></g>)}
   <Haken x={X(4)} y={1212-H[4]*30-245} s={48} p={sp(t,tg-0.1,11,210)}/>
   <Figur x={px} y={py-50} s={90} schatten={false} c={MINT} t={t} look={1}/>
   <g opacity={lin(t,tp+0.6,tp+1)}><Tx x={800} y={640} s={62} c={DG}>weniger</Tx><Tx x={800} y={710} s={62} c={DG}>Aufwand</Tx></g>
  </Svg></AbsoluteFill>;};

// 6: Waage pendelt sich ein, keine Vorauswahl
const S6=({t}:{t:number})=>{const a=-9*Math.cos((t+0.13)*3.1)*Math.max(0,1-(t+0.13)/2.0), r=a*Math.PI/180; const lx=540-300*Math.cos(r),ly=620-300*Math.sin(r),rx=540+300*Math.cos(r),ry=620+300*Math.sin(r);
 const Schale=({x,y,s,children}:any)=><g><path d={`M ${x} ${y} L ${x-130} ${y+330} M ${x} ${y} L ${x+130} ${y+330}`} stroke={WHITE} strokeWidth={6}/><path d={`M ${x-160} ${y+330} h 320 q -30 62 -160 62 q -130 0 -160 -62 Z`} fill={GOLD} stroke={INK} strokeWidth={5}/>{children}<Tx x={x} y={y+440} s={54} c={WHITE}>{s}</Tx></g>;
 return <AbsoluteFill style={{background:DG}}><Titel s="War es dir" size={92}/><Titel s="den Aufwand wert?" y={312} size={104} c={GOLD}/>
  <Svg><rect x={0} y={1212} width={1080} height={708} fill={BODEND}/><path d="M 540 620 V 1196" stroke={WHITE} strokeWidth={18}/><rect x={400} y={1188} width={280} height={26} rx={10} fill={WHITE}/>
   <path d={`M ${lx} ${ly} L ${rx} ${ry}`} stroke={WHITE} strokeWidth={16} strokeLinecap="round"/><circle cx={540} cy={620} r={22} fill={GOLD}/>
   <Schale x={lx} y={ly} s="Aufwand"><Turm x={lx} b={ly+328} n={9} w={130} h={22}/></Schale>
   <Schale x={rx} y={ry} s="Ertrag">{[0,1,2].map(i=><Stunde key={i} x={rx+(i===2?0:(i*2-1)*58)} b={ry+(i===2?276:328)} w={108} h={50}/>)}</Schale>
  </Svg></AbsoluteFill>;};

export default reel({szenen:[S1,S2,S3,S4,S5,S6],hell:[2,3,4,5],zoom:[2],
 schluessel:/^(zwanzig|einzige|Ziel|Aufbau|Methoden|Arbeitsblatt|Unwichtigste|Alltag|Prüfer|kannst|weniger|wert)/,
 gruppen:{1:[4,1,3,1],2:[4,2,4,2,3,2,3,3],3:[3,2,2],4:[5,5,3,3,2],5:[5,2,3,2],6:[3,3]}});
