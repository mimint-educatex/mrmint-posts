// Lehrwerk statt alles selbst machen. Motiv: das Buch bleibt, wenn die Blaetterwand faellt.
// Bauen: bash tools/reel_remotion/bauen.sh 2026-12-lehrwerk-checkliste
import React from 'react';
import {AbsoluteFill,Easing,DG,WHITE,MINT,INK,GREY,RED,GOLD,HELL,HOLZ,BODENH,BODEND,lade,T,sp,lin,Zug,Tx,Pop,Figur,Svg,Box,txt,Kam,Titel,Haken,Blatt,Buch,reel} from './basis';
import worte from './worte.json';
lade(worte);
const Stift=({x,y,z=1}:any)=><g transform={`translate(${x} ${y}) rotate(-38) scale(${z})`}><path d="M 0 0 l 26 -13 v 26 Z" fill="#f3d9b0" stroke={INK} strokeWidth={3}/><rect x={26} y={-13} width={120} height={26} fill={GOLD} stroke={INK} strokeWidth={4}/><rect x={146} y={-13} width={22} height={26} rx={6} fill={RED} stroke={INK} strokeWidth={4}/></g>;

// 1: Ein Blatt entsteht, dann sieht man die ganze Wand. Bei "Muss es nicht" faellt sie, das Buch bleibt
const S1=({t}:{t:number})=>{const tv=T(1,'viele'),tm=T(1,'es')-0.24; const k=lin(t,tv-0.4,tv+1.2); const C=8,R=4,bw=112,bh=142; const X=(i:number)=>46+i*125,Y=(j:number)=>570+j*157; const hx=X(3)+bw/2,hy=Y(1)+bh/2;
 const z=Math.exp(Math.log(4)*(1-k)); const f0=lin(t,-0.35,tv-0.3,0,1,Easing.linear), zeile=Math.min(5.99,f0*6), zi=Math.floor(zeile), zq=zeile-zi;
 return <AbsoluteFill style={{background:'linear-gradient(#0a2f26 0%,#104839 45%,#175241 100%)'}}>
  <Kam z={z} cx={hx+(540-hx)*k} cy={hy+(886-hy)*k} my={886}><Svg>
   {[...Array(C*R)].map((_,i)=>{const c=i%C,r=Math.floor(i/C),held=c===3&&r===1; const d=Math.hypot(c-3,(r-1)*1.3); const fu=held?f0:lin(t,tv+0.1+d*0.27,tv+0.75+d*0.27,0,1,Easing.linear); const g=Math.max(0,t-tm-((i*7)%11)*0.022); const y=Y(r)+g*g*2600, rot=g*((i%2?1:-1)*(70+(i%5)*25));
     return y<2100&&<g key={i} transform={`rotate(${rot} ${X(c)+bw/2} ${y+bh/2})`}><Blatt x={X(c)} y={y} w={bw} h={bh} fuell={fu} bg={fu>0?WHITE:'#c9dcd5'} c="#8fa29c"/></g>;})}
   {k<0.5&&<g opacity={1-2*k}><Stift x={X(3)+bw*(0.13+(zi%3===2?0.48:0.74)*zq)} y={Y(1)+bh*(0.16+0.72*zi/5.6)} z={0.34}/></g>}
  </Svg></Kam>
  <Svg><path d="M 0 1212 H 1080 V 1920 H 0 Z" fill={BODEND}/>
   {t<tm+0.2&&<g opacity={k}><Figur x={602} y={1212-77} s={140} c={MINT} t={t} art="muede"/></g>}
   {t>=tm+0.1&&<><Pop p={sp(t,tm+0.15,11,150)} x={430} y={1212}><Buch x={250} y={760} w={350} h={450}/></Pop><Figur x={800} y={1212-99} s={180} c={MINT} t={t} look={-1} art="froh"/></>}</Svg>
  <Box x={0} y={0} w={1080} h={570} style={{background:'linear-gradient(rgba(10,47,38,1) 88%,rgba(10,47,38,0))'}}/>
  {t<tm-0.02?<Titel s="Jedes Blatt" y={305} size={100}/>:<Titel s="Jedes Blatt selbst gemacht?" y={318} size={72}/>}{t<tm-0.02?<Titel s="selbst gemacht?" y={415} size={108} c={GOLD}/>:<div style={{position:'absolute',left:0,top:0,width:1080,height:600,transformOrigin:'540px 470px',transform:`scale(${0.85+0.15*sp(t,tm-0.02,9,200)})`}}><Titel s="Muss es nicht!" y={415} size={112} c={GOLD}/></div>}
 </AbsoluteFill>;};

