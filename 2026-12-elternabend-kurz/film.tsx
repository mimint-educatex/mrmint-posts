// Elternabend kurz halten. Bauen: bash ../tools/reel_remotion/bauen.sh 2026-12-elternabend-kurz
import React from 'react';
import {AbsoluteFill,Easing,interpolate,DG,WHITE,MINT,INK,GREY,GREYL,RED,PAPER,GOLD,HELL,HOLZ,BODENH,BODEND,L,lade,T,sp,lin,Zug,Tx,Figur,Blase,Svg,Box,txt,Worte,Klapp,reel} from './basis';
import worte from './worte.json';
lade(worte);

const PUNKTE:[string,number,number][]=[['Hausaufgaben',1,440],['Material',0,0],['Ferienplan',0,0],['Regeln',1,215],['Kontakte',0,0]];

// 1: Nahaufnahme, dann Rueckzug auf die ganze Schlange
const S1=({t}:{t:number})=>{const t3=T(1,'noch'),t4=T(1,'eine'),ts=T(1,'Stunde');
 const back=lin(t,0.15,1.35,0,1,Easing.inOut(Easing.cubic)); const zoom=interpolate(back,[0,1],[1.9,1])*(1+0.05*lin(t,1.4,4.5,0,1,Easing.linear));
 const pos=(k:number)=>{const sc=1/(1+k*0.27); return {sc,x:170+470*Math.pow(sc,1.15)+Math.sin(k*1.9)*36*sc,y:700+430*sc};};
 const front=pos(0); const fx=front.x, fy=front.y-160*0.9;
 const cx=interpolate(back,[0,1],[fx,540]), cy=interpolate(back,[0,1],[fy-80,960]);
 const zahl=Math.round(lin(t,0.9,ts+0.4,0,60,Easing.out(Easing.quad)));
 return <AbsoluteFill style={{background:'linear-gradient(#0a2f26 0%,#104839 38%,#1b5a49 100%)'}}>
  <AbsoluteFill style={{transformOrigin:'0 0',transform:`translate(540px,960px) scale(${zoom}) translate(${-cx}px,${-cy}px)`}}>
   <Svg><path d="M 0 700 H 1080 V 1920 H 0 Z" fill="#1e5e4d"/>
    {[...Array(9)].map((_,i)=><path key={i} d={`M 170 700 L ${-700+i*310} 1920`} stroke="#2a7260" strokeWidth={4}/>)}
    <rect x={95} y={505} width={150} height={196} fill="#ffe9a8" stroke="#0a2f26" strokeWidth={10}/><path d={`M 95 701 L ${-60} 930 H 330 L 245 701 Z`} fill="#ffe9a8" opacity={0.16}/>
    {[...Array(11)].map((_,i)=>10-i).map(k=>{const p=k<2?1:sp(t,k<6?0.25+k*0.14:t3+(k-6)*0.2,11,150); if(p<=0.01)return null; const q=pos(k);
      return <g key={k} opacity={Math.min(1,p*2)}><Figur x={q.x-(1-p)*200*q.sc} y={q.y-(1-p)*90*q.sc} s={160*q.sc} c={L[k%5]} t={t} phase={k*0.7} look={1}/></g>;})}
    <Figur x={900} y={1075} s={155} c={MINT} t={t} art={t<0.5?'neutral':t<ts?'oh':'muede'} look={-1}/>
    <g transform={`rotate(${Math.sin(t*5)*4} 985 1085)`}><rect x={945} y={1095} width={110} height={88} rx={12} fill={HOLZ} stroke={INK} strokeWidth={6}/><path d="M 975 1095 v -22 h 50 v 22" stroke={INK} strokeWidth={9} fill="none"/></g>
    <Blase x0={front.x-190} y0={front.y-345} x1={front.x+150} y1={front.y-265} tx={front.x-30} p={sp(t,-0.2,10,200)}><Tx x={front.x-20} y={front.y-303} s={40} c={DG}>Haben Sie kurz?</Tx></Blase>
   </Svg>
  </AbsoluteFill>
  <Box x={0} y={0} w={1080} h={720} style={{background:'linear-gradient(rgba(10,47,38,.96) 60%,rgba(10,47,38,0))'}}/>
  <div style={{position:'absolute',top:305,width:1080,...txt(94,WHITE)}}>Der Elternabend ist<br/><span style={{color:GOLD,fontSize:98}}>keine Sprechstunde.</span></div>
  {zahl>0&&<div style={{position:'absolute',top:545,width:1080,...txt(120,WHITE),opacity:lin(t,0.8,1.05),textShadow:`0 6px 0 rgba(0,0,0,.25)`}}>+{zahl} Min</div>}
 </AbsoluteFill>;};

