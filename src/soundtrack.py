"""A background environment built for the film. Four stereo perspectives.
Wind is filtered turbulence. Water includes very short resonant bubble chirps.
The tank's three-bladed rotor modulation follows the actual Blender angular phase.
"""
from scorelib import *
from scipy.ndimage import gaussian_filter1d,uniform_filter1d,maximum_filter1d
from scipy.interpolate import PchipInterpolator
from math import pi,tau
def norm(x):
 return x/max(.00000001,rms(x))
def env_slow(rng,n,hz):
 x=np.arange(0,n,dtype='f')/n
 xp=np.linspace(0,1,max(4,round(n*hz/FS)))
 return PchipInterpolator(xp,rng.uniform(.06,.99,len(xp)))(x).astype('f')
def noise(rng,sec,low,high):
 x=filt(rng.standard_normal(round(sec*FS),'f'),low,'high')
 return norm(filt(x,high))
def breeze(sec,rng,autumn=False,wintry=False):
 n=round(sec*FS)
 pressure=env_slow(rng,n,.392)
 a=[]
 for j in range(2):
  dry=.125 if autumn else .032 if wintry else .068
  low=.487*noise(rng,sec,115 if not wintry else 78,491)*(.33+.91*pressure)
  mid=.281*noise(rng,sec,468,1523)*(.66+.41*env_slow(rng,n,1.31))
  high=dry*noise(rng,sec,1799,6797)*(.22+.46*pressure+env_slow(rng,n,2.77))
  if autumn:
   high+=.052*noise(rng,sec,3311,10111)*env_slow(rng,n,14)
  a.append(low+mid+high)
 return norm(stereo(np.stack(a,axis=1),0.,.713))
def bird(rng,dur,keys,ratio=1.,trem=0.):
 t=np.arange(round(dur*FS),dtype='f')/FS;u=t/dur
 y=PchipInterpolator(np.linspace(0,1,len(keys)),keys)(u)
 hz=y*(1.+.015*np.sin(tau*t*34)+.003*np.sin(tau*t*153))
 phase=tau*np.cumsum(hz)*ratio/FS
 amp=np.maximum(0.,np.sin(pi*u))**.85
 amp*=1+trem*np.sin(tau*(33*t+12*t*t))
 tone=(.94*np.sin(phase)+.207*np.sin(phase*2.+.463)+.054*np.sin(phase*3.))+rng.standard_normal(len(t),dtype='f')*.032
 return (tone*amp).astype('f')
def song(rng,voice,pan):
 call=np.zeros((round(2.88*FS),2),'f')
 melodic=[
 [(0,.15,[2995,3398,3848,3561,2973]),(.23,.13,[3140,3412,3623,2989]),(.53,.226,[3056,3751,4191,3487,2933]),(.97,.11,[3312,4349,3112])],
 [(0,.262,[2180,2183,2833,2645,2416,2084]),(.43,.179,[2455,2291,2505,2813]),(.676,.124,[2431,2521,2110]),(.837,.101,[2844,3005,2522])],
 [(0,.073,[4100,3216,2979]),(.158,.061,[4050,3256,3110]),(.291,.091,[3401,3944,4631,3841]),(.821,.119,[4473,3843,3749]),(.976,.097,[4017,4695,3466])]][voice%3]
 trans=rng.uniform(.86,1.107)
 for t,d,p in melodic:
  snd=bird(rng,d,p,trans,rng.uniform(.03,.274));src=stereo(np.stack([snd,np.roll(snd,round(25*pan))],axis=-1),pan,.631)
  put(call,t,src,rng.uniform(.64,1.))
  put(call,t+.075,src[:,::-1],.174);put(call,t+.137,src,.063)
 return call
def water(rng,sec):
 n=round(sec*FS)
 a=noise(rng,sec,135,831)*(.34+env_slow(rng,n,1.261))*.22
 b=[]
 for j in range(2):
  splash=(.58*noise(rng,sec,405,1812)+.32*noise(rng,sec,1771,4321))
  wave=.12+env_slow(rng,n,.793)*env_slow(rng,n,2.117)*(.59+env_slow(rng,n,7.2))
  b.append(a+splash*wave)
 pool=np.stack(b,axis=1)
 seq=np.arange(round(sec*23))
 for j in seq:
  t=rng.uniform(0,sec)
  freq=rng.uniform(713,2030)*rng.uniform(.36,1.39)
  life=rng.uniform(.013,.084)
  ts=np.arange(round(life*FS),dtype='f')/FS
  wave=np.sin(tau*freq*(ts+ts**2*rng.uniform(.367,4.37)))*np.exp(-ts*6.3/life)*np.minimum(ts/.001,1.)
  y=stereo(np.stack([wave,wave],axis=1),rng.uniform(-.84,.84))
  put(pool,t,y,rng.uniform(.016,.447))
 return norm(pool)
