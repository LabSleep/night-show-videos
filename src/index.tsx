import React from "react";
import {registerRoot,Composition,AbsoluteFill,OffthreadVideo,Audio,Img,Sequence,Loop,staticFile,useCurrentFrame,spring,interpolate} from "remotion";
import "@fontsource/montserrat/latin-800.css";
const F="Montserrat, Arial, sans-serif";
// contour noir propre : trait derriere le remplissage blanc (style des sous-titres : NE PAS CHANGER)
const stroke=(w:number):React.CSSProperties=>({color:"#fff",WebkitTextStroke:`${w}px #000`,paintOrder:"stroke fill",fontFamily:F,fontWeight:800,textAlign:"center",textShadow:"0 6px 18px rgba(0,0,0,.45)"});
const cl={extrapolateLeft:"clamp",extrapolateRight:"clamp"} as const;
const out3=(t:number)=>1-Math.pow(1-t,3);
// etalonnage par scene : rend un meme plan visuellement different
const GRADES:Record<string,string>={red:"sepia(.35) saturate(1.7) hue-rotate(-18deg)",cold:"saturate(.75) hue-rotate(185deg) brightness(1.05)",green:"sepia(.3) saturate(1.4) hue-rotate(55deg)",mono:"grayscale(1) contrast(1.25)",warm:"sepia(.25) saturate(1.3)"};

// transitions d'entree : zoom, zoomout, slide, whip, drop, shake, flash, glitch, spin, iris
const Scene:React.FC<{s:any;first:boolean}>=({s,first})=>{
 const f=useCurrentFrame();const n=Math.max(1,s.b-s.a);const t=s.t;
 const i=first?1:interpolate(f,[0,t==="iris"?10:7],[0,1],{...cl,easing:out3});
 let z=1.02,x=0,y=0,r=0,blur=0,clip:string|undefined;
 if(t==="zoom"){z=1+(1-i)*.45;blur=(1-i)*14}
 if(t==="zoomout"){z=.7+.32*i;blur=(1-i)*10}
 if(t==="slide"){x=(1-i)*1080;blur=(1-i)*10}
 if(t==="whip"){x=-(1-i)*1080;blur=(1-i)*28}
 if(t==="drop"){y=-(1-i)*1920;blur=(1-i)*10}
 if(t==="spin"){r=(1-i)*-25;z=1+(1-i)*.6;blur=(1-i)*12}
 if(t==="iris")clip=`circle(${i*80}% at 50% 50%)`;
 const sh=t==="shake"?Math.max(0,1-f/12)*26:0;
 const gl=t==="glitch"&&f<9&&f%3!==2;
 // leger mouvement "camera a l'epaule" + poussee lente
 const dx=Math.sin((f+s.a)*.07)*6,dy=Math.cos((f+s.a)*.05)*5;
 const filt=[s.grade&&GRADES[s.grade],blur>.3?`blur(${blur}px)`:"",gl?"contrast(1.6) saturate(2)":""].filter(Boolean).join(" ")||undefined;
 return <AbsoluteFill style={{clipPath:clip}}>
  <AbsoluteFill style={{transform:`translate(${x+dx+Math.sin(f*2.7)*sh+(gl?(f%2?28:-22):0)}px,${y+dy+Math.cos(f*3.1)*sh}px) rotate(${r}deg) scale(${(z+(sh?.06:0)+.02)*(1+s.push*f/n)})`,filter:filt}}>
   <OffthreadVideo src={staticFile(s.src)} muted/></AbsoluteFill>
  {gl?<AbsoluteFill style={{mixBlendMode:"screen",opacity:.55,transform:`translateX(${f%2?-18:14}px)`,filter:"sepia(1) saturate(6) hue-rotate(-50deg)"}}><OffthreadVideo src={staticFile(s.src)} muted/></AbsoluteFill>:null}
  {s.pip?<Pip s={s}/>:null}
  {s.split?<Split s={s}/>:null}
  {t==="flash"?<AbsoluteFill style={{background:"#fff",opacity:interpolate(f,[0,6],[.9,0],cl)}}/>:null}
 </AbsoluteFill>};

// incrustation d'un 2e clip dans un cadre (image dans l'image)
const PIPPOS:Record<string,React.CSSProperties>={tr:{top:170,right:50},tl:{top:170,left:50},br:{top:1010,right:50},bl:{top:1010,left:50}};
const Pip:React.FC<{s:any}>=({s})=>{const f=useCurrentFrame();const p=spring({frame:f-(s.pip.delay||4),fps:30,config:{damping:12,stiffness:200}});
 const rot=(s.pip.pos||"tr").endsWith("r")?4:-4;
 return <div style={{position:"absolute",width:470,height:470,...PIPPOS[s.pip.pos||"tr"],transform:`scale(${p}) rotate(${rot*(2-p)}deg)`,border:"10px solid #fff",borderRadius:34,overflow:"hidden",boxShadow:"0 24px 60px rgba(0,0,0,.7)"}}>
  <OffthreadVideo src={staticFile(s.pip.src)} muted style={{width:"100%",height:"100%",filter:s.pip.grade?GRADES[s.pip.grade]:undefined}}/></div>};
// ecran coupe en deux : 2e clip en bas
const Split:React.FC<{s:any}>=({s})=>{const f=useCurrentFrame();const p=interpolate(f,[0,8],[1,0],{...cl,easing:out3});
 return <div style={{position:"absolute",top:960,left:0,width:1080,height:960,transform:`translateY(${p*960}px)`,borderTop:"8px solid #000",overflow:"hidden"}}>
  <OffthreadVideo src={staticFile(s.split.src)} muted style={{width:"100%",height:"100%",filter:s.split.grade?GRADES[s.split.grade]:undefined}}/></div>};

