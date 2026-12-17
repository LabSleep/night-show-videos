"""usage: prepare.py specs/x.json -> public/build/{voice.wav,scene*.mp4}, props.json
Resserre les silences, accelere la voix, coupe les clips en 9:16.
Refuse un montage qui reprend trop les memes passages que la video precedente (voir clip_usage.py)."""
import json,subprocess,sys,os,shutil,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import clip_usage
spec=json.load(open(sys.argv[1])); words=json.load(open(spec['words'])); B='public/build'
shutil.rmtree(B,ignore_errors=True); os.makedirs(B)
run=lambda *a: subprocess.run(a,check=True,stdin=subprocess.DEVNULL)
tempo=spec.get('tempo',1.2); gap=spec.get('maxGap',.14); fps=30
segs=[]; off=0; out=[]
s0=max(0,words[0]['start']-.03); pos=0.0
for i,w in enumerate(words):
    out.append({'text':w['text'],'start':(pos+w['start']-s0)/tempo,'end':(pos+w['end']-s0)/tempo})
    nxt=words[i+1]['start'] if i+1<len(words) else None
    if nxt is None: segs.append((s0,w['end']+.25)); pos+=w['end']+.25-s0
    elif nxt-w['end']>gap:
        c=w['end']+gap/2; segs.append((s0,c)); pos+=c-s0; s0=nxt-gap/2
