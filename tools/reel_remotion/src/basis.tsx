// MrMint Reel mit Remotion: gemeinsame Bausteine und Motor. Regeln: README.md im selben Ordner.
import React from 'react';
import {Composition,AbsoluteFill,useCurrentFrame,spring,interpolate,staticFile,Audio,Img,delayRender,continueRender,Easing} from 'remotion';
import {evolvePath} from '@remotion/paths';
export {AbsoluteFill,Easing,interpolate};

const h=delayRender();
Promise.all([new FontFace('H',`url(${staticFile('head.otf')})`).load(),new FontFace('B',`url(${staticFile('body.otf')})`).load()])
 .then(f=>{f.forEach(x=>(document as any).fonts.add(x));continueRender(h);});

const FPS=30, DG='#104839', WHITE='#fff', MINT='#2ca89e', INK='#121a18', GREY='#96a09d', GREYL='#e2e7e5', RED='#c8463c', PAPER='#f6f8f7',
 GOLD='#fcd046', HELL='#ffecaf', HOLZ='#966e46', WAND='#deF0eb', BODENH='#c1e0d7', BODEND='#1e5e4d';
// selbstzeichnender Strich
const Zug=({d,t,at,dur=0.35,c=GOLD,w=12}:any)=>{const p=lin(t,at,at+dur); if(p<=0.001)return null; const e=evolvePath(p,d);
 return <path d={d} stroke={c} strokeWidth={w} fill="none" strokeLinecap="round" strokeLinejoin="round" strokeDasharray={e.strokeDasharray} strokeDashoffset={e.strokeDashoffset}/>;};

// Farben der Leute
const L=['#4682a0','#e6be5a','#78afa5','#cd825f','#968cbe'];

type Wd=[string,number,number];
let WORTE:any={}, SEG:{i:number,lead:number,from:number,d:number}[]=[], TOTAL=0;
const words=(i:number)=>WORTE[String(i)] as Wd[];
// Vor allem anderen aufrufen: Zeiten aus audio_neu/worte.json laden
const lade=(j:any)=>{WORTE=j.worte; let acc=0; const ks=Object.keys(WORTE).map(Number).sort((a,b)=>a-b);
 SEG=ks.map((i,n)=>{const w=words(i);const lead=n===0?0.1:0.13, tail=n===ks.length-1?0.55:0.08;
  const d=Math.round((lead+w[w.length-1][2]+tail)*FPS); const s={i,lead,from:acc,d}; acc+=d; return s;}); TOTAL=acc;};
// Zeitpunkt, zu dem ein Wort auf einer Folie gesprochen wird (erster Treffer, Gross/Klein egal: bei doppelten Woertern das Nachbarwort nehmen)
const T=(i:number,s:string)=>{const w=words(i).find(w=>w[0].toLowerCase().startsWith(s.toLowerCase())); if(!w)throw new Error(`Wort "${s}" fehlt auf Folie ${i}`); return w[1];};

// Helfer: t = Sekunden in der Tonspur der Folie, f = Frames seit Folienbeginn
const sp=(t:number,at:number,damping=13,stiffness=170)=>spring({frame:(t-at)*FPS,fps:FPS,config:{damping,stiffness,mass:0.7}});
const lin=(t:number,a:number,b:number,x=0,y=1,e=Easing.inOut(Easing.cubic))=>interpolate(t,[a,b],[x,y],{extrapolateLeft:'clamp',extrapolateRight:'clamp',easing:e});

const Tx=({x,y,s,c=INK,children,op=1,a='middle',body=false}:any)=>
 <text x={x} y={y} fontFamily={body?'B':'H'} fontSize={s} fill={c} opacity={op} textAnchor={a} dominantBaseline="central">{children}</text>;
const Pop=({p,x,y,r=0,children}:any)=> p<=0.01?null:
 <g transform={`translate(${x} ${y}) rotate(${r}) scale(${p}) translate(${-x} ${-y})`}>{children}</g>;

