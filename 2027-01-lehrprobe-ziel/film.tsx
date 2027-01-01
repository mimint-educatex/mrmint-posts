// Lehrprobenziel ohne koennen
import React from 'react';
import {AbsoluteFill,Easing,interpolate,DG,WHITE,MINT,INK,GREY,GREYL,RED,PAPER,GOLD,HELL,HOLZ,BODENH,BODEND,L,KL,lade,T,sp,lin,Zug,Tx,Pop,Figur,Blase,Uhr,Svg,Box,txt,Kam,Titel,Haken,Blatt,Buch,Hell,Dunkel,Schild,Karten,reel} from './basis';
import worte from './worte.json';
lade(worte);
const lq=Easing.in(Easing.quad), gl=Easing.linear;

// 1: Das verbotene Wort ist verdeckt und wird erst beim Aussprechen aufgedeckt
const S1=({t}:{t:number})=>{const tk=T(1,'können'); const f=lin(t,tk-0.1,tk+0.2), w=t<tk?Math.sin(t*9)*2.2*lin(t,1.2,2.6):0; const z=1+0.07*lin(t,0,3.6,0,1,gl);
 return <Dunkel a="Dieses Wort gehört" b="nicht ins Ziel." sa={94}><g transform={`translate(540 890) scale(${z}) translate(-540 -890)`}>
  <rect x={95} y={585} width={890} height={600} rx={24} fill={WHITE} stroke={INK} strokeWidth={7}/><Tx x={150} y={660} s={50} c={MINT} a="start">Ziel der Stunde</Tx><path d="M 150 705 H 930" stroke={GREYL} strokeWidth={7}/>
  <Tx x={150} y={800} s={84} a="start">Die Schüler</Tx><Tx x={540} y={930} s={120} c={RED}>können</Tx><Tx x={150} y={1085} s={84} a="start">Brüche addieren.</Tx>
  {f<1&&<g transform={`translate(540 930) rotate(${w}) scale(${Math.max(0.01,1-f)} 1) translate(-540 -930)`}><rect x={290} y={856} width={500} height={144} rx={20} fill={GOLD} stroke={INK} strokeWidth={7}/><Tx x={540} y={932} s={110} c={DG}>? ? ?</Tx></g>}
  <Zug d="M 300 935 C 300 840 790 835 795 930 C 795 1020 320 1030 292 945" t={t} at={tk+0.18} dur={0.35} c={RED} w={13}/></g></Dunkel>;};
// 2: Festgenagelt, woertlich
const S2=({t}:{t:number})=>{const tw=T(2,'schwarz'),tf=T(2,'festgenagelt'); const H=[tf-0.1,tf+0.22,tf+0.54]; const tief=H.reduce((a,h)=>a+lin(t,h,h+0.05)/3,0); let r=0; H.forEach(h=>{if(t>h-0.2&&t<h+0.16)r=Math.max(r,t<h?lin(t,h-0.2,h-0.04,1,0,lq):lin(t,h,h+0.16,0,1));}); const da=lin(t,tf-0.75,tf-0.4); if(t<H[0]-0.2||t>H[2]+0.16)r=1;
 return <Hell s="Schwarz auf weiß" size={104}><rect x={70} y={630} width={640} height={556} rx={18} fill={WHITE} stroke={INK} strokeWidth={7}/><Tx x={120} y={800} s={54} c={MINT} a="start">Entwurf</Tx>
  <Tx x={120} y={895} s={66} a="start" op={lin(t,tw-0.3,tw+0.1)}>Die Schüler</Tx><Tx x={120} y={985} s={66} a="start" op={lin(t,tw,tw+0.4)}>können Brüche</Tx><Tx x={120} y={1075} s={66} a="start" op={lin(t,tw+0.3,tw+0.7)}>addieren.</Tx>
  <g opacity={da} transform="translate(0 85)"><path d={`M 390 ${510+tief*70} V 650`} stroke="#6c7c77" strokeWidth={18} strokeLinecap="round" /><rect x={352} y={500+tief*70} width={76} height={18} rx={8} fill="#55635f"/>
   <g transform={`rotate(${r*11} 760 ${500+tief*70})`}><rect x={330} y={412+tief*70} width={130} height={86} rx={12} fill="#55635f" stroke={INK} strokeWidth={6}/><rect x={460} y={440+tief*70} width={320} height={32} rx={12} fill={HOLZ} stroke={INK} strokeWidth={6}/></g></g>
  {[0,1].map(i=><Figur key={i} x={815+i*150} y={1122-i*8} s={150-i*10} c={[L[0],L[4]][i]} t={t} phase={i} look={-1} art="neutral"/>)}<rect x={735} y={1180} width={0} height={0}/></Hell>;};
// 3: Wirklich alle? Haken und Fragezeichen
const S3=({t}:{t:number})=>{const ta=T(3,'alle'),ts=T(3,'Stunde'); const ok=[0,2,3,5,6,8,9,11,12,14,16,17];
 return <Hell s="Wirklich ALLE?" size={112}>{[...Array(20)].map((_,i)=>{const x=150+(i%5)*195,y=520+Math.floor(i/5)*195,g=ok.includes(i); const at=g?ta-0.5+ok.indexOf(i)*0.09:ts-0.5+(i%4)*0.1; return <g key={i}><Figur x={x-16} y={y+20} s={108} schatten={false} c={KL[i%6]} t={t} phase={i*0.6} art={t>at&&!g?'oh':g&&t>at?'froh':'neutral'}/>{g?<Haken x={x+52} y={y+52} s={30} p={sp(t,at,11,220)}/>:<Pop p={sp(t,at,10,220)} x={x+52} y={y+52}><circle cx={x+52} cy={y+52} r={30} fill={RED} stroke={WHITE} strokeWidth={4}/><Tx x={x+52} y={y+54} s={46} c={WHITE}>?</Tx></Pop>}</g>;})}</Hell>;};
