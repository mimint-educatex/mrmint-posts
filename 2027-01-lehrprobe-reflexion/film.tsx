// Reflexion nach der Lehrprobe: Plan statt Nacherzaehlen
import React from 'react';
import {AbsoluteFill,Easing,interpolate,DG,WHITE,MINT,INK,GREY,GREYL,RED,PAPER,GOLD,HELL,HOLZ,BODENH,BODEND,L,KL,lade,T,sp,lin,Zug,Tx,Pop,Figur,Blase,Uhr,Svg,Box,txt,Kam,Titel,Haken,Blatt,Buch,Hell,Dunkel,Schild,Karten,reel} from './basis';
import worte from './worte.json';
lade(worte);
const lq=Easing.in(Easing.quad), gl=Easing.linear;

const Pr=({t,art='neutral',x=700,y=1078}:any)=><g>{[0,1,2].map(i=><Figur key={i} x={x+i*135} y={y} s={118} schatten={false} c={[L[0],L[4],L[3]][i]} t={t} phase={i*0.8} look={-1} art={art}/>)}<rect x={x-82} y={1118} width={436} height={94} rx={10} fill={HOLZ} stroke={INK} strokeWidth={6}/><Tx x={x+136} y={1166} s={50} c={WHITE}>Prüfer</Tx></g>;
// 1: Die Sprechblase waechst und waechst, bis sie gestrichen wird
const S1=({t}:{t:number})=>{const tn=T(1,'nicht'); const z=1, zu=t>tn+0.05; const S=['Erst habe ich …','Und dann …','Und dann …','Und dann …'];
 return <Dunkel a="Reflexion heißt:" b="nicht nacherzählen!" sa={92} sb={98}><Figur x={200} y={1212-99} s={180} c={MINT} t={t} look={1} art={zu?'oh':'froh'}/>
  <g transform={`translate(262 868) scale(${z}) translate(-262 -868)`}><path d="M 130 542 H 960 a 36 36 0 0 1 36 36 V 776 a 36 36 0 0 1 -36 36 H 330 L 262 866 L 268 812 H 130 a 36 36 0 0 1 -36 -36 V 578 a 36 36 0 0 1 36 -36 Z" fill={WHITE} stroke={MINT} strokeWidth={9} strokeLinejoin="round"/>{S.map((s,i)=><Tx key={i} x={150+(i%2)*60} y={582+i*63} s={54} c={DG} a="start" op={i===0?1:lin(t,i*0.6,0.3+i*0.6)}>{s}</Tx>)}</g>
  <Pr t={t} art={t>1.6?'muede':'neutral'} x={650}/><Zug d="M 150 780 L 940 575" t={t} at={tn} dur={0.28} c={RED} w={30}/></Dunkel>;};
// 2: Alles schon abgehakt
const S2=({t}:{t:number})=>{const tA=T(2,'Ablauf'); return <Hell s={'Das wissen\nsie schon'}><Pr t={t} x={690} art="neutral"/><rect x={70} y={455} width={540} height={700} rx={18} fill={WHITE} stroke={INK} strokeWidth={7}/><Tx x={120} y={535} s={60} c={MINT} a="start">Dein Entwurf</Tx>
  {['Einstieg','Erarbeitung','Sicherung'].map((s,i)=><g key={s}><rect x={110} y={600+i*175} width={460} height={140} rx={16} fill={i%2?'#eef6f3':'#f8f3df'}/><Tx x={140} y={672+i*175} s={60} a="start">{s}</Tx><Haken x={525} y={672+i*175} s={36} p={sp(t,tA+i*0.28,11,210)}/></g>)}
  {t<1.9&&<Blase x0={640} y0={720} x1={1020} y1={830} tx={820} p={sp(t,0.35,11,200)}><Tx x={830} y={777} s={50} c={DG}>Wir waren da.</Tx></Blase>}</Hell>;};