def scattering(rng,sec=14.96):
 # Individual dry leaves brushed across the paving.
 y=np.zeros((round(sec*FS),2),'f')
 for j in range(2019):
  dur=rng.uniform(.009,.093)
  t=rng.uniform(0,sec)
  b=noise(rng,dur,rng.uniform(1730,4247),8231)*np.exp(-np.linspace(0,4,round(FS*dur),dtype='f'))
  push=(math.sin(1.36*t+2.31+.56*math.sin(2.23*t))*.5+.5)**2
  put(y,t,stereo(np.stack((b,b),axis=1),rng.uniform(-.722,.767)),rng.uniform(.026,.341)*(.24+1.4*push))
 return norm(y)
def wash():
 rng=np.random.default_rng(16623)
 world=np.zeros((180*FS,2),'f');returns=np.zeros_like(world)
 def emit(begin,snd,amount,tail=.83,attack=.853,verb=.14):
  y=edge(snd,attack,tail);put(world,begin,y,db(amount))
  if verb:put(returns,begin,y,db(amount)*verb)
 for begin,end,p,a,w in [(0,35.06,-50.39,False,False),(61.05,71.14,-49.79,False,False),(83.91,120.9,-55.66,False,False),(121.24,137.211,-48.44,True,False),(136.44,154.87,-53.7,False,False),(164.7,179.7,-52.83,False,True)]:
  emit(begin,breeze(end-begin,rng,a,w),p-1.42,1.03,1.711,0.)
 for start,j,where,level in [(3.73,1,-.42,-46.9),(7.43,2,.51,-47.66),(16.36,0,.34,-46.84),(18.61,1,-.461,-41.37),(20.18,2,.333,-48.53),(25.692,0,-.27,-46.44),(61.9,1,.336,-45.45),(64.51,0,-.364,-48.31),(89.34,1,.161,-48.21),(94.62,2,-.647,-47.94),(99.37,1,-.41,-43.84),(109.614,0,.526,-46.14),(113.172,1,-.3,-46.82),(133.188,2,-.461,-48.9),(144.211,1,.41,-49.64)]:
  emit(start,song(rng,j,where),level-1.68,.33,.018,.49)
 for start,length,dbs in [(70.17,14.2,-53.23),(84.84,14.36,-49.11),(96.56,8.87,-53.11),(104.337,17.364,-47.49),(168.93,4.248,-57.03)]:
  emit(start,water(rng,length),dbs,.74,.86,.19)
 emit(121.79,scattering(rng),-56.88,1.13,.62,.191)
 for start,dur,src in [(76.5,4.5,130),(81.,3.,283)]:
  t=np.arange(round(dur*FS))/FS+(src-1)/30.
  a=t*tau*7/24+.071*np.sin(2*tau*t/24)-.288
  rotor=.033+.967*(.5+.5*np.cos(3*a))**3
  x=(noise(rng,dur,99,623)*.882+noise(rng,dur,728,2284)*.211)*rotor
  emit(start,stereo(np.stack([x,np.roll(x,91)],axis=1),.061),-46.91 if start>80 else -51.71,.19,.154,.43)
 world+=room(returns,2.04,161)*.773
 sf.write(str(BASE/'ambience.wav'),world,FS,subtype='FLOAT')
 print('AMBIENCE',peak(world),rms(world),flush=True)
 return world
def eq(x,f,q,gain):
 a=10**(gain/40.);omega=2*pi*f/FS;alpha=np.sin(omega)/(2*q);m=-2*np.cos(omega)
 return signal.lfilter([1.+alpha*a,m,1.-alpha*a],[1.+alpha/a,m,1.-alpha/a],x,axis=0).astype('f')
def compress(x,limit=-1.46):
 # Smooth stereo-linked lookahead peak restraint. The detector is padded
 # on both sides; short transients never reset the gain abruptly.
 p=np.max(abs(x),axis=1);m=db(limit)
 y=maximum_filter1d(p,size=2461,mode='nearest')
 g=np.minimum(1.,m/(y+1.e-8))
 g=uniform_filter1d(g,1517,mode='nearest')
 g=uniform_filter1d(g,511,mode='nearest')
 return x*g[:,None]
def master():
 mus=sf.read(BASE/'music_raw.wav',dtype='float32')[0]
 world=wash()if not os.getenv('FAST')else sf.read(BASE/'ambience.wav',dtype='float32')[0]
 gain=float(os.getenv('FADER','10.04'))
 foley=float(os.getenv('FIELD','1.12'))
 y=mus+foley*world
 y=filt(y,27.63,'high')
 y=eq(y,172.,.801,-1.076)
 y=eq(y,535.,.9,-.62)
 y=eq(y,3353.,.674,.876)
 y=eq(y,8769.,.936,.81)
 y=compress(y*db(gain),-1.698)
 assert peak(y)<.845 and np.isfinite(y).all()
 edge(y,.061,.221)
 sf.write(str(BASE/'film_mix.wav'),y,FS,subtype='PCM_24')
 print('Master',len(y),FS,len(y)/FS,'max/rms',peak(y),rms(y),'L/R',np.corrcoef(y.T)[0,1])
if __name__=='__main__':master()