// 4: Der Satz wird umgeschrieben
const S4=({t}:{t:number})=>{const tk=T(4,'konkret'),tb=T(4,'bearbeiten'),tA=T(4,'Addition'); const weg=lin(t,tb-0.35,tb);
 return <Hell s={'Schreib, was sie\nkonkret tun'}><rect x={80} y={470} width={920} height={700} rx={22} fill={WHITE} stroke={INK} strokeWidth={7}/><Tx x={135} y={550} s={50} c={MINT} a="start">Ziel der Stunde</Tx><path d="M 135 595 H 940" stroke={GREYL} strokeWidth={7}/>
  <Tx x={135} y={690} s={84} a="start">Die Schüler</Tx><g opacity={1-weg} transform={`translate(0 ${weg*60})`}><Tx x={135} y={810} s={84} a="start">können Brüche</Tx><Tx x={135} y={925} s={84} a="start">addieren.</Tx><Zug d="M 125 815 H 445" t={t} at={tk} dur={0.3} c={RED} w={20}/></g>
  {[['bearbeiten',tb],['Aufgaben zur',T(4,'Aufgaben')],['Addition von',tA],['Brüchen.',tA+0.5]].map(([s,at]:any,i)=>{const p=lin(t,at-0.05,at+0.3);return <g key={s} opacity={p} transform={`translate(${(1-p)*-30} 0)`}>{i===0&&<rect x={120} y={747} width={505} height={104} rx={16} fill={GOLD}/>}<Tx x={135} y={800+i*96} s={84} a="start">{s}</Tx></g>;})}</Hell>;};
// 5: Beobachten und in der Sicherung zeigen
const S5=({t}:{t:number})=>{const tb=T(5,'beobachten'),ts=T(5,'Sicherung'); const lx=lin(t,0,ts-0.2,250,830);
 return <Hell s="Das kann man sehen" size={100}><rect x={190} y={375} width={700} height={290} rx={18} fill={DG} stroke={HOLZ} strokeWidth={18}/><Tx x={540} y={455} s={56} c={WHITE} op={lin(t,ts-0.2,ts+0.1)}>Sicherung</Tx>
  {[0,1,2].map(i=><Pop key={i} p={sp(t,ts+0.15+i*0.14,12,190)} x={340+i*200} y={565}><Blatt x={280+i*200} y={505} w={120} h={130} n={4}/><Haken x={385+i*200} y={615} s={30}/></Pop>)}
  {[0,1,2].map(i=><g key={i}><Figur x={230+i*310} y={985} s={170} schatten={false} c={KL[i]} t={t} phase={i} art={t>ts?'froh':'neutral'}/><Blatt x={170+i*310} y={1040} w={130} h={120} n={4} fuell={lin(t,-0.1+i*0.2,ts-0.2,0.1,1,gl)}/></g>)}<rect x={40} y={1150} width={1000} height={62} rx={10} fill={HOLZ} stroke={INK} strokeWidth={6}/>
  {t<ts&&<g transform={`translate(${lx} 1050)`}><circle r={105} fill={WHITE} opacity={0.3}/><circle r={105} fill="none" stroke={INK} strokeWidth={14}/><path d="M 76 76 L 150 150" stroke={INK} strokeWidth={26} strokeLinecap="round"/></g>}</Hell>;};
const S6=({t}:{t:number})=><Dunkel a="„können“ im Ziel:" b="Bei dir erlaubt?" y={205} sa={92} sb={104}><Karten t={t} namen={['Ja','Nein']}><g><rect x={-130} y={-140} width={260} height={290} rx={16} fill={WHITE} stroke={INK} strokeWidth={6}/><Tx x={0} y={-30} s={60}>können</Tx><Haken x={0} y={80} s={46}/></g><g><rect x={-130} y={-140} width={260} height={290} rx={16} fill={WHITE} stroke={INK} strokeWidth={6}/><Tx x={0} y={-30} s={60}>können</Tx><path d="M -115 -24 H 115" stroke={RED} strokeWidth={14}/><circle cx={0} cy={80} r={46} fill={RED}/><path d="M -18 62 L 18 98 M 18 62 L -18 98" stroke={WHITE} strokeWidth={12} strokeLinecap="round"/></g></Karten></Dunkel>;
export default reel({szenen:[S1,S2,S3,S4,S5,S6],hell:[2,3,4,5],zoom:[2,5],schluessel:/^(Lehrprobe|können\.|schwarz|festgenagelt|alle|konkret|bearbeiten|beobachten|Sicherung)/,
 gruppen:{1:[3,3,3,1],2:[3,3,2,4,4],3:[3,2,3,4,3],4:[2,3,2,2,3,4],5:[4,4,3],6:[4,3,3]}});
