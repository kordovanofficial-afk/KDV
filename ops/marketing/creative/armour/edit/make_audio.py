# Original cinematic score + foley, synthesised with numpy (no samples, no licensing issues). Free.
import numpy as np, wave, sys
SR=44100; T=float(sys.argv[1]) if len(sys.argv)>1 else 23.6
n=int(SR*T); t=np.arange(n)/SR
rng=np.random.default_rng(7)
def lp(x,fc,order=2):   # zero-phase FFT low-pass
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(f/fc)**(2*order)); return np.fft.irfft(X,len(x))
def hp(x,fc,order=2):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); r=(f/fc)**(2*order); X*=r/(1+r); return np.fft.irfft(X,len(x))
def bp(x,a,b): return hp(lp(x,b),a)
def env(t0,a,d,length=None):   # attack/decay envelope starting at t0
    e=np.zeros(n); i0=int(t0*SR); L=int((a+d*5)*SR) if length is None else int(length*SR)
    tt=np.arange(min(L,n-i0))/SR
    if len(tt)==0: return e
    e[i0:i0+len(tt)]=np.minimum(1,tt/max(a,1e-4))*np.exp(-tt/d); return e
def midi(m): return 440*2**((m-69)/12)
def saw(f,ph=0): return 2*np.mod(f*t+ph,1)-1
# ---------- music: chord pad (Dm9 -> Bbmaj7 -> Gm9 -> Dm), 6s each, crossfaded
chords=[[50,57,60,64,65],[46,53,57,60,62],[43,53,58,62,65],[38,50,57,60,65]]
pad=np.zeros(n)
for ci,ch in enumerate(chords):
    s0=ci*T/4; w=np.clip(1-np.abs(t-(s0+T/8))/(T/8*1.15),0,1)**0.7
    layer=np.zeros(n)
    for m in ch:
        for det in (-0.12,0,0.11):
            f=midi(m)*2**(det/12); layer+=saw(f,rng.random())*0.5+np.sin(2*np.pi*f*t)*0.5
    pad+=layer*w
pad=pad/np.max(np.abs(pad))
dark=lp(pad,700); bright=lp(pad,2600); mix=np.clip(t/T,0,1)**1.2
pad=dark*(1-mix)+bright*mix
pad*=np.minimum(1,t/3.0)*np.minimum(1,(T-t)/2.5)
# ---------- low strings (cello-ish) long notes with vibrato
cel=np.zeros(n)
for i,m in enumerate([38,34,31,38]):
    s0=i*T/4; w=np.clip(1-np.abs(t-(s0+T/8))/(T/8*1.1),0,1)
    f=midi(m)*(1+0.004*np.sin(2*np.pi*5.2*t))
    ph=np.cumsum(f)/SR; cel+=(2*np.mod(ph,1)-1)*w
cel=lp(cel,900)*0.9
# ---------- sub drone D1 + slow breathing
sub=np.sin(2*np.pi*36.71*t)*(0.7+0.3*np.sin(2*np.pi*0.08*t))*np.minimum(1,t/2)*np.minimum(1,(T-t)/2)
# ---------- sparse bell/pluck notes (FM), long decay: elegance
def bell(t0,m,gain=1.0):
    f=midi(m); e=env(t0,0.004,1.4)
    mod=np.sin(2*np.pi*f*3.5*t)*e*2.0
    return np.sin(2*np.pi*f*t+mod)*e*gain