// 2: Tafel, Terminkarte dreht sich herein, Zettel fliegen
const S2=({t}:{t:number})=>{const aber=T(2,'Aber'),td=T(2,'Dafür'),tt=T(2,'Termin');
 const karte=sp(t,td-0.15,13,80); const kreide=lin(t,-0.1,0.6);
 return <AbsoluteFill style={{background:'#dcf0ea'}}>
  <Box x={40} y={210} w={1000} h={640} style={{background:DG,border:`22px solid ${HOLZ}`,borderRadius:28,boxShadow:'0 30px 50px rgba(0,0,0,.25), inset 0 0 90px rgba(0,0,0,.35)'}}/>
  <div style={{position:'absolute',top:262,width:1080,...txt(88,WHITE),clipPath:`inset(-20px ${(1-kreide)*100}% -20px 0)`}}>Ein Termin ist okay</div>
  <Box x={80+kreide*880} y={300} w={50} h={20} style={{background:'#fff',borderRadius:6,transform:'rotate(-35deg)',opacity:kreide<1?1:0}}/>
  {t<td-0.1&&<><Worte s="Danke, das hilft!" t={t} at={0.25} size={76} color="#8fe3d6" y={440}/><Worte s="Gern geschehen!" t={t} at={0.75} size={76} color={GOLD} y={560}/>
     {t>aber&&<Worte s="Aber …" t={t} at={aber} size={90} color={WHITE} y={690}/>}</>}
  {t>=td-0.15&&<div style={{position:'absolute',left:0,top:0,width:1080,perspective:1400}}>
    <Box x={240} y={400} w={600} h={390} style={{transform:`rotateY(${(1-karte)*-180}deg) rotateX(${Math.sin(t*1.7)*5}deg) scale(${0.6+0.4*karte})`,background:WHITE,borderRadius:34,overflow:'hidden',backfaceVisibility:'hidden',boxShadow:'0 40px 60px rgba(0,0,0,.4)'}}>
     <div style={{background:RED,...txt(58,WHITE),padding:'14px 0'}}>Dein Termin</div>
     <div style={txt(138,INK,{marginTop:12})}>16:30</div><div style={txt(50,MINT)}>„Dafür machen wir<br/>einen Termin.“</div></Box></div>}
  <Svg>
   <rect x={0} y={1212} width={1080} height={708} fill={BODENH}/>
   <Figur x={915} y={1100} s={135} c={MINT} t={t} look={-1}/>
   {[3,2,1,0].map(k=>{const a=tt-0.05+k*0.09, g=lin(t,a+0.75,a+1.6,0,1,Easing.in(Easing.quad));
     const px=660-k*158-g*1100, py=1105-Math.abs(Math.sin(t*9+k))*20*(g>0?1:0.25);
     return <g key={k}><Figur x={px} y={py} s={118} c={L[k]} t={t} phase={k} look={g>0?-1:1}/>
</g>;})}
  </Svg></AbsoluteFill>;};

