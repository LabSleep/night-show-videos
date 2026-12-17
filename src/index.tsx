import React from "react";
import {registerRoot,Composition,AbsoluteFill,OffthreadVideo,Audio,Img,Sequence,staticFile,useCurrentFrame,spring,interpolate} from "remotion";
import "@fontsource/montserrat/latin-800.css";
const F="Montserrat, Arial, sans-serif";
// contour noir propre : trait derriere le remplissage blanc
const stroke=(w:number):React.CSSProperties=>({color:"#fff",WebkitTextStroke:`${w}px #000`,paintOrder:"stroke fill",fontFamily:F,fontWeight:800,textAlign:"center",textShadow:"0 6px 18px rgba(0,0,0,.45)"});
const cl={extrapolateLeft:"clamp",extrapolateRight:"clamp"} as const;
const Scene:React.FC<{s:any;first:boolean}>=({s,first})=>{const f=useCurrentFrame();const n=s.b-s.a;
 const i=first?1:interpolate(f,[0,7],[0,1],{...cl,easing:(t)=>1-Math.pow(1-t,3)});
 const z=s.t==="zoom"?1+(1-i)*.45:1.02; const x=s.t==="slide"?(1-i)*1080:0;
 const sh=s.t==="shake"?Math.max(0,1-f/12)*26:0;
 return <AbsoluteFill style={{transform:`translate(${x+Math.sin(f*2.7)*sh}px,${Math.cos(f*3.1)*sh}px) scale(${(z+(sh?.06:0))*(1+s.push*f/n)})`,filter:i<1&&s.t!=="shake"?`blur(${(1-i)*14}px)`:undefined}}>
  <OffthreadVideo src={staticFile(s.src)} muted/></AbsoluteFill>};
const Pop:React.FC<{o:any}>=({o})=>{const f=useCurrentFrame();const p=spring({frame:f,fps:30,config:{damping:11,stiffness:220}});const q=interpolate(f,[o.d-5,o.d],[1,0],cl);
 return <div style={{position:"absolute",top:o.top,width:"100%",display:"flex",justifyContent:"center"}}>{o.text?<div style={{...stroke(22),fontSize:96,transform:`scale(${p*q})`}}>{o.text}</div>:<Img src={staticFile(o.src)} style={{width:o.w,borderRadius:48,transform:`scale(${p*q}) rotate(${(1-p)*-18}deg)`,boxShadow:"0 24px 60px rgba(0,0,0,.6)"}}/>}</div>};
const Word:React.FC<{t:string}>=({t})=>{const f=useCurrentFrame();const p=spring({frame:f,fps:30,config:{damping:13,stiffness:320}});
 return <div style={{position:"absolute",top:1290,width:"100%",...stroke(20),fontSize:t.length>11?104:128,lineHeight:1.1,transform:`scale(${.72+.28*p})`}}>{t}</div>};
const V:React.FC<any>=({words,scenes,overlays})=><AbsoluteFill style={{background:"#000"}}>
 {scenes.map((s:any,i:number)=><Sequence key={i} from={s.a} durationInFrames={s.b-s.a+(i+1<scenes.length&&scenes[i+1].t==="slide"?7:0)}><Scene s={s} first={i===0}/></Sequence>)}
 <AbsoluteFill style={{background:"radial-gradient(circle at 50% 45%,transparent 55%,rgba(0,0,0,.5))"}}/>
 {overlays.map((o:any,i:number)=><Sequence key={"o"+i} from={o.a} durationInFrames={o.d}><Pop o={o}/><Audio src={staticFile("sfx/pop.wav")} volume={.45}/></Sequence>)}
 {words.map((w:any,i:number)=>{const a=Math.round(w.start*30);const b=i+1<words.length?Math.round(words[i+1].start*30):Math.round(w.end*30)+10;return b>a?<Sequence key={"w"+i} from={a} durationInFrames={b-a}><Word t={w.text.replace(/["“”]/g,"").replace(/[.,:!]+$/,"")}/></Sequence>:null})}
 {scenes.map((s:any,i:number)=>i&&s.sfx?<Sequence key={"x"+i} from={Math.max(0,s.a-(s.sfx==="boom"?0:1))}><Audio src={staticFile(`sfx/${s.sfx}.wav`)} volume={s.sfx==="boom"?.45:.6}/></Sequence>:null)}
 <Audio src={staticFile("build/voice.wav")}/></AbsoluteFill>;
registerRoot(()=><Composition id="NightShow" component={V} width={1080} height={1920} fps={30} durationInFrames={900} defaultProps={{words:[],scenes:[],overlays:[]} as any} calculateMetadata={({props}:any)=>({durationInFrames:props.frames??900})}/>);
