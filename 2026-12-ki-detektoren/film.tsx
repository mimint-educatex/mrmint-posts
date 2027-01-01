// KI-Detektoren: erst der Alarm, dann der Mensch dahinter.
// Bauen: bash tools/reel_remotion/bauen.sh 2026-12-ki-detektoren
import React from 'react';
import {AbsoluteFill,Easing,DG,WHITE,MINT,INK,RED,GOLD,HOLZ,BODENH,BODEND,lade,T,sp,lin,Zug,Tx,Pop,Figur,Blase,Svg,Box,txt,Kam,Titel,Blatt,reel} from './basis';
import worte from './worte.json';
lade(worte);
const KIND='#e6a04a', ROT='#f3b4ab';

// 1: Die Prueflinie faerbt einen Text rot, dann sieht man das Kind dahinter
const S1=({t}:{t:number})=>{const tan=T(1,'an'),tu=T(1,'Und'),tb=T(1,'Bewiesen'),tn=T(1,'nichts'); const scan=lin(t,-0.1,tan,0,1,Easing.inOut(Easing.quad)), k=lin(t,tu-0.15,tu+0.9); const rot=t>=tan;
 const bx=250,by=600,bw=580,bh=612;
 return <AbsoluteFill style={{background:'linear-gradient(#0a2f26 0%,#104839 45%,#175241 100%)'}}>
  <Kam z={1.1-0.1*k} cx={540} cy={906} my={906}><Svg><rect x={-600} y={1212} width={2400} height={1200} fill={BODEND}/>
   <Figur x={855} y={1212-102} s={185} c={KIND} t={t} look={-1} art={t>tn?'neutral':'oh'}/>
   <Figur x={165-500*(1-k)} y={1212-94} s={170} c={MINT} t={t} look={1} art={t>tb?'neutral':'oh'}/>
   <g transform={`translate(${-38*k} ${112*k}) rotate(${-5*k} 540 900) scale(${1-0.38*k})`} style={{transformOrigin:'540px 900px'}}>
    <Blatt x={bx} y={by} w={bw} h={bh} n={8} bg={rot?ROT:WHITE} c={rot?'#d98a80':'#b9c6c2'}/>
    {!rot&&<><rect x={bx} y={by} width={bw} height={bh*scan} fill={RED} opacity={0.2}/><path d={`M ${bx-40} ${by+bh*scan} h ${bw+80}`} stroke={RED} strokeWidth={14} strokeLinecap="round"/></>}
    <Pop p={sp(t,tan,9,220)} x={540} y={900} r={-7}><rect x={290} y={825} width={500} height={150} rx={22} fill={RED} stroke={WHITE} strokeWidth={10}/><Tx x={540} y={902} s={78} c={WHITE}>KI-Verdacht</Tx></Pop>
   </g></Svg></Kam>
  <Box x={0} y={0} w={1080} h={590} style={{background:'linear-gradient(rgba(10,47,38,1) 84%,rgba(10,47,38,0))'}}/>
  <Titel s="KI-Detektor schlägt an." y={305} size={88}/>{t<tn-0.05?<Titel s="Und jetzt?" y={415} size={104} c={GOLD}/>:<div style={{transform:`scale(${0.85+0.15*sp(t,tn-0.05,9,200)})`,transformOrigin:'540px 470px',position:'absolute',left:0,top:0,width:1080,height:600}}><Titel s="Noch kein Beweis!" y={415} size={104} c={GOLD}/></div>}
 </AbsoluteFill>;};

