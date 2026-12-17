# Bruitages originaux (whoosh, pop, impact, montee) : libres de droits.
import numpy as np, wave
SR=44100; rng=np.random.default_rng(7)
def save(n,x):
    x=np.tanh(x/np.max(np.abs(x))*1.2)*0.9
    w=wave.open(f'public/sfx/{n}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
def sweep(dur,f0,f1,peak,q=1.2):
    n=int(SR*dur); t=np.linspace(0,1,n); x=rng.standard_normal(n); lo=bp=0.0; o=np.empty(n)
    f=f0*(f1/f0)**np.where(t<peak,t/peak,1-(t-peak)/(1-peak)*.6); g=2*np.sin(np.pi*np.minimum(f,7000)/SR)
    for i in range(n):
        lo+=g[i]*bp; hi=x[i]-lo-bp/q; bp+=g[i]*hi; o[i]=bp
    return o*np.where(t<peak,(t/peak)**2.2,((1-t)/(1-peak))**1.8)
save('whoosh',sweep(.38,350,4200,.45)); save('whoosh2',sweep(.3,700,6000,.35)); 
t=np.arange(int(SR*.12))/SR; save('pop',np.sin(2*np.pi*(380*t+2600*t*t))*np.exp(-t*38))
t=np.arange(int(SR*1.3))/SR; save('boom',np.sin(2*np.pi*(38*t+9*(1-np.exp(-t*14))))*np.exp(-t*3.6)+.25*rng.standard_normal(len(t))*np.exp(-t*45))
r=sweep(1.1,180,5000,.96); save('riser',r)