f=''.join(f"[0]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,areverse,afade=t=in:d=0.008,areverse[s{i}];" for i,(a,b) in enumerate(segs))
f+=''.join(f'[s{i}]' for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1,atempo={tempo},loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000"
run('ffmpeg','-y','-v','error','-i',spec['voice'],'-filter_complex',f,B+'/voice.wav')
total=pos/tempo+spec.get('tail',.5); sc=spec['scenes']; starts=[]
for s in sc:
    k=s['word']; assert words[k]['text'].strip('.,!?":').lower()==s['says'].lower(),(k,words[k]['text'],s['says'])
    starts.append(0 if k==0 else max(0,out[k]['start']-.04))
def sub(c,i,tag,crop):
    # 2e clip (incrustation ou ecran coupe) : c = {clip, from, speed?, x?, flip?, grade?}
    sp=c.get('speed',1); x=c.get('x',.5); fl=',hflip' if c.get('flip') else ''
    vf=f"setpts=(PTS-STARTPTS)/{sp},fps=30,{crop.format(x=x)},eq=gamma={c.get('gamma',1.3)}:saturation=1.1:contrast=1.05{fl}"
    run('ffmpeg','-y','-v','error','-ss',str(c['from']),'-i','assets/clips/'+c['clip'],'-an','-filter_complex','[0:v]'+vf+',tpad=stop_mode=clone:stop_duration=10','-frames:v',str(n),'-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',f'{B}/scene{i}{tag}.mp4')
    used.append([c['clip'],c['from'],c['from']+n/fps*sp])
    return {'src':f'build/scene{i}{tag}.mp4','pos':c.get('pos','tr'),'grade':c.get('grade'),'delay':c.get('delay',4)}
used=[]
res=[]
for i,s in enumerate(sc):
    a=round(starts[i]*fps); b=round((starts[i+1] if i+1<len(sc) else total)*fps); n=b-a+2
    sp=s.get('speed',1); z=s.get('zoom',1); x=s.get('x',.5); y=s.get('y',.5); g=s.get('gamma',1)
    h=round(1920*z/2)*2
    # -stream_loop evite une image figee si la scene depasse le clip
    vf=f"setpts=(PTS-STARTPTS)/{sp},fps=30,scale=-2:{h}:flags=lanczos,crop=1080:1920:(iw-1080)*{x}:(ih-1920)*{y},eq=gamma={g}:saturation={s.get('sat',1.1)}:contrast={s.get('contrast',1.05)}"
    if s.get('flip'): vf+=',hflip'
    if s.get('frame'):
        # cadre carre sur fond flou (style YonZ) : montre tout le perso, sans les bandes ni les textes de la cinematique
        vf=(f"setpts=(PTS-STARTPTS)/{sp},fps=30,eq=gamma={g}:contrast=1.05:saturation={s.get('sat',1.1)},split[p][q];"
            f"[p]crop=464:826:(iw-464)*{x}:86,scale=270:480,boxblur=14:2,eq=brightness=-0.08,scale=1080:1920[bg];"
            f"[q]crop=826:826:(iw-826)*{x}:86,scale=1080:1080:flags=lanczos[fg];[bg][fg]overlay=0:400"+(',hflip' if s.get('flip') else ''))
    run('ffmpeg','-y','-v','error','-ss',str(s['from']),'-i','assets/clips/'+s['clip'],'-an','-filter_complex','[0:v]'+vf+',tpad=stop_mode=clone:stop_duration=10','-frames:v',str(n),'-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',f'{B}/scene{i}.mp4')
    avail=(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','assets/clips/'+s['clip']]))-s['from'])/sp
    if avail<n/fps-.1: print(f'ATTENTION scene {i}: image figee, {avail:.1f}s dispo pour {n/fps:.1f}s')
    used.append([s['clip'],s['from'],s['from']+n/fps*sp])
    r={'src':f'build/scene{i}.mp4','a':a,'b':b,'t':s.get('transition','zoom'),'sfx':s.get('sfx','whoosh'),'push':s.get('push',.08),'grade':s.get('grade')}
    if s.get('pip'): r['pip']=sub(s['pip'],i,'p',"crop=ih:ih:(iw-ih)*{x}:0,scale=600:600")
    if s.get('split'): r['split']=sub(s['split'],i,'s',"crop=ih*1.125:ih:(iw-ih*1.125)*{x}:0,scale=1080:960")
    res.append(r)
clip_usage.check(sys.argv[1],used)
os.makedirs('public/images',exist_ok=True)
ov=[]
for o in spec.get('overlays',[]):
    if 'layer' in o: ov.append({'layer':o['layer'],'opacity':o.get('opacity',.6),'a':round(out[o['word']]['start']*fps),'d':round(o.get('dur',.4)*fps)}); continue
    if 'fx' in o: ov.append({'fx':o['fx'],'a':round(out[o['word']]['start']*fps),'d':round(o.get('dur',.3)*fps)}); continue
    if 'text' in o: ov.append({'text':o['text'],'a':round(out[o['word']]['start']*fps),'d':round(o.get('dur',1)*fps),'top':o.get('top',250)}); continue
    shutil.copy('assets/'+o['img'],'public/images/'+os.path.basename(o['img']))
    # l'image doit illustrer ce qui est dit (mot de la phrase a +/- 2 mots)
    cat=json.load(open('assets/images/catalogue.json'))['images'].get(os.path.basename(o['img']))
    near=' '.join(out[j]['text'] for j in range(max(0,o['word']-2),min(len(out),o['word']+3))).lower()
    if cat and not any(k in re.findall(r"[a-z']+",near) for k in cat['mots']):
        sys.exit(f"IMAGE HORS SUJET : {o['img']} ({cat['montre']}) sur « {near} ». Elle doit illustrer ce qui est dit : choisis le bon mot, une autre image, ou aucune image.")
    ov.append({'src':'images/'+os.path.basename(o['img']),'a':round(out[o['word']]['start']*fps),'d':round(o.get('dur',1)*fps),'w':o.get('width',420),'top':o.get('top',380),'left':o.get('left'),'anim':o.get('anim','pop'),'rot':o.get('rot',0),'round':o.get('round')})
json.dump({'words':out,'scenes':res,'overlays':ov,'ambiance':spec.get('ambiance'),'title':spec.get('title',''),'frames':round(total*fps)},open('props.json','w'))
print('duree',round(total,2),'s')
