"""Rotation des clips : evite que chaque video reprenne les memes passages.

usage : python3 scripts/clip_usage.py          -> pour chaque clip, les passages LIBRES
                                                  (pas utilises par les 2 dernieres videos)
        (appele aussi par prepare.py : refuse un montage trop proche de la video precedente)

Les passages utilises par chaque video sont notes dans usage/<video>.json
(liste de [clip, debut, fin] en secondes dans le clip source)."""
import json,glob,os,subprocess,sys
MAX_PREV=0.35   # part maximale de passages deja vus dans la video precedente
MAX_TWO=0.65    # part maximale deja vue dans les 2 videos precedentes
MIN_CLIPS=4     # nombre minimum de clips differents par video
STEP=0.5

def dur(c):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','assets/clips/'+c]))

def past(exclude=None):
    """Videos precedentes, de la plus recente a la plus ancienne."""
    fs=[f for f in sorted(glob.glob('specs/20*.json')) if os.path.abspath(f)!=os.path.abspath(exclude or '')]
    return fs[::-1]

def windows(spec_path):
    stem=os.path.splitext(os.path.basename(spec_path))[0]
    u=f'usage/{stem}.json'
    if os.path.exists(u): return json.load(open(u))
    # anciennes videos : estimation de 1,4 s par scene
    out=[]
    for s in json.load(open(spec_path))['scenes']:
        sp=s.get('speed',1); out.append([s['clip'],s['from'],s['from']+1.4*sp])
        for k in ('pip','split'):
            if s.get(k): c=s[k]; out.append([c['clip'],c['from'],c['from']+1.4*c.get('speed',1)])
    return out

def cells(ws):
    st=set()
    for c,a,b in ws:
        t=a
        while t<b: st.add((c,round(t/STEP))); t+=STEP
    return st

def check(spec_path,used):
    stem=os.path.splitext(os.path.basename(spec_path))[0]
    if not stem.startswith('20'): return  # demo / essais
    mine=cells(used)
    AV=('ZommPersonnageParleZoomer.mp4','PersonnageQuiParleClip.mp4')
    av=[u for u in used if u[0] in AV]
    prev=past(spec_path)
    clips={u[0] for u in used}
    msg=[]
    if len(clips)<MIN_CLIPS: msg.append(f'seulement {len(clips)} clips differents (minimum {MIN_CLIPS})')
    if used and used[0][0] in AV: msg.append("la video s'ouvre sur l'avatar qui parle : ouvre sur un vrai plan de jeu")
    if len(av)>1: msg.append(f"{len(av)} plans de l'avatar qui parle (maximum 1)")
    if av and prev and any(u[0] in AV for u in windows(prev[0])) and len(windows(prev[0]))>0 and os.path.exists('usage/'+os.path.splitext(os.path.basename(prev[0]))[0]+'.json'):
        msg.append("l'avatar qui parle etait deja dans la video precedente : pas d'avatar cette fois")
    if prev and mine:
        p1=cells(windows(prev[0])); p2=p1|(cells(windows(prev[1])) if len(prev)>1 else set())
        r1=len(mine&p1)/len(mine); r2=len(mine&p2)/len(mine)
        print(f'repetition : {r1:.0%} deja vu dans la video precedente, {r2:.0%} dans les 2 precedentes')
        if r1>MAX_PREV: msg.append(f'{r1:.0%} des passages viennent deja de {os.path.basename(prev[0])} (max {MAX_PREV:.0%})')
        if r2>MAX_TWO: msg.append(f'{r2:.0%} des passages deja vus dans les 2 videos precedentes (max {MAX_TWO:.0%})')
    if msg:
        print('\nMONTAGE REFUSE, trop proche des videos precedentes :\n - '+'\n - '.join(msg))
        print('Change les clips / les "from" en prenant les passages libres ci-dessous, puis relance.\n')
        report(spec_path); sys.exit(2)
    os.makedirs('usage',exist_ok=True)
    json.dump(used,open(f'usage/{stem}.json','w'),indent=0)

def report(exclude=None):
    prev=past(exclude)[:2]
    busy=set().union(*[cells(windows(p)) for p in prev]) if prev else set()
    print('Passages LIBRES (pas utilises par '+', '.join(os.path.basename(p) for p in prev)+') :')
    for f in sorted(glob.glob('assets/clips/*.mp4')):
        c=os.path.basename(f); d=dur(c); free=[]; t=0.0
        while t<d:
            if (c,round(t/STEP)) not in busy:
                if free and abs(free[-1][1]-t)<1e-6: free[-1][1]=t+STEP
                else: free.append([t,t+STEP])
            t+=STEP
        free=[(a,min(b,d)) for a,b in free if min(b,d)-a>=0.8]
        print(f'  {c} ({d:.1f}s) : '+(', '.join(f'{a:.1f}-{b:.1f}' for a,b in free) or 'aucun'))

if __name__=='__main__':
    report()