// 2: Ein Blatt wird zu einem von hundert, neun davon werden rot
const TREFFER=[44,7,18,23,31,52,66,79,95];
const S2=({t}:{t:number})=>{const te=T(2,'Ehrliche'),td=T(2,'Detektor'),tn=T(2,'neun'),tt=T(2,'Texten'); const k=lin(t,td-0.25,td+1.5); const G=72,X0=180,Y0=345; const ix=4,iy=4; const px=X0+ix*G+32,py=Y0+iy*G+32;
 const anz=Math.round(lin(t,tn,tt,0,9,Easing.linear)); const z=Math.exp(Math.log(8.6)*(1-k));
 return <AbsoluteFill style={{background:'#dcf0ea'}}>
  <Kam z={z} cx={px+(540-px)*(k)} cy={py+(706-py)*k} my={706+(1-k)*60}><Svg>
   {[...Array(100)].map((_,i)=>{const x=X0+(i%10)*G,y=Y0+Math.floor(i/10)*G; const r=TREFFER.indexOf(i), an=r===0?anz>=9:r>0&&anz>=r; return <g key={i}><Blatt x={x} y={y} w={62} h={64} n={4} bg={an?RED:WHITE} c={an?'#f0b5ad':'#c9d4d0'} rand={an?'#8f2c24':'#6f837c'}/></g>;})}
   {t>td+1.5&&t<tn+0.1&&<path d={`M ${X0-20+lin(t,td+1.5,tn+0.1,0,750)} ${Y0-12} v 735`} stroke={MINT} strokeWidth={12} strokeLinecap="round"/>}
   <circle cx={px-1} cy={py} r={13} fill={KIND}/><path d={`M ${px-7} ${py-3} v 2 M ${px+5} ${py-3} v 2`} stroke={INK} strokeWidth={2.4} strokeLinecap="round"/><path d={anz>=9?`M ${px-6} ${py+6} q 5 -5 10 0`:`M ${px-6} ${py+4} q 5 5 10 0`} stroke={INK} strokeWidth={1.8} fill="none" strokeLinecap="round"/>
   <rect x={px-38} y={py-38} width={76} height={78} rx={9} fill="none" stroke={INK} strokeWidth={6} opacity={lin(k,0.75,0.95)}/>
  </Svg></Kam>
  <Box x={0} y={0} w={1080} h={328} style={{background:'#dcf0ea'}}/><Titel s="Es kann auch Ehrliche treffen" c={DG} size={66} y={220}/>
  <Svg><rect x={0} y={1212} width={1080} height={708} fill={BODENH}/>
   {k<0.3&&<g opacity={1-k*3.3}><Blase x0={170} y0={385} x1={910} y1={505} tx={520} p={sp(t,te-0.15,11,200)}><Tx x={540} y={447} s={56} c={DG}>Selbst geschrieben!</Tx></Blase></g>}
   <g opacity={lin(t,tn-0.1,tn+0.15)}><Tx x={540} y={1113} s={66} c={RED}>{anz} von 100 als KI markiert</Tx></g><g opacity={lin(k,0.8,1)}><rect x={0} y={1154} width={1080} height={58} fill="#dcf0ea"/><Tx x={540} y={1178} s={36} c="#47605a" body>Test von OpenAI mit englischen Texten, 2023</Tx></g></Svg>
 </AbsoluteFill>;};

// 3: Der Bildschirm geht aus
const S3=({t}:{t:number})=>{const ta=T(3,'abgeschaltet'); const a=lin(t,ta,ta+0.22,0,1,Easing.in(Easing.cubic)), b=lin(t,ta+0.2,ta+0.5); const z=1+0.05*lin(t,0,4,0,1,Easing.linear);
 return <AbsoluteFill style={{background:'#dcf0ea'}}><Titel s={'Der Detektor\nvon OpenAI'} c={DG} size={98}/>
  <Kam z={z} cy={1000} my={1000}><Svg><rect x={-100} y={1212} width={1280} height={900} fill={BODENH}/>
   <rect x={165} y={490} width={750} height={640} rx={34} fill="#2b3936" stroke={INK} strokeWidth={8}/><rect x={200} y={525} width={680} height={570} rx={12} fill="#0b1210"/>
   <g transform={`translate(540 810) scale(${1-b} ${Math.max(0.012,1-a)}) translate(-540 -810)`} opacity={b>=1?0:1}><rect x={200} y={525} width={680} height={570} rx={12} fill={a>0.5?WHITE:'#c8f0e6'}/>{a<0.5&&<><Blatt x={390} y={580} w={300} h={330} n={6}/><path d={`M 350 ${600+145*(1+Math.sin(t*4))} h 380`} stroke={MINT} strokeWidth={12} strokeLinecap="round"/><Tx x={540} y={1000} s={66} c={DG}>prüft Texte …</Tx></>}</g>
   <g opacity={lin(t,ta+0.5,ta+0.85)}><Tx x={540} y={770} s={88} c={WHITE}>Abgeschaltet</Tx><Tx x={540} y={875} s={72} c="#8ea39c">2023</Tx></g>
   <path d="M 90 1130 h 900 l 40 62 q 4 20 -22 20 H 72 q -26 0 -22 -20 Z" fill="#6c7c77" stroke={INK} strokeWidth={8} strokeLinejoin="round"/></Svg></Kam></AbsoluteFill>;};