// 2: Buch klappt auf, drei Register kommen beim gesprochenen Wort heraus
const S2=({t}:{t:number})=>{const au=lin(t,T(2,'Schulbuch'),T(2,'Schulbuch')+1.4); const R:[string,string][]=[['Klassenstufe',GOLD],['Bundesland','#e9a07f'],['Bildungsplan','#9cc3dd']];
 return <AbsoluteFill style={{background:'#dcf0ea'}}><Titel s={'Im Idealfall\ngemacht für:'} c={DG} size={86}/>
  <Svg><rect x={0} y={1212} width={1080} height={708} fill={BODENH}/>
   <clipPath id="re"><rect x={588} y={400} width={600} height={812}/></clipPath><g clipPath="url(#re)">{R.map(([s,c],i)=>{const p=sp(t,T(2,s)-0.12,14,130),y=560+i*195; return <g key={s} transform={`translate(${-400*(1-p)} 0)`}><rect x={520} y={y} width={510} height={130} rx={22} fill={c} stroke={INK} strokeWidth={6}/><Tx x={800} y={y+67} s={62} c={INK}>{s}</Tx></g>;})}</g>
   <rect x={66} y={488} width={524} height={718} rx={16} fill={MINT} stroke={INK} strokeWidth={7}/><rect x={92} y={505} width={470} height={690} rx={12} fill="#f6f1e2" stroke={INK} strokeWidth={6}/>{[...Array(8)].map((_,i)=><path key={i} d={`M 175 ${590+i*72} h ${i%3===2?190:320}`} stroke="#cfc8b2" strokeWidth={14} strokeLinecap="round"/>)}</Svg>
  <div style={{position:'absolute',left:0,top:0,width:1080,perspective:1900,perspectiveOrigin:'420px 850px'}}><Box x={66} y={488} w={524} h={718} style={{transformOrigin:'0% 50%',transform:`rotateY(${-au*104}deg)`,opacity:1-lin(au,0.82,1)}}><svg width={524} height={718} style={{overflow:'visible'}}><Buch x={0} y={0} w={524} h={718}/></svg></Box></div>
 </AbsoluteFill>;};

// 3: Dasselbe Buch im Unterricht, der Besuch nickt
const S3=({t}:{t:number})=>{const tn=T(3,'nicht'); const ok=t>tn;
 return <AbsoluteFill style={{background:'#dcf0ea'}}>
  <Kam z={1}><Svg><rect x={-900} y={1212} width={2900} height={1400} fill={BODENH}/>
   <Figur x={165} y={1212-99} s={180} c={MINT} t={t} look={1} art={ok?'froh':'neutral'}/><Buch x={290} y={760} w={265} h={355}/><path d="M 268 1122 h 308 M 422 1122 v 90" stroke={HOLZ} strokeWidth={16} strokeLinecap="round"/>
   {[0,1,2].map(i=><g key={i} transform={`rotate(${ok?Math.max(0,Math.sin((t-tn-i*0.1)*9))*6*(t<tn+1.4?1:0):0} ${682+i*142} 1120)`}><Figur x={682+i*142} y={1078} s={122} schatten={false} c={['#4682a0','#968cbe','#cd825f'][i]} t={t} phase={i} look={-1} art={ok?'froh':'neutral'}/></g>)}
   <rect x={600} y={1118} width={450} height={94} rx={10} fill={HOLZ} stroke={INK} strokeWidth={6}/><Tx x={825} y={1166} s={50} c={WHITE}>Besuch</Tx>
   <Haken x={552} y={766} s={50} p={sp(t,T(3,'passt')-0.15,10,210)}/></Svg></Kam>
  <Box x={0} y={0} w={1080} h={440} style={{background:'linear-gradient(#dcf0ea 90%,rgba(220,240,234,0))'}}/><Titel s={'Auch im\nUnterrichtsbesuch?'} c={DG} size={92}/></AbsoluteFill>;};

