"""A small multitimbral sampler and concert room, for original scores only.
The single notes come from Versilian Studios' CC0 VCSL and VSCO 2 CE libraries.
No backing tracks, stock compositions or performances of pre-existing tunes.
"""
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy import signal
from fractions import Fraction
import json,os,time,math,sys,collections,random
from functools import lru_cache
from samplerfetch import midi,ROOT
FS=48000
BASE=Path('build/audio');BASE.mkdir(exist_ok=True,parents=True)
def db(d):return 10.**(d/20.)
def freq(n):return 440.*2**((n-69)/12.)
def filt(x,cut,typ='low',order=2):
 return signal.sosfilt(signal.butter(order,cut,btype=typ,fs=FS,output='sos'),x,axis=0).astype('f')
def peak(x):return float(max(abs(x.max()),abs(x.min())))
def rms(x):return float(np.sqrt((x*x).mean()))
def cosine(n):
 return (.5-.5*np.cos(np.linspace(0,np.pi,max(1,n),dtype='f')))
def edge(y,seconds=.02,tail=.13):
 n=min(len(y),int(seconds*FS))
 if n:y[:n]*=cosine(n).reshape((n,)+(1,)*(y.ndim-1))
 n=min(len(y),int(tail*FS))
 if n:y[-n:]*=cosine(n)[::-1].reshape((n,)+(1,)*(y.ndim-1))
 return y
def stereo(y,p=0.,w=.8):
 m=(y[:,0]+y[:,1])*.5;dif=(y[:,0]-y[:,1])*(.5*w)
 return np.stack(((m+dif)*math.sqrt(1-p),(m-dif)*math.sqrt(1+p)),axis=-1)
def put(dest,t,src,g=1):
 i=round(t*FS);a=max(i,0);b=min(len(dest),i+len(src))
 if b>a:dest[a:b]+=src[a-i:b-i]*g
def curve(y,points):
 if y.ndim==2:
  y*=np.interp(np.arange(len(y)),[t*FS for t,m in points],[m for t,m in points]).astype('f')[:,None]
 else:y*=np.interp(np.arange(len(y)),[t*FS for t,m in points],[m for t,m in points]).astype('f')
 return y
def voiced(d):
 ins=d['inst']
 if d['note'] is None:return None
 return d['note']+SHIFT[ins]
SHIFT=dict(violin=12,viola=12,horn=12,cello=12,flute=12,vib=12,pluck=12,pizz=12,short=12,bell=12,piano=0,harp=0)
# sample gain, pan, stereo width, early sound send, breakoff time, prescribed low-pass
SETS={
 'piano':(1.,-.045,.835,.23,.48,14500),
 'harp':(.91,.33,.64,.28,.42,13500),
 'bell':(.487,-.213,.63,.48,.72,9800),
 'cello':(.838,.285,.719,.351,.339,6950),
 'viola':(.685,.091,.623,.377,.282,8800),
 'violin':(.653,-.31,.812,.38,.317,9660),
 'short':(.726,-.184,.82,.29,.12,10200),
 'pizz':(.817,.056,.86,.213,.26,12600),
 'pluck':(.922,.195,.793,.22,.28,10670),
 'flute':(.69,-.061,.691,.412,.178,10500),
 'vib':(.65,-.089,.706,.414,.172,9900),
 'horn':(.718,.24,.64,.431,.251,6470),
 'cymbal':(.449,.369,.72,.458,.7,15800),
 'drum':(1.,.117,.662,.279,.541,8800)}
SUSTAIN={'flute','vib','horn','violin','viola','cello'}
@lru_cache(None)
def bank():
 return json.load(open(ROOT/'checked.json'))
@lru_cache(None)
def candidates(ins):
 return [i for i,a in enumerate(bank())if a['inst']==ins]
@lru_cache(65)
def raw(i):
 d=bank()[i];name=d['inst'];wav,sr=sf.read(d['file'],always_2d=True,dtype='float32')
 if wav.shape[1]==1:wav=np.repeat(wav,2,axis=1)
 start=max(0,round(sr*(d['gain00']-.018)))
 # The onset of a bowed or blown note is part of the sound.
 wav=wav[start:start+round(sr*(7.16 if name in SUSTAIN else 8.6))]
 wav=wav/max(.0001,d['amp'])
 if name in SUSTAIN:
  balance=np.sqrt(np.clip(d['balance'],.475,2.14))
  wav[:,0]/=balance;wav[:,1]*=balance
  energy=rms(wav[int(.22*sr):int(1.5*sr)])
  wav*=np.clip((.521/max(.01,energy))**.66,.656,1.95)
 return wav
def index(ins,n,layer):
 def cost(i):
  d=bank()[i]
  if n is None:return abs(d['layer']-layer)
  pitch=abs(voiced(d)-n)
  return pitch+(.0 if not layer else abs(layer-d['layer'])*2.83)+max(0.,2.1-d['dur'])*.34
 return min(candidates(ins),key=cost)