// 4: Kamera gleitet auf das Zitat, nur "nicht" wird markiert
const S4=({t}:{t:number})=>{const ts=T(4,'schreibt'),tn=T(4,'nicht'); const k=lin(t,ts-1.5,ts+0.5);
 return <AbsoluteFill style={{background:'#dcf0ea'}}>
  <Kam z={1+0.42*k} cx={540} cy={800+190*k} my={880}><Svg><rect x={110} y={345} width={860} height={1120} rx={16} fill={WHITE} stroke={INK} strokeWidth={6}/>
    <rect x={113} y={348} width={854} height={172} rx={12} fill={MINT}/><Tx x={540} y={405} s={47} c={WHITE}>Zentrum für Schulqualität</Tx><Tx x={540} y={467} s={47} c={WHITE}>und Lehrerbildung (ZSL)</Tx>
    {[600,660,720,780].map((y,i)=><path key={y} d={`M 180 ${y} h ${Math.max(0.1,[700,650,710,420][i]*lin(t,0.1+i*0.3,0.45+i*0.3))}`} stroke="#c5d1cd" strokeWidth={18} strokeLinecap="round"/>)}
    <Zug d="M 244 1084 H 340" t={t} at={tn-0.05} dur={0.3} c={GOLD} w={78}/>
    <g opacity={lin(t,ts-0.5,ts)}><Tx x={222} y={900} s={56} c={INK} a="start">„Daher ist die</Tx><Tx x={222} y={990} s={56} c={INK} a="start">Nutzung solcher Tools</Tx><Tx x={222} y={1082} s={56} c={INK} a="start">nicht zu empfehlen.“</Tx></g></Svg></Kam>
  <Box x={0} y={0} w={1080} h={425} style={{background:'linear-gradient(#dcf0ea 95%,rgba(220,240,234,0))'}}/><Titel s={"Und in\nBaden-Württemberg?"} c={DG} size={86}/>
  <Svg><rect x={0} y={1212} width={1080} height={708} fill={BODENH}/></Svg></AbsoluteFill>;};