// overlays : images (anim pop, slide, drop, spin, shake), texte (meme style), effets (flash, redpulse)
const Pop:React.FC<{o:any}>=({o})=>{const f=useCurrentFrame();const p=spring({frame:f,fps:30,config:{damping:11,stiffness:220}});const q=interpolate(f,[o.d-5,o.d],[1,0],cl);
 if(o.layer)return <AbsoluteFill style={{mixBlendMode:blend(o.layer),opacity:(o.opacity??.6)*q}}><OffthreadVideo src={staticFile(`fx/${o.layer}.mp4`)} muted style={{width:"100%",height:"100%",objectFit:"cover"}}/></AbsoluteFill>;
 if(o.fx==="flash")return <AbsoluteFill style={{background:"#fff",opacity:interpolate(f,[0,o.d],[.85,0],cl)}}/>;
 if(o.fx==="redpulse")return <AbsoluteFill style={{background:"radial-gradient(circle at 50% 50%,transparent 35%,rgba(160,0,0,.75))",opacity:(.55+.45*Math.sin(f*.5))*q}}/>;
 const a=o.anim||"pop";let tr=`scale(${p*q})`;
 if(a==="slide")tr=`translateX(${(1-p)*(o.left!=null&&o.left<400?-900:900)}px) rotate(${o.rot||0}deg) scale(${q})`;
 if(a==="drop")tr=`translateY(${(1-p)*-1200}px) rotate(${(o.rot||0)+(1-p)*25}deg) scale(${q})`;
 if(a==="spin")tr=`scale(${p*q}) rotate(${(1-p)*-360+(o.rot||0)}deg)`;
 if(a==="shake")tr=`scale(${p*q}) rotate(${(o.rot||0)+Math.sin(f*1.9)*6}deg)`;
 if(a==="pop")tr=`scale(${p*q}) rotate(${(1-p)*-18+(o.rot||0)}deg)`;
 const pos:React.CSSProperties=o.left!=null?{position:"absolute",top:o.top,left:o.left}:{position:"absolute",top:o.top,width:"100%",display:"flex",justifyContent:"center"};
 return <div style={pos}>{o.text?<div style={{...stroke(22),fontSize:96,transform:`scale(${p*q})`}}>{o.text}</div>:<Img src={staticFile(o.src)} style={{width:o.w,borderRadius:o.round??48,transform:tr,boxShadow:"0 24px 60px rgba(0,0,0,.6)"}}/>}</div>};
const Word:React.FC<{t:string}>=({t})=>{const f=useCurrentFrame();const p=spring({frame:f,fps:30,config:{damping:13,stiffness:320}});
 return <div style={{position:"absolute",top:1290,width:"100%",...stroke(20),fontSize:t.length>11?104:128,lineHeight:1.1,transform:`scale(${.72+.28*p})`}}>{t}</div>};
const OVERLAP=new Set(["slide","whip","drop","iris","spin"]);
const blend=(n:string):any=>/^(fumee|etincelles)/.test(n)?"screen":"overlay";
const Amb:React.FC<{a:any}>=({a})=><AbsoluteFill style={{mixBlendMode:blend(a.src),opacity:a.opacity??.45}}><Loop durationInFrames={170}><OffthreadVideo src={staticFile(`fx/${a.src}.mp4`)} muted style={{width:"100%",height:"100%",objectFit:"cover"}}/></Loop></AbsoluteFill>;
const V:React.FC<any>=({words,scenes,overlays,ambiance})=><AbsoluteFill style={{background:"#000"}}>
 {scenes.map((s:any,i:number)=><Sequence key={i} from={s.a} durationInFrames={s.b-s.a+(i+1<scenes.length&&OVERLAP.has(scenes[i+1].t)?10:0)}><Scene s={s} first={i===0}/></Sequence>)}
 {ambiance?<Amb a={ambiance}/>:null}
 <AbsoluteFill style={{background:"radial-gradient(circle at 50% 45%,transparent 55%,rgba(0,0,0,.5))"}}/>
 {overlays.map((o:any,i:number)=><Sequence key={"o"+i} from={o.a} durationInFrames={o.d}><Pop o={o}/>{o.fx||o.layer?null:<Audio src={staticFile("sfx/pop.wav")} volume={.45}/>}</Sequence>)}
 {words.map((w:any,i:number)=>{const a=Math.round(w.start*30);const b=i+1<words.length?Math.round(words[i+1].start*30):Math.round(w.end*30)+10;return b>a?<Sequence key={"w"+i} from={a} durationInFrames={b-a}><Word t={w.text.replace(/["“”]/g,"").replace(/[.,:!]+$/,"")}/></Sequence>:null})}
 {scenes.map((s:any,i:number)=>i&&s.sfx&&s.sfx!=="none"?<Sequence key={"x"+i} from={Math.max(0,s.a-(s.sfx==="boom"?0:1))}><Audio src={staticFile(`sfx/${s.sfx}.wav`)} volume={s.sfx==="boom"?.45:.6}/></Sequence>:null)}
 <Audio src={staticFile("build/voice.wav")}/></AbsoluteFill>;
registerRoot(()=><Composition id="NightShow" component={V} width={1080} height={1920} fps={30} durationInFrames={900} defaultProps={{words:[],scenes:[],overlays:[]} as any} calculateMetadata={({props}:any)=>({durationInFrames:props.frames??900})}/>);