@lru_cache(205)
def sample(i,n):
 d=bank()[i];ins=d['inst']
 y=raw(i)
 # Real samples retain some of their natural ensemble width. Only the
 # persistent component of the tuning error is taken out.
 cents=d.get('cents',0.)
 cents=min(24.,max(-24.,cents))*(.611 if ins in SUSTAIN else .728)
 if ins in ('piano','harp')and n<40:cents=max(-4.,min(3.,cents))
 steps=(n-voiced(d)-cents/100)if n is not None else 0.
 ratio=FS/(d['sr']*2**(steps/12.))
 if abs(1-ratio)>.00001:
  p=Fraction(float(ratio)).limit_denominator(343)
  y=signal.resample_poly(y,p.numerator,p.denominator,axis=0,window=('kaiser',8.)).astype('f')
 hp=22 if ins in ('piano','cello','drum')else 39 if ins not in ('flute','vib','bell')else 95
 y=filt(y,hp,'high')
 y=filt(y,SETS[ins][-1])
 y=edge(y,.016 if ins in SUSTAIN else .00037,.135)
 # Make a sustained note long enough for a phrase crossing a bar line.
 if ins in SUSTAIN:
  stop=min(len(y),int(max(.5,d['end00']-d['gain00']-.07)*d['sr']*ratio))
  if stop>int(1.45*FS):
   y=y[:stop]
   if len(y)<int(5.12*FS):
    dur=int(.226*FS);st=int(.461*FS)
    seg=y[st:-int(.196*FS)].copy()
    fade=cosine(dur)[:,None]
    if len(seg)>2*dur:
     forward=y[:-int(.196*FS)].copy()
     while len(forward)<int(6.37*FS):
      forward[-dur:]=forward[-dur:]*(1-fade)+seg[:dur]*fade
      forward=np.concatenate((forward,seg[dur:]),axis=0)
     y=edge(forward,0,.19)
 return y
class Ensemble:
 def __init__(self,seconds=180.,seed=933):
  self.seconds=seconds;self.seed=seed;self.r=random.Random(seed)
  self.dry=np.zeros((round(seconds*FS),2),'f')
  self.fx=np.zeros_like(self.dry);self.ledger=[]
 def play(self,ins,n,t,duration,v=.5,pan=None,layer=0,turn=0.,release=None,swell=0.,soft=0.,wet=1.):
  if isinstance(n,str):n=midi(n)
  if n is not None:n=int(n)
  if t>self.seconds or v<=0:return
  ii=index(ins,n,layer);d=bank()[ii]
  gain,p0,width,send,tail,_=SETS[ins]
  if release is not None:tail=release
  # Lead in the section without losing the start of the bow stroke.
  early=min(.108,max(.018,d['peak00']*.252)) if ins in SUSTAIN else min(.019,d['gain00'])
  if ins=='drum':early=.009
  maxsec=duration+tail+early
  y=sample(ii,n)[:max(1,round(maxsec*FS))].copy()
  if ins in SUSTAIN:
   attack=min(.227,duration*.314,max(.059,turn))
   edge(y,attack,min(tail,duration*.54))
   if swell:curve(y,[(0.,1.-.44*swell),(.56*duration,1.+.15*swell),(duration,1.-.32*swell)])
  else:
   edge(y,0,min(tail,duration*.64+.248))
  if soft>0:
   cut=3840 if ins=='piano' else 5170
   y=(1.-soft)*y+soft*filt(y,cut)
  pp=p0 if pan is None else pan
  if ins=='piano':pp+=min(.16,max(-.132,(n-62)*.0053))
  if ins in ('violin','harp','viola','piano','flute','vib') and n is not None:
   gain*=10**(-max(0,n-70)*.012)
  y=stereo(y,pp,width)
  level=.0683*gain*v
  put(self.dry,t-early,y,level)
  put(self.fx,t-early,y,level*send*wet)
  self.ledger.append((round(t,4),ins,n,round(duration,3),round(v,4),ii))
 def add(self,t,y,g=.1,send=.15):
  put(self.dry,t,y,g);put(self.fx,t,y,g*send)
 def finish(self,rt=2.65,amount=.745):
  wet=room(self.fx,rt,min(self.seed,40101))
  return self.dry+wet*amount
def room(send,decay=2.63,seed=37):
 rng=np.random.default_rng(seed)
 n=int(FS*(decay*1.22));t=np.arange(n)/FS
 def ir():
  # Sparse early reflections, then a different left/right response
  # for each of three frequency ranges.
  a=rng.standard_normal(n,dtype='f')
  top=filt(a,6330,'high');low=filt(a,520)
  mid=a-top-low
  y=(low*np.exp(-6.908*t/(decay*1.118))+mid*np.exp(-6.908*t/decay)+top*np.exp(-6.908*t/(decay*.427)))*np.clip((t-.016)/.081,0,1)
  y=filt(y,9150);y=filt(y,94,'high')
  y*=1.19/np.linalg.norm(y)
  for j,(at,g)in enumerate([(24,.228),(32,.255),(43,-.205),(58,.19),(68,-.17),(93,.144),(110,.122),(153,-.109)]):y[round((at+rng.uniform(-2.83,2.83))*FS*.001)]+=g
  return y
 wet=np.empty_like(send)
 for j in range(2):
  mono=.754*send[:,j]+.379*send[:,1-j]
  wet[:,j]=signal.oaconvolve(mono,ir())[:len(send)]
 return wet