// 5: Der Laptop klappt zu, dahinter sitzen zwei Menschen
const S5=({t}:{t:number})=>{const tl=T(5,'Lösungsweg'),tw=T(5,'Wie'),tg=T(5,'gekommen'); const zu=lin(t,0.1,0.85), weg=lin(t,0.95,1.35);
 return <AbsoluteFill style={{background:'#dcf0ea'}}><Titel s="Besser: nachfragen" c={DG} size={100}/>
  <Svg><rect x={0} y={1212} width={1080} height={708} fill={BODENH}/><Figur x={215} y={1015} s={185} schatten={false} c={MINT} t={t} look={1} art="froh"/><Figur x={865} y={1015} s={185} schatten={false} c={KIND} t={t} look={-1} art={t>tg?'froh':'neutral'}/>
   <rect x={40} y={1116} width={1000} height={96} rx={12} fill={HOLZ} stroke={INK} strokeWidth={6}/>
   <g transform={`translate(0 ${weg*330})`} opacity={1-weg}><rect x={250} y={1092} width={580} height={26} rx={10} fill="#6c7c77" stroke={INK} strokeWidth={6}/></g></Svg>
  {weg<1&&<div style={{position:'absolute',left:0,top:0,width:1080,perspective:1300,perspectiveOrigin:'540px 900px',opacity:1-weg}}><Box x={270} y={690} w={540} h={404} style={{transformOrigin:'50% 100%',transform:`rotateX(${zu*88}deg)`,background:RED,border:`18px solid #2b3936`,borderRadius:22,...txt(86,WHITE),lineHeight:'360px'}}>KI?</Box></div>}
  <Svg><Pop p={sp(t,tl-0.15,13,150)} x={540} y={1100}><rect x={385} y={690} width={310} height={420} rx={14} fill={WHITE} stroke={INK} strokeWidth={6}/><Tx x={540} y={738} s={40} c={DG}>Mein Weg</Tx>
     {['Idee','Entwurf','Antwort'].map((s,i)=><g key={s} opacity={lin(t,tl+0.15+i*0.42,tl+0.35+i*0.42)}><circle cx={430} cy={818+i*102} r={27} fill={MINT}/><Tx x={430} y={820+i*102} s={34} c={WHITE}>{i+1}</Tx><Tx x={472} y={820+i*102} s={44} a="start">{s}</Tx></g>)}</Pop>
   <Blase x0={60} y0={430} x1={760} y1={606} tx={205} p={sp(t,tw-0.1,11,190)}><Tx x={410} y={486} s={56} c={DG}>Wie bist du</Tx><Tx x={410} y={552} s={56} c={DG}>darauf gekommen?</Tx></Blase></Svg>
 </AbsoluteFill>;};

// 6: Zwei gleich helle Karten, keine Empfehlung
const S6=({t}:{t:number})=>{const K=({i,s,children}:any)=>{const p=sp(t,0.05+i*0.25,14,90);return <Box x={50+i*510+(i?1:-1)*(1-p)*600} y={560} w={470} h={540} style={{background:'#1e5e4d',border:`9px solid ${GOLD}`,borderRadius:44}}><svg width={452} height={400}>{children}</svg><div style={txt(56,WHITE,{marginTop:22})}>{s}</div></Box>;};
 return <AbsoluteFill style={{background:DG}}><Svg><rect x={0} y={1212} width={1080} height={708} fill={BODEND}/></Svg><Titel s="Auf einen KI-Detektor" size={88}/><Titel s="verlassen?" y={312} size={118} c={GOLD}/>
  <K i={0} s="Ja"><rect x={86} y={110} width={280} height={190} rx={16} fill={RED} stroke="#2b3936" strokeWidth={16}/><Tx x={226} y={208} s={76} c={WHITE}>KI!</Tx><path d="M 46 312 h 360 l 16 30 h -392 Z" fill="#6c7c77" stroke={INK} strokeWidth={5}/></K>
  <K i={1} s="Lieber fragen"><Figur x={135} y={290} s={110} schatten={false} c={MINT} t={t} look={1}/><Figur x={320} y={290} s={110} schatten={false} c={KIND} t={t} look={-1} phase={1}/><Blase x0={60} y0={40} x1={300} y1={118} tx={130} p={1}><Tx x={180} y={81} s={42} c={DG}>Zeig mal!</Tx></Blase></K></AbsoluteFill>;};

export default reel({szenen:[S1,S2,S3,S4,S5,S6],hell:[2,3,4,5],zoom:[2],
 schluessel:/^(KI-Detektor|Bewiesen|nichts|Ehrliche|neun|hundert|abgeschaltet|Schulqualität|nicht$|Lösungsweg|verlassen)/,
 gruppen:{1:[2,2,2,2,3],2:[3,3,4,4,3,2,2],3:[3,2,5],4:[3,2,3,3,3],5:[1,4,5,3,2],6:[3,3,1]}});