// 4: Erst die Luecke im Buch, dann die Treppe mit eigenen Blaettern als Zwischenstufen
const S4=({t}:{t:number})=>{const tg=T(4,'Grenzen'),tw=T(4,'wenig'),to=T(4,'oder'),tx=T(4,'große'); const k=lin(t,to-0.1,to+0.6); const st=(i:number)=>sp(t,tx+0.05+i*0.2,13,170);
 const H=lin(t,tx+0.25,tx+1.25,0,4,Easing.linear), P:[number,number][]=[[1210,1212],[1375,1094],[1540,976],[1705,858],[1900,740]]; const j=Math.min(3,Math.floor(H)),q=H-j; const fx=P[j][0]+(P[j+1][0]-P[j][0])*q, fy=P[j][1]+(P[j+1][1]-P[j][1])*Math.min(1,q*1.5)-Math.sin(Math.PI*q)*46;
 return <AbsoluteFill style={{background:'#dcf0ea',overflow:'hidden'}}><Titel s={'Wann lohnt sich\nein eigenes Blatt?'} c={DG} size={86}/>
  <svg width={2160} height={1920} style={{position:'absolute',left:-1080*k,top:0}}><rect x={0} y={1212} width={2160} height={708} fill={BODENH}/>
   <rect x={110} y={450} width={860} height={745} rx={20} fill="#f6f1e2" stroke={INK} strokeWidth={7}/><rect x={110} y={450} width={46} height={745} fill={MINT} stroke={INK} strokeWidth={6}/><Tx x={205} y={520} s={56} c={DG} a="start">Übungen im Buch</Tx>
   {[...Array(8)].map((_,i)=>{const x=200+(i%4)*186,y=590+Math.floor(i/4)*290; const p=i<2?1:sp(t,tw+0.05+(i-2)*0.12,13,180); return <g key={i}>{i>1&&<rect x={x} y={y} width={160} height={240} rx={14} fill="none" stroke={t>tg?RED:'#cbbf9d'} strokeWidth={6} strokeDasharray="18 14" opacity={lin(t,0.25+i*0.15,0.5+i*0.15)}/>}<Pop p={p} x={x+80} y={y+120}><Blatt x={x} y={y} w={160} h={240} n={4} bg={i<2?WHITE:HELL} c={i<2?'#b9c6c2':'#d1b45e'}/></Pop></g>;})}
   <rect x={1455} y={976} width={330} height={236} fill={MINT} stroke={INK} strokeWidth={6}/><rect x={1785} y={740} width={330} height={472} fill={MINT} stroke={INK} strokeWidth={6}/>
   {[[1290,1094,165,118],[1620,858,165,118]].map((r,i)=><Pop key={i} p={st(i)} x={r[0]+82} y={r[1]+118}><rect x={r[0]} y={r[1]} width={r[2]} height={r[3]} fill={HELL} stroke={INK} strokeWidth={6}/>{[0,1,2].map(n=><path key={n} d={`M ${r[0]+24} ${r[1]+32+n*28} h ${n===2?60:112}`} stroke="#d1b45e" strokeWidth={9} strokeLinecap="round"/>)}</Pop>)}
   <Figur x={fx} y={fy-61} s={110} schatten={false} c="#e6a04a" t={t} look={1} art={H>0.1?'froh':'neutral'}/>
   <Tx x={1310} y={620} s={60} c={DG} op={lin(k,0.7,1)}>Schritte</Tx><Tx x={1310} y={690} s={60} c={DG} op={lin(k,0.7,1)}>zu groß?</Tx>
  </svg></AbsoluteFill>;};