// 3: Zwei Felder, rechts dreht sich die Stellschraube
const S3=({t}:{t:number})=>{const tg=T(3,'gut'),ta=T(3,'ändern'); const r=lin(t,ta-0.35,ta+0.5)*110;
 return <Hell s="Geh mit Plan rein" size={104}>{[[60,'Lief gut',MINT,T(3,'Was')-0.1],[555,'Würde ich ändern',GOLD,T(3,'welcher')-0.1]].map(([x,s,c,at]:any,i)=><g key={s} opacity={(0.35+0.65*lin(t,at,at+0.3))*lin(t,i*0.45,0.3+i*0.45)}><rect x={x} y={400} width={465} height={560} rx={30} fill={WHITE} stroke={INK} strokeWidth={7}/><rect x={x} y={400} width={465} height={120} rx={30} fill={c} stroke={INK} strokeWidth={7}/><Tx x={x+232} y={463} s={i?48:58} c={i?DG:WHITE}>{s}</Tx></g>)}
  <Haken x={292} y={735} s={120} p={sp(t,tg-0.05,10,170)}/>
  <g transform={`translate(787 735) rotate(${r})`} opacity={lin(t,ta-0.7,ta-0.45)}><circle r={125} fill="#8fa19b" stroke={INK} strokeWidth={8}/><circle r={100} fill="#b3c1bc"/><rect x={-92} y={-15} width={184} height={30} rx={8} fill={INK}/></g><path d="M 660 625 A 168 168 0 0 1 915 625" stroke={RED} strokeWidth={14} fill="none" strokeLinecap="round" strokeDasharray="300" strokeDashoffset={300*(1-lin(t,ta-0.2,ta+0.4))}/>
  <Figur x={540} y={1212-77} s={140} c={MINT} t={t} look={t>ta-0.5?1:-1}/></Hell>;};
// 4: Bausteine fallen auf die Stunde
const S4=({t}:{t:number})=>{const B:any=[['deine Stunde',0.2,'#dfe9e5',DG,0],['kognitive Aktivierung',T(4,'kognitiven')-0.15,L[0],WHITE,1],['kooperatives Lernen',T(4,'kooperativen')-0.15,L[3],WHITE,2]];
 return <Hell s={'Halt dich an\ntypische Bausteine'}>{[1,2].map(i=><rect key={i} x={133} y={1212-178*(i+1)+3} width={814} height={168} rx={18} fill="none" stroke="#9db8af" strokeWidth={6} strokeDasharray="20 16" opacity={lin(t,T(4,'Bausteinen')+i*0.25-0.2,T(4,'Bausteinen')+i*0.25+0.1)}/>)}{B.map(([s,at,c,tc,i]:any)=>{const f=lin(t,at-0.35,at+0.05,0,1,Easing.out(Easing.cubic)); if(f<=0)return null; const y=1212-178*(i+1); return <g key={s} transform={`translate(${(1-f)*(i%2?-1050:1050)} 0)`}><rect x={130} y={y} width={820} height={174} rx={18} fill={c} stroke={INK} strokeWidth={7}/>{[0,1,2,3].map(k=><rect key={k} x={210+k*190} y={y-26} width={90} height={28} rx={8} fill={c} stroke={INK} strokeWidth={6}/>)}<Tx x={540} y={y+90} s={68} c={tc}>{s}</Tx></g>;})}</Hell>;};
const S5=({t}:{t:number})=><Dunkel a="Deine Reflexion:" b={'Plan oder\nimprovisiert?'} y={205} sa={88} sb={98} dy={104}><Karten t={t} namen={['Plan','Improvisiert']} y={610} h={550}><g><rect x={-120} y={-140} width={240} height={290} rx={16} fill={WHITE} stroke={INK} strokeWidth={6}/>{[0,1,2].map(i=><g key={i}><Haken x={-70} y={-80+i*85} s={24}/><path d={`M -28 ${-80+i*85} h 115`} stroke="#b9c6c2" strokeWidth={14} strokeLinecap="round"/></g>)}</g><g><Figur x={0} y={75} s={170} schatten={false} c={MINT} t={t} art="oh"/><Tx x={-130} y={-90} s={110} c={GOLD}>?</Tx><Tx x={130} y={-70} s={90} c={GOLD}>?</Tx></g></Karten></Dunkel>;
export default reel({szenen:[S1,S2,S3,S4,S5],hell:[2,3,4],zoom:[3],schluessel:/^(Reflexion|nicht|Entwurf|Plan|gut|ändern|kognitiven|Aktivierung|kooperativen|Lernen|improvisiert)/,
 gruppen:{1:[4,2,2,3,3],2:[4,3,2,3],3:[5,2,3,4,4],4:[4,2,2,4,1,3],5:[4,2,2]}});