// 3: Abend faellt ueber die Stadt, Klappuhr
const S3=({t}:{t:number})=>{const tl=T(3,'langen'),tz=T(3,'zwei'); const h=lin(t,-0.1,2.9,0,1,Easing.linear);
 const col=(a:number[],b:number[])=>`rgb(${a.map((v,i)=>Math.round(v+(b[i]-v)*h)).join(',')})`;
 const raw=lin(t,0.3,tz,0,2,Easing.linear), n=Math.floor(raw), p=Math.min(1,(raw-n)*1.8);
 const std=(i:number)=>String(19+Math.max(0,Math.min(2,i))).padStart(2,'0');
 const pan=lin(t,-0.2,5.4,0,1,Easing.linear);
 return <AbsoluteFill style={{background:`linear-gradient(${col([140,200,235],[12,18,44])},${col([215,238,245],[52,52,96])})`}}>
  <Svg>
   <circle cx={140+pan*260} cy={330+h*800} r={70} fill={GOLD}/><circle cx={1000-pan*30} cy={760-lin(t,1.2,3.5)*350} r={56} fill="#f5f0d7" opacity={lin(t,1.2,2)}/>
   {[...Array(40)].map((_,i)=><circle key={i} cx={(i*277)%1080} cy={130+(i*131)%620} r={2+(i%3)} fill="#fff" opacity={lin(t,1.4+(i%9)*0.15,2+(i%9)*0.15)*(0.5+0.5*Math.sin(t*5+i))}/>)}
   {[[0.35,690,'#33566a'],[1,800,'#1d3a46']].map((l:any,j)=><g key={j} transform={`translate(${-pan*90*l[0]} 0)`}>{[...Array(9)].map((_,i)=>{const w=130+(i*37)%60,x=i*140-30,y=l[1]+((i*71+j*40)%170);
      return <g key={i}><rect x={x} y={y} width={w} height={1200-y} fill={l[2]}/>{[0,1,2,3].map(r=>[0,1].map(c=><rect key={r+'-'+c} x={x+24+c*52} y={y+30+r*62} width={28} height={34} fill={GOLD} opacity={lin(t,0.9+((i*3+r+c*5)%11)*0.17,1.1+((i*3+r+c*5)%11)*0.17)*0.9}/>))}</g>;})}</g>)}
   <rect x={0} y={1212} width={1080} height={708} fill="#1e5e4d"/>
   {[150,345,540,735].map((x,k)=><g key={k}><Figur x={x} y={1100+lin(t,tl+0.1*k,tl+0.7+0.1*k,0,24)} s={122} c={L[k]} t={t*0.7} phase={k} art={t>tl+0.1*k?'muede':'neutral'}/>
</g>)}
   <Figur x={940} y={1090+lin(t,tl,tl+0.7,0,20)} s={140} c={MINT} t={t} art={t>tl?'muede':'froh'} look={-1}/>
   <rect x={-20} y={1160} width={1120} height={52} rx={10} fill={HOLZ} stroke={INK} strokeWidth={6}/>
  </Svg>
  <Worte s="Warum kurz?" t={t} at={-0.1} size={120} color={WHITE} y={205}/>
  <Box x={295} y={390} w={490} h={230} style={{filter:'drop-shadow(0 30px 30px rgba(0,0,0,.4))'}}><Klapp x={0} v={std(n+1)} prev={std(n)} p={raw>=2?1:p}/><div style={{position:'absolute',left:210,top:15,width:70,...txt(150,WHITE)}}>:</div><Klapp x={280} v="00" prev="00" p={raw>=2?1:p}/></Box>
  {t>tz-0.1&&<div style={{position:'absolute',top:660,width:1080,...txt(108,WHITE),transform:`scale(${sp(t,tz-0.1,8,220)})`}}>2 Stunden?</div>}
  <Svg><Zug d="M 200 760 L 880 690" t={t} at={tz+0.3} dur={0.25} c={RED} w={28}/></Svg>
 </AbsoluteFill>;};

