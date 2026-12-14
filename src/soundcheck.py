"""Check each real sample for its sounding octave, gain, onset and channel balance."""
from pathlib import Path
import json,sys,os,collections,math
import numpy as np, soundfile as sf
from scipy.signal import find_peaks
from scipy.ndimage import uniform_filter1d
from samplerfetch import ROOT
def measure(d):
 f=Path(d['file'])
 y,s=sf.read(f,dtype='float32',always_2d=True)
 assert np.all(np.isfinite(y))
 a=abs(y).mean(axis=1)
 block=max(1,len(a)//(s//100));w=s//100
 env=np.sqrt((a[:block*w].reshape(-1,w)**2).mean(axis=1))
 amps=uniform_filter1d(env,10)
 onset=int(np.argmax(env>amps.max()*.047))
 end=int(len(env)-np.argmax(env[::-1]>amps.max()*.058))
 peak=int(amps.argmax())
 stats=dict(sr=s,dur=round(len(y)/s,5),rms=round(float(np.mean(amps**2)**.5),6),amp=float(amps.max()),peak=float(np.max(abs(y))),gain00=onset/100,peak00=peak/100,end00=end/100,balance=round(float(np.std(y[:,0])/max(.00001,np.std(y[:,-1]))),4))
 if d['note'] is not None:
  center=.591 if d['inst'] in ('cello','viola','violin','flute','vib','horn') else .246
  off=int(max(0,min(len(y)/s-1.92,onset/100+center-.37))*s)
  sig=y[off:off+round(1.91*s)].mean(axis=1)
  nfft=2**18
  fft=abs(np.fft.rfft(sig*np.hanning(len(sig)),n=nfft))
  peakid=find_peaks(fft,distance=23)[0]
  ordered=peakid[np.argsort(-fft[peakid])][:35]
  top=ordered[:8]*s/nfft
  base=440.*2**((d['note']-69)/12)
  vv=[]
  for octv in [-12,0,12,24]:
   nominal=base*2**(octv/12)
   freqs=nominal*np.arange(1,9)
   idx=[None]*8;score=.0
   for k,freq in enumerate(freqs):
    options=ordered[np.abs(ordered*s/nfft-freq)<max(freq*.026,1.19)]
    if options.size:
     px=options[0];idx[k]=px*s/nfft
     score+=fft[px]/fft.max()/(1+k)**.751
   detunes=[1200*np.log2(v/freqs[k])for k,v in enumerate(idx)if v and k<4]
   vv.append((round(float(score),4),octv,float(np.median(detunes))if detunes else 0.))
  q,octv,cents=max(vv)
  stats.update(shift=octv,cents=round(cents,1),confidence=q,hz=[round(float(x),2)for x in top[:4]])
 return stats
def run():
 rows=json.load(open(ROOT/'voices.json'))
 idx=[]
 for d in rows:
  if not Path(d['file']).is_file():continue
  d.update(measure(d));idx.append(d)
 (ROOT/'checked.json').write_text(json.dumps(idx,indent=1))
 print('inspected',len(idx))
 for nm in dict.fromkeys(x['inst']for x in idx):
  rr=sorted([x for x in idx if x['inst']==nm],key=lambda d:d['note']or 0)
  print(nm,len(rr),collections.Counter(d.get('shift')for d in rr),'attack',round(float(np.median([d['gain00']for d in rr])),3),'peak',round(float(np.median([d['peak00']for d in rr])),3),'range',rr[0]['note'],rr[-1]['note'],'cents',round(float(np.median([d.get('cents',0)for d in rr])),1),'duration',min(d['dur']for d in rr),max(d['dur']for d in rr))
if __name__=='__main__':run()