// 5: Woche: zuerst die eigenen Blaetter, dann das Buch
const S5=({t}:{t:number})=>{const te=T(5,'erstelle'),tn=T(5,'nicht'); const art=['b','B','b','b','B'],at=[te,tn,te+0.3,te+0.6,tn+0.35];
 return <AbsoluteFill style={{background:'#dcf0ea'}}><Titel s="Bei mir: beides" c={DG} size={108}/>
  <Svg><rect x={0} y={1212} width={1080} height={708} fill={BODENH}/>{['Mo','Di','Mi','Do','Fr'].map((d,i)=>{const x=40+i*202,p=sp(t,at[i]-0.05,14,150);return <g key={d}><rect x={x} y={430} width={190} height={385} rx={18} fill={WHITE} stroke={INK} strokeWidth={5}/><Tx x={x+95} y={482} s={54} c={DG}>{d}</Tx>
    <Pop p={p} x={x+95} y={640}>{art[i]==='b'?<Blatt x={x+30} y={535} w={130} h={170} n={5} bg={HELL} c="#d1b45e"/>:<Buch x={x+30} y={535} w={130} h={170} s="" />}<Tx x={x+95} y={762} s={46} c={art[i]==='b'?'#a77a10':'#1c7b74'}>{art[i]==='b'?'selbst':'Buch'}</Tx></Pop></g>;})}
   <Figur x={540} y={1044} s={164} schatten={false} c={MINT} t={t} look={t>tn?1:-1}/><rect x={210} y={1126} width={660} height={86} rx={12} fill={HOLZ} stroke={INK} strokeWidth={6}/></Svg></AbsoluteFill>;};

// 6: Zwei gleich helle Karten
const S6=({t}:{t:number})=>{const K=({i,at,s,children}:any)=>{const p=sp(t,at,13,110);return <Box x={50+i*510} y={580} w={470} h={570} style={{transform:`translateY(${(1-p)*700}px)`,background:'#1e5e4d',border:`9px solid ${GOLD}`,borderRadius:44}}><svg width={452} height={430}>{children}</svg><div style={txt(54,WHITE,{marginTop:24})}>{s}</div></Box>;};
 return <AbsoluteFill style={{background:DG}}><Titel s="Und du?" size={92}/><Titel s={'Buch oder\nselbst gemacht?'} y={312} size={100} c={GOLD}/>
  <K i={0} at={0} s="Buch"><Buch x={111} y={50} w={230} h={330}/></K><K i={1} at={0.2} s="Selbst gemacht"><Blatt x={110} y={50} w={235} h={330} n={6} fuell={lin(t,0.4,2.6,0.1,1,Easing.linear)}/></K>
  <Svg><rect x={0} y={1212} width={1080} height={708} fill={BODEND}/></Svg></AbsoluteFill>;};

export default reel({szenen:[S1,S2,S3,S4,S5,S6],hell:[2,3,4,5],zoom:[2],
 schluessel:/^(Referendariat|Gefühl|nicht!|Schulbuch|Klassenstufe|Bundesland|Bildungsplan|Unterrichtsbesuch|verpönt|Grenzen|Übungen|Schritte|Buch,|gemacht\?)/,
 gruppen:{1:[2,4,2,4,3],2:[2,3,2,2,2,3,1],3:[3,4,2,3],4:[4,3,3,3,4],5:[5,2,3],6:[2,1,2,2]}});