bells=np.zeros(n)
notes=[(0.9,74),(2.2,77),(4.4,81),(5.6,76),(7.6,74),(8.9,72),(10.4,77),(11.9,79),(13.4,74),(15.0,81),(16.4,77),(17.6,79),(19.1,86),(19.9,81),(21.0,74)]
for t0,m in notes: bells+=bell(t0,m,0.55)
# ---------- risers/hits
def boom(t0,f0=62,dur=1.8,g=1.0):
    e=env(t0,0.002,dur/4.5); fr=f0*np.exp(-(t-t0)*1.1); fr=np.where(t>=t0,fr,0)
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*e*g
hits=boom(0.25,60,2.2,0.6)+boom(18.65,55,3.4,1.1)
rise=np.zeros(n); r0,r1=14.6,18.6; m_=(t>=r0)&(t<=r1)
ramp=np.zeros(n); ramp[m_]=((t[m_]-r0)/(r1-r0))**2.2
nz=rng.standard_normal(n); rise=bp(nz,300,3500)*ramp*0.5
rise+=np.sin(2*np.pi*np.cumsum(110*2**(2*np.clip((t-r0)/(r1-r0),0,1)))/SR)*ramp*0.12*(t>=r0)*(t<=r1)
# ---------- foley (SFX)
def noise_burst(t0,dur,lo,hi,g,shape=1.0,att=0.01):
    x=bp(rng.standard_normal(n),lo,hi); e=np.zeros(n); i0=int(t0*SR); L=int(dur*SR); L=min(L,n-i0)
    tt=np.arange(L)/SR; e[i0:i0+L]=np.minimum(1,tt/att)*np.exp(-(tt/dur)*(3/shape)); return x*e*g
def click(t0,g=1.0,f=1900):
    e=env(t0,0.0005,0.012); body=np.sin(2*np.pi*f*t)*e; knock=noise_burst(t0,0.03,800,6000,0.8,1.0,0.0005); return (body*0.6+knock)*g
sfx=np.zeros(n)
for t0,d,g in [(1.5,0.9,0.5),(3.9,0.8,0.45),(5.1,0.9,0.5),(8.0,0.7,0.4),(11.5,1.1,0.35)]:   # leather rustle
    sfx+=noise_burst(t0,d,600,3200,g,1.4,0.06)*(1+0.5*np.sin(2*np.pi*9*t))
sfx+=click(2.95,0.9,1500)+click(3.1,0.5,1100)            # snap tab
sfx+=noise_burst(8.2,0.18,2500,9000,0.7,0.8,0.01)+noise_burst(8.38,0.22,2000,8000,0.5,0.8,0.01)   # page flick
sfx+=click(9.45,0.7,2600)+click(9.62,0.45,3100)           # pen click
sfx+=noise_burst(12.0,0.9,2500,9500,0.35,1.2,0.05)         # cash/paper rustle
sfx+=noise_burst(13.1,0.25,1500,7000,0.5,0.7,0.01)         # card slide
for tt0 in (3.55,7.05,10.55,14.05,18.55): sfx+=noise_burst(tt0-0.2,0.7,300,2500,0.35,1.5,0.25)   # soft whooshes
shim=bp(rng.standard_normal(n),5000,12000)*env(18.7,0.05,1.2)*0.12   # end-card shimmer
# ---------- bus + reverb
def reverb(x,wet,decay=2.4):
    L=int(decay*SR); tt=np.arange(L)/SR
    irs=[rng.standard_normal(L)*np.exp(-tt*3.0/decay) for _ in range(2)]
    N=1<<int(np.ceil(np.log2(len(x)+L)))
    out=[]
    for ir in irs:
        ir=lp(ir,6000); y=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(ir,N),N)[:len(x)]; out.append(y/np.max(np.abs(y)+1e-9))
    return np.stack(out,1)*wet
music=pad*0.55+cel*0.28+sub*0.33+bells*0.5+hits*0.55+rise*0.45
dry=np.stack([music,music],1)
wetm=reverb(music,0.55)
fx=sfx+shim
stereo=dry*0.8+wetm*0.55+np.stack([fx,fx],1)*0.9+reverb(fx,0.25)*0.5
# slight stereo width on pad
stereo[:,0]+=np.roll(pad,300)*0.05; stereo[:,1]+=np.roll(pad,-300)*0.05
stereo*=np.minimum(1,t/0.8)[:,None]*np.minimum(1,(T-t)/1.6)[:,None]
stereo/=np.max(np.abs(stereo))*1.08
w=wave.open("armour_score.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((stereo*32767).astype(np.int16).tobytes()); w.close()
print("score ok",T)
