"""usage: get_voice.py <json de creative_get_flow_run_status> <id> -> voix/<id>.mp3 + voix/<id>.json (mots minutes)"""
import json,sys,subprocess,re
t=open(sys.argv[1]).read(); d=json.JSONDecoder().raw_decode(t[t.index('{'):])[0]; m=d['media'][0]
l=(d.get('generation_links') or [{}])[0]
for u in [m['url'],l.get('download_url'),l.get('fallback_download_url')]:
    if u and subprocess.run(['curl','-sfL','-m','60','-o',f'voix/{sys.argv[2]}.mp3',u]).returncode==0: break
else: sys.exit('telechargement impossible')
# retire les balises de ton [calm, low, ...], meme sur plusieurs mots
w=[];tag=False
for x in m['words']:
    if x['type']!='word': continue
    t=x['text']
    if t.startswith('['): tag=True
    if not tag: w.append(x)
    if t.endswith(']'): tag=False
json.dump(w,open(f'voix/{sys.argv[2]}.json','w')); print(' '.join(f"{i}:{x['text']}" for i,x in enumerate(w)))