type Art='froh'|'neutral'|'muede'|'oh';
const Figur=({x,y,s,c,art='froh',t,look=0,phase=0,schatten=true}:{x:number,y:number,s:number,c:string,art?:Art,t:number,look?:number,phase?:number,schatten?:boolean})=>{
 const r=s*0.45, br=Math.sin((t+phase)*3.1), hy=y-s*0.9+br*3, blink=((t+phase*1.7+x*0.013)%2.3)<0.13;
 const lw=Math.max(r*0.09,3);
 return <g>
  {schatten&&<ellipse cx={x} cy={y+s*0.75} rx={s*0.85} ry={9} fill="#000" opacity={0.12}/>}
  <path d={`M ${x-s*0.8} ${y+s*0.55} a ${s*0.8} ${s*0.75+br*3} 0 0 1 ${s*1.6} 0 Z`} fill={c}/>
  <g transform={`rotate(${look*5} ${x} ${hy+r})`}>
   <circle cx={x} cy={hy} r={r} fill={c}/>
   {[-1,1].map(g=>{const ex=x+g*r*0.38+look*r*0.14, ey=hy-r*0.08;
     return blink||art==='muede'? <path key={g} d={`M ${ex-r*0.18} ${ey} h ${r*0.36}`} stroke={INK} strokeWidth={lw} strokeLinecap="round"/>
       : <circle key={g} cx={ex} cy={ey} r={r*0.11} fill={INK}/>;})}
   {art==='froh'&&<path d={`M ${x-r*0.4} ${hy+r*0.28} q ${r*0.4} ${r*0.38} ${r*0.8} 0`} stroke={INK} strokeWidth={lw} fill="none" strokeLinecap="round"/>}
   {art==='neutral'&&<path d={`M ${x-r*0.28} ${hy+r*0.42} h ${r*0.56}`} stroke={INK} strokeWidth={lw} strokeLinecap="round"/>}
   {art==='muede'&&<path d={`M ${x-r*0.26} ${hy+r*0.52} q ${r*0.26} ${-r*0.22} ${r*0.52} 0`} stroke={INK} strokeWidth={lw} fill="none" strokeLinecap="round"/>}
   {art==='oh'&&<ellipse cx={x} cy={hy+r*0.45} rx={r*0.14} ry={r*0.18} fill={INK}/>}
  </g></g>;};

const Blase=({x0,y0,x1,y1,tx,line=MINT,children,p}:any)=>
 <Pop p={p} x={tx+14} y={y1+56}>
  <path d={`M ${x0+32} ${y0} H ${x1-32} a 32 32 0 0 1 32 32 V ${y1-32} a 32 32 0 0 1 -32 32 H ${tx+56} L ${tx+14} ${y1+54} L ${tx} ${y1} H ${x0+32} a 32 32 0 0 1 -32 -32 V ${y0+32} a 32 32 0 0 1 32 -32 Z`}
   fill={WHITE} stroke={line} strokeWidth={8} strokeLinejoin="round"/>{children}</Pop>;

const Uhr=({x,y,r,m,c,sw}:any)=><g stroke={c} strokeLinecap="round" fill="none">
 <circle cx={x} cy={y} r={r} strokeWidth={sw}/>
 {[...Array(12)].map((_,k)=><path key={k} d={`M ${x} ${y-r+10} v 14`} strokeWidth={5} transform={`rotate(${k*30} ${x} ${y})`}/>)}
 <path d={`M ${x} ${y} v ${-r*0.5}`} strokeWidth={10} transform={`rotate(${m/12} ${x} ${y})`}/>
 <path d={`M ${x} ${y} v ${-r*0.76}`} strokeWidth={7} transform={`rotate(${m} ${x} ${y})`}/>
 <circle cx={x} cy={y} r={10} fill={c}/></g>;