// 4: Blatt auf dem Schreibtisch in 3D, Punkte wandern in den Umschlag
const S4=({t}:{t:number})=>{const tr=T(4,'relevant'),ta=T(4,'Alles'),tb=T(4,'Elternbrief'),tf=T(4,'Folien');
 const auf=sp(t,-0.1,15,60), env=sp(t,ta-0.25,13,110), zu=lin(t,tb+0.15,tb+0.55), weg=lin(t,tf+0.35,tf+1.1,0,1,Easing.in(Easing.cubic));
 const st=lin(t,tb+0.75,tb+0.93,0,1,Easing.in(Easing.quad)); let n=0;
 return <AbsoluteFill style={{background:'radial-gradient(circle at 50% 30%,#b88a5c,#8a6440)'}}>
  <Svg>{[...Array(12)].map((_,i)=><path key={i} d={`M -50 ${120+i*165} Q 540 ${150+i*165+(i%3)*30} 1130 ${100+i*165}`} stroke="#7c5836" strokeWidth={5} fill="none" opacity={0.6}/>)}</Svg>
  <div style={{position:'absolute',top:205,width:1080,...txt(100,WHITE),textShadow:'0 6px 0 rgba(0,0,0,.25)'}}>Vorher sortieren</div>
  <div style={{position:'absolute',left:0,top:0,width:1080,perspective:1500,perspectiveOrigin:'540px 700px'}}>
   <Box x={80} y={370} w={600} h={800} style={{background:PAPER,borderRadius:18,transformStyle:'preserve-3d',transform:`rotateX(${55-43*auf}deg) rotateZ(${-9+6*auf}deg)`,boxShadow:'0 50px 60px rgba(0,0,0,.4)'}}>
    <div style={txt(62,DG,{padding:'36px 0 20px',borderBottom:`6px solid ${GREYL}`,margin:'0 44px'})}>Tagesordnung</div>
    {PUNKTE.map(([s,gut],k)=>{const j=gut?0:n++; const m=gut?sp(t,tr-0.1+(k?0.25:0),10,220):0; const g=gut?0:lin(t,ta+0.1+j*0.3,ta+0.75+j*0.3);
      return <div key={s} style={{opacity:g>0.92?0:lin(t,0.3+k*0.28,0.55+k*0.28),position:'absolute',left:50,top:190+k*112,display:'flex',alignItems:'center',gap:22,transform:`translate3d(${g*(590)}px,${g*(600-(190+k*112))}px,${Math.sin(Math.PI*g)*420+m*70}px) rotateZ(${g*(j%2?25:-25)}deg) scale(${1-0.55*g})`}}>
        <div style={{width:62,height:62,borderRadius:31,border:`6px solid ${m>0.5?MINT:GREY}`,background:m>0.5?MINT:WHITE,...txt(44,WHITE),lineHeight:'62px'}}>{m>0.5?'✓':''}</div>
        <div style={txt(58,INK,{padding:'8px 20px',borderRadius:16,background:m>0.5?GOLD:g>0?WHITE:'transparent',boxShadow:g>0&&g<1?'0 20px 30px rgba(0,0,0,.35)':'none'})}>{s}</div></div>;})}
   </Box></div>
  {env>0.01&&<div style={{position:'absolute',left:0,top:0,width:1080,perspective:900}}>
    <Box x={650} y={760} w={380} h={250} style={{transform:`translate(${(1-env)*500+weg*600}px,${-weg*900}px) rotate(${6-weg*40}deg)`}}>
     <svg width={380} height={250} style={{overflow:'visible'}}><rect width={380} height={250} rx={12} fill={HELL} stroke={DG} strokeWidth={9}/><path d="M 0 250 L 190 120 L 380 250" stroke={DG} strokeWidth={8} fill="none"/></svg>
     <svg width={380} height={150} style={{position:'absolute',left:0,top:0,overflow:'visible',transformOrigin:'50% 0%',transform:`rotateX(${(1-zu)*175}deg)`}}><path d="M 0 0 L 190 150 L 380 0 Z" fill="#f6dc8d" stroke={DG} strokeWidth={9} strokeLinejoin="round"/></svg>
     <div style={txt(58,WHITE,{marginTop:22,textShadow:`0 4px 0 ${DG}`})}>Elternbrief</div></Box></div>}
  {st>0&&<div style={{position:'absolute',left:110,top:985,width:540,padding:'20px 0',border:`14px solid ${MINT}`,borderRadius:18,background:'rgba(255,255,255,.96)',transform:`rotate(${-7-(1-st)*20}deg) scale(${1+(1-st)*2})`,opacity:st,...txt(74,DG),boxShadow:'0 20px 40px rgba(0,0,0,.35)'}}>Kurz, aber<br/><span style={{color:MINT}}>informativ</span></div>}
 </AbsoluteFill>;};