const Svg=({children,style}:any)=><svg width={1080} height={1920} style={{position:'absolute',left:0,top:0,overflow:'visible',...style}}>{children}</svg>;
const Box=({x,y,w,h,style,children}:any)=><div style={{position:'absolute',left:x,top:y,width:w,height:h,...style}}>{children}</div>;
const txt=(size:number,color:string,extra:any={}):React.CSSProperties=>({fontFamily:'H',fontSize:size,color,textAlign:'center',lineHeight:1.12,...extra});
const Worte=({s,t,at,size,color,y,step=0.09}:any)=><div style={{position:'absolute',top:y,width:1080,display:'flex',justifyContent:'center',gap:size*0.24,perspective:700}}>
 {s.split(' ').map((w:string,k:number)=>{const p=sp(t,at+k*step,11,190);return <span key={k} style={{...txt(size,color),display:'inline-block',whiteSpace:'nowrap',opacity:Math.min(1,p*1.5),transform:`translateY(${(1-p)*50}px) rotateX(${(1-p)*-85}deg)`,textShadow:'0 6px 0 rgba(0,0,0,.18)'}}>{w}</span>;})}</div>;

// Kamera: Punkt (cx,cy) der Welt steht in der Bildmitte bei (540,my), z = Vergroesserung
const Kam=({z=1,cx=540,cy=886,my=886,children}:any)=><div style={{position:'absolute',left:0,top:0,width:1080,height:1920,transformOrigin:'0 0',transform:`translate(540px,${my}px) scale(${z}) translate(${-cx}px,${-cy}px)`}}>{children}</div>;
const Titel=({s,y=205,size=90,c=WHITE,op=1}:any)=><div style={{position:'absolute',top:y,width:1080,whiteSpace:'pre-line',...txt(size,c),opacity:op}}>{s}</div>;
const Haken=({x,y,s=40,p=1,c=MINT}:any)=><Pop p={p} x={x} y={y}><circle cx={x} cy={y} r={s} fill={c} stroke={WHITE} strokeWidth={s*0.12}/><path d={`M ${x-s*0.42} ${y+s*0.02} l ${s*0.3} ${s*0.34} l ${s*0.56} ${-s*0.66}`} stroke={WHITE} strokeWidth={s*0.2} fill="none" strokeLinecap="round" strokeLinejoin="round"/></Pop>;
// Blatt mit Schreibzeilen; fuell 0..1 schreibt die Zeilen nacheinander
const Blatt=({x,y,w,h,fuell=1,n=6,bg=WHITE,c='#b9c6c2',rand=INK}:any)=><g><rect x={x} y={y} width={w} height={h} rx={w*0.04} fill={bg} stroke={rand} strokeWidth={Math.max(2,w*0.014)}/>
 {[...Array(n)].map((_,i)=>{const q=Math.max(0,Math.min(1,fuell*n-i)); return q>0&&<path key={i} d={`M ${x+w*0.13} ${y+h*(0.16+0.72*i/(n-0.4))} h ${w*(i%3===2?0.48:0.74)*q}`} stroke={c} strokeWidth={h*0.028} strokeLinecap="round"/>;})}</g>;
const Buch=({x,y,w,h,s='Schulbuch',size}:any)=><g><rect x={x+8} y={y+10} width={w} height={h} rx={12} fill="#f3efe2" stroke={INK} strokeWidth={5}/><rect x={x} y={y} width={w} height={h} rx={12} fill={MINT} stroke={INK} strokeWidth={6}/><path d={`M ${x+w*0.13} ${y+3} v ${h-6}`} stroke="#1c7b74" strokeWidth={8}/><Tx x={x+w*0.57} y={y+h*0.36} s={size||w*0.13} c={WHITE}>{s}</Tx></g>;

// Buehnen: heller oder dunkler Grund mit Boden und Titel
const Hell=({s,size=94,y=205,children}:any)=><AbsoluteFill style={{background:'#dcf0ea'}}><Svg><rect x={0} y={1212} width={1080} height={708} fill={BODENH}/>{children}</Svg>{s&&<Titel s={s} c={DG} size={size} y={y}/>}</AbsoluteFill>;
const Dunkel=({a,b,sa=92,sb=104,y=305,dy=112,children}:any)=><AbsoluteFill style={{background:'linear-gradient(#0a2f26 0%,#104839 45%,#175241 100%)'}}><Svg><rect x={0} y={1212} width={1080} height={708} fill={BODEND}/>{children}</Svg><Titel s={a} y={y} size={sa}/><Titel s={b} y={y+dy} size={sb} c={GOLD}/></AbsoluteFill>;
// Beschriftetes Feld
const Schild=({x,y,w,h=90,s,size=52,bg=WHITE,c=DG,rand=INK,rx=18,p=1,r=0}:any)=><Pop p={p} x={x} y={y} r={r}><rect x={x-w/2} y={y-h/2} width={w} height={h} rx={rx} fill={bg} stroke={rand} strokeWidth={6}/><Tx x={x} y={y+3} s={size} c={c}>{s}</Tx></Pop>;
// Gleich helle Auswahlkarten fuer die Schlussfrage. Inhalt je Karte um (0,0) zeichnen
const Karten=({t,namen,at=0.05,y=590,h=560,size=54,children}:any)=>{const n=namen.length,w=n===2?470:318,g=n===2?510:340; const C=React.Children.toArray(children);
 return <>{namen.map((s:string,i:number)=>{const p=sp(t,at+i*0.18,13,110),x=50+i*g-(n===3?20:0); return <g key={s} transform={`translate(${x} ${y+(1-p)*800})`}><rect x={0} y={0} width={w} height={h} rx={42} fill="#1e5e4d" stroke={GOLD} strokeWidth={9}/><g transform={`translate(${w/2} ${h*0.42})`}>{C[i]}</g><Tx x={w/2} y={h-72} s={size} c={WHITE}>{s}</Tx></g>;})}<rect x={0} y={1212} width={1080} height={708} fill={BODEND}/></>;};
const KL=['#e6a04a','#9a7fc4','#5f97cf','#cd825f','#78afa5','#e6be5a'];

// Klappuhr-Ziffer
const Klapp=({v,prev,p,x}:any)=>{const face=(s:string):React.CSSProperties=>({...txt(150,WHITE),height:230,lineHeight:'230px'});
 const Half=({s,top,style}:any)=><div style={{position:'absolute',left:0,top:top?0:115,width:210,height:115,overflow:'hidden',background:top?'#1d2b28':'#24342f',borderRadius:top?'22px 22px 0 0':'0 0 22px 22px',backfaceVisibility:'hidden',...style}}><div style={{...face(s),marginTop:top?0:-115}}>{s}</div></div>;
 return <div style={{position:'absolute',left:x,top:0,width:210,height:230,perspective:600}}>
  <Half s={v} top/><Half s={prev} top={false}/>
  {p<0.5?<Half s={prev} top style={{transformOrigin:'50% 100%',transform:`rotateX(${-p*180}deg)`}}/>:<Half s={v} top={false} style={{transformOrigin:'50% 0%',transform:`rotateX(${(1-p)*180}deg)`}}/>}
  <Box x={0} y={113} w={210} h={4} style={{background:'#000'}}/></div>;};