// 5: zwei Karten drehen sich um
const S5=({t}:{t:number})=>{const o=T(5,'oder'),was=T(5,'Was'); const k=t<o?0:1;
 const karte=(i:number,at:number,label:string,inner:React.ReactNode)=>{const p=sp(t,at,14,70), on=k===i||t>was;
   return <Box x={50+i*510} y={540} w={470} h={560} style={{transformStyle:'preserve-3d',transform:`rotateY(${(1-p)*180*(i?-1:1)+(on?0:(i?-14:14))}deg) translateZ(${on?90:-40}px)`}}>
    <Box x={0} y={0} w={470} h={560} style={{backfaceVisibility:'hidden',background:on?GOLD:'#1e5e4d',border:`9px solid ${GOLD}`,borderRadius:44,boxShadow:on?'0 40px 80px rgba(252,208,70,.35)':'0 20px 30px rgba(0,0,0,.35)'}}>
     <svg width={452} height={420}>{inner}</svg><div style={txt(52,on?DG:WHITE,{marginTop:24})}>{label}</div></Box>
    <Box x={0} y={0} w={470} h={560} style={{backfaceVisibility:'hidden',transform:'rotateY(180deg)',background:MINT,borderRadius:44,...txt(260,WHITE),lineHeight:'560px'}}>?</Box></Box>;};
 const lx=lin(t,o-0.2,o+0.1,290,800);
 return <AbsoluteFill style={{background:DG}}>
  <Svg><path d={`M ${t<was?lx:k?800:290} 300 L ${(t<was?lx:k?800:290)-330} 1212 H ${(t<was?lx:k?800:290)+330} Z`} fill="#fff6cf" opacity={0.1}/><rect x={0} y={1212} width={1080} height={708} fill={BODEND}/></Svg>
  <div style={{position:'absolute',top:230,width:1080,opacity:lin(t,-0.1,0.3),...txt(86,WHITE)}}>Gespräche mit Eltern:</div>
  <div style={{position:'absolute',top:350,width:1080,opacity:lin(t,0.2,0.6),...txt(80,GOLD)}}>Was für ein Typ bist du?</div>
  <div style={{position:'absolute',left:0,top:0,width:1080,height:1920,perspective:1600,perspectiveOrigin:'540px 800px'}}>
   {karte(0,0.05,'Gleich danach',<g>{[0,1,2].map(j=><Figur key={j} x={120+106*j} y={320} s={82} c={[L[0],L[1],MINT][j]} t={t} phase={j} look={j<2?1:-1}/>)}<Blase x0={70} y0={55} x1={390} y1={145} tx={200} p={1}><Tx x={230} y={102} s={34} c={DG}>Haben Sie kurz?</Tx></Blase></g>)}
   {karte(1,o-0.45,'Nur mit Termin',<g><rect x={100} y={70} width={260} height={300} rx={22} fill={WHITE} stroke={INK} strokeWidth={7}/><rect x={104} y={74} width={252} height={72} fill={RED}/><Tx x={230} y={112} s={48} c={WHITE}>Termin</Tx><Tx x={230} y={255} s={82}>16:30</Tx></g>)}
  </div>
  <Svg>
    <Figur x={540} y={1215-Math.abs(Math.sin(t*5))*8} s={80} c={MINT} t={t} look={k?1:-1}/></Svg>
 </AbsoluteFill>;};

export default reel({szenen:[S1,S2,S3,S4,S5],hell:[2],zoom:[2,5],
 schluessel:/^(Elternabend|Einzelgespräche|Termin|kurz|zwei|relevant|Elternbrief|Folien|Typ)/,
 gruppen:{1:[2,3,2,2,1],2:[3,2,3,4,3,2],3:[3,3,2,3,3,3],4:[3,4,4,2,2],5:[3,4,4,2]}});