// szenen: eine Komponente je Folie; gruppen: Woerter je Untertitel (Summe = Wortzahl); schluessel: gelbe Woerter;
// hell: Folien mit hellem Grund (Logo gruen); zoom: Folien, in die hineingezoomt statt geschoben wird
type Opt={szenen:React.FC<{t:number}>[],gruppen:Record<number,number[]>,schluessel:RegExp,hell?:number[],zoom?:number[]};
// Untertitel: Wortgruppen wie im Original, nur Schluesselwoerter gelb
const Untertitel=({n,f,o}:{n:number,f:number,o:Opt})=>{const s=SEG[n], t=f/FPS-s.lead, w=words(s.i); let a=0;
 const gr=o.gruppen[s.i].map(c=>w.slice(a,a+=c)); let g=gr[0]; for(const x of gr) if(t>=x[0][1]-0.05) g=x;
 const p=sp(t,g===gr[0]?-0.2:g[0][1]-0.03,14,260);
 const len=g.map(x=>x[0]).join(' ').length; const fs=Math.min(72,Math.floor(1560/len));
 return <div style={{position:'absolute',top:1279,width:1080,display:'flex',justifyContent:'center'}}>
  <div style={{display:'flex',gap:12,alignItems:'center',height:132,padding:'0 24px',borderRadius:34,background:'rgba(8,40,32,0.94)',transform:`scale(${0.9+0.1*p})`,fontFamily:'H',fontSize:fs,whiteSpace:'nowrap'}}>
   {g.map((x,k)=>{const key=o.schluessel.test(x[0]);
     return <span key={k} style={{color:key?GOLD:WHITE,padding:'4px 10px'}}>{x[0]}</span>;})}
  </div></div>;};


const Folie=({n,f,o}:{n:number,f:number,o:Opt})=>{const s=SEG[n],t=f/FPS-s.lead,S=o.szenen[n]; const hell=(o.hell||[]).includes(s.i);
 return <AbsoluteFill style={{overflow:'hidden'}}><S t={t}/>
  <Img src={staticFile(hell?'logo_g.png':'logo_w.png')} style={{position:'absolute',left:60,top:1436,height:120}}/>
  <div style={{position:'absolute',right:60,top:1482,...txt(34,hell?'#5a6964':'#cfe5de')}}>@mrmint18</div></AbsoluteFill>;};
const Video=({o}:{o:Opt})=>{const frame=useCurrentFrame(); let n=0; SEG.forEach((s,i)=>{if(frame>=s.from)n=i;});
 const f=frame-SEG[n].from, D=11; const q=n>0&&f<D?lin(f,0,D,0,1,Easing.inOut(Easing.cubic)):1; const zoomArt=(o.zoom||[]).includes(SEG[n].i);
 const bl=Math.sin(Math.PI*q)*14;
 return <AbsoluteFill style={{background:DG}}>
  {q<1&&<AbsoluteFill style={zoomArt?{transform:`scale(${1+q*1.6})`,opacity:1-q,filter:`blur(${bl}px)`,zIndex:2}:{transform:`translateX(${-q*100}%)`,filter:`blur(${bl}px)`}}><Folie o={o} n={n-1} f={SEG[n-1].d+f}/></AbsoluteFill>}
  <AbsoluteFill style={q<1?(zoomArt?{transform:`scale(${0.8+0.2*q})`,zIndex:1}:{transform:`translateX(${(1-q)*100}%)`,filter:`blur(${bl}px)`}):{}}><Folie o={o} n={n} f={f}/></AbsoluteFill>
  <AbsoluteFill style={{zIndex:3}}><Untertitel o={o} n={n} f={f}/><Audio src={staticFile('ton.m4a')}/></AbsoluteFill>
 </AbsoluteFill>;};
const reel=(o:Opt)=>{SEG.forEach(s=>{const a=(o.gruppen[s.i]||[]).reduce((x,y)=>x+y,0); if(a!==words(s.i).length)throw new Error(`Untertitel Folie ${s.i}: ${a} statt ${words(s.i).length} Woerter`);});
 const C=()=><Video o={o}/>; return ()=><Composition id="reel" component={C} durationInFrames={TOTAL} fps={FPS} width={1080} height={1920}/>;};

export {FPS,DG,WHITE,MINT,INK,GREY,GREYL,RED,PAPER,GOLD,HELL,HOLZ,BODENH,BODEND,L,lade,T,sp,lin,Zug,Tx,Pop,Figur,Blase,Uhr,Svg,Box,txt,Worte,Klapp,Kam,Titel,Haken,Blatt,Buch,Hell,Dunkel,Schild,Karten,KL,reel};
