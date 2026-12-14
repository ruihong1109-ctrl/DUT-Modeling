"""Original score for the three-minute exhibition. Lingshui · 60 bars."""
from scorelib import *
from scoreplan import *
from scipy.ndimage import maximum_filter1d,uniform_filter1d
def music():
 e=Ensemble(180.0,2026442);rng=e.r;start=time.time()
 def play(b,t,i,n,d,v,*,gate=.0,shift=.0,ly=0,pan=None,soft=.0,send=1.,turn=.0,swell=.0,release=None):
  when=b*3+t*.75+shift
  change=(1. if b not in (0,59) else .86)
  # Absolute phrase strengths are voiced in scoreplan, with smaller
  # within-beat changes for the individual desks.
  vel=v*PERIODS[b][1]*rng.uniform(.952,1.038)*change
  e.play(i,n,when,max(.034,d*.75-gate),vel,pan=pan,layer=ly,soft=soft,wet=send,turn=turn,swell=swell,release=release)
 for b,(ch,level,phrase,lead) in enumerate(PERIODS):
  n=b+1
  a,pad=NOTES[ch]
  active=n in range(23,33)or n in range(45,51)or n in [54,55,56]
  soft=n in [1,2,3,4,7,17,18,33,34,35,36,41,42,52,53,58,59,60]
  entrance=.224 if n==1 else .0
  # One sustaining pedal per sonority. Rotate the voicing over the
  # register rather than repeating a four-note ostinato under the film.
  if n in (1,2,17,33,35,52,59,60):fig=[(0,0),(1,2),(2.5,4)]
  elif n in (7,14,15,20,32,34,38,39,50,51,57,58):fig=[(0,0),(.5,1),(1,2),(1.5,4),(2.5,3),(3,2),(3.5,1)]
  elif n in (41,42,43,44):fig=[(0,0),(1,3),(1.5,4),(2,2),(3.5,4)]
  elif active:
   fig=([(0,0),(.5,1),(1,2),(1.5,3),(2,4),(2.5,3),(3,2),(3.5,1)]if n%2==0 else
        [(0,0),(.5,2),(1,3),(1.5,5),(2,4),(2.5,2),(3,3),(3.5,4)])
  elif n%3==0:fig=[(0,0),(.5,1),(1,2),(1.5,3),(2.5,4),(3.5,3)]
  elif n%3==1:fig=[(0,0),(1,1),(1.5,2),(2,4),(3,3)]
  else:fig=[(0,0),(.5,1),(1,3),(2.5,4),(3.,2)]
  if n==60:fig=[(.0,0),(.089,1),(.18,2),(.28,4)]
  for off,which in fig:
   offset=entrance if off==0 else rng.uniform(-.012,.011)
   dyn=.676 if which==0 else .375 if off%1==0 else .294
   if n>=59:dyn*=.73
   if n in (1,33,41,52):dyn*=.784
   if n in range(23,29)and off%.5==0 and which>0:dyn*=.752
   play(b,off,'piano',a[which],max(.72,3.864-off),dyn,shift=offset,ly=2,soft=.677 if soft else .396,release=.436,send=.93)
  if n in (2,3,7,9,14,16,17,21,28,29,31,34,38,42,46,47,50,52,55,56,58,59):
   pp=(1,2,4,5,6)if n%2 else (2,3,5,4,3)
   for k,j in enumerate(pp):
    play(b,1.49+k*.5,'harp',a[j]+(12 if j<=3 else 0),1.39,.23 if not soft else .196,shift=rng.uniform(-.006,.014),soft=.46,pan=.29,send=1.38)
  # Long bows pass between parts, held inner notes connect successive harmonies.
  if n not in (1,2,33,34,41,52,53,60):
   for j,inst in enumerate(['cello','viola','violin']):
    if j>0 and n in (3,7,17,18,35,36,42,43):continue
    if j==2 and (lead=='v'or n in [8,9,15,20,24,25,26,40,44,57,59]):continue
    vel=[.583,.358,.305][j]*(1.26 if active else .758 if soft else 1.)
    play(b,.0,inst,pad[j],3.978,vel,shift=rng.uniform(-.045,.019),turn=.117 if active else .217,ly=1,send=1.29,swell=.577,release=.412)
  # SOLO
  for ix,(off,pitch,length)in enumerate(melody(b)):
   instrument=dict(p='piano',h='harp',f='flute',v='violin')[lead]
   dyn=(1.04 if ix==0 else .96)*(.874 if length<1 else 1.0)
   if n in (2,4,6,14,18,32,38,51,56,58)and off>=2.99:dyn*=.763
   if lead in ('p','h'):
    layer=3 if lead=='p'and(n in (23,24,29,31,47,53,54,55,57)or(n==27 and ix==0)) else 2
    play(b,off,instrument,pitch,min(4.23-off,length+.81),dyn*(.828 if lead=='h'else 1.),ly=layer,shift=rng.uniform(.004,.022),soft=.539 if soft else .273,send=1.21,release=.493)
   elif lead=='f':
    instr='vib' if length>=1.5 and n not in (15,37) else 'flute'
    play(b,off,instr,pitch,length,.664*dyn,shift=-.031,gate=.047,turn=.094,swell=.312,send=1.,release=.152)
    if length>=1.5:play(b,off,'piano',pitch-12,length,.333,shift=.019,ly=2,soft=.525)
   else:
    play(b,off,'violin',pitch,length,dyn*.893,ly=2,shift=-.065,turn=.073,send=1.13,swell=.18,release=.195)
    play(b,off,'piano',pitch,length+.266,.619*dyn,ly=3 if active else 2,shift=.006,soft=.343)

  if n in [4,5,6,9,10,11,12,15,16,19,20,21,22,37,38,39,40]:
   # A quiet answer offset by one and a half beats.
   for ix,off in enumerate((1.52,2.52,3.485)):
    pitch=a[[4,5,3][ix]]+(12 if ix!=2 else 24)
    play(b,off,'harp',pitch,.96,.165 if lead!='f'else .127,pan=.247,soft=.57,send=1.5)
  if active or 41<=n<=44:
   for off,j in [(0.,0),(1.5,1),(2.51,2),(3.51,1)]:
    k=a[j] if a[j]>=38 else a[j]+12
    play(b,off,'pluck',k,.725,.327 if active else .266,shift=rng.uniform(-.009,.021),send=.85)
   for off,j in ([(.5,3),(1.,4),(2.5,3),(3.,2)]if n%2 else [(.5,4),(1.5,3),(2.,2),(3.51,3)]):
    play(b,off,'short' if active and n not in [31,32,50,54]else 'pizz',a[j]+(12 if a[j]<59 else 0),.52,.151 if active else .267,shift=rng.uniform(-.031,.001),soft=.735)
  if n in (13,14,15,16,21,22,26,27,28,29,30,31,32,45,46,47,48,49,50,54,55,56,57,58,59):
   play(b,.0,'horn',a[3],3.717,.31 if active else .2,turn=.224,swell=.647,soft=.77,shift=.035,send=1.18,release=.494)
  if n in (6,12,23,25,27,28,29,31,46,47,49,54,55,56,59):
   play(b,0,'drum',None,1.9,.842 if active else .35,ly=3 if n in(29,47,55)else 2,send=1.16)
   if n in (23,25,27,28,46,47,54,55):play(b,2.5,'drum',None,1.03,.333,ly=2)
  if n in (1,3,11,17,19,29,33,37,46,51,55,59):
   top=a[-1]
   pitch=top+(24 if top<68 else 12)
   play(b,1 if n==1 else 0.,'bell',pitch,2.36,.142 if soft else .17,pan=-.23,shift=.049,send=1.43,soft=.74)
  if n in (3,16,23,29,37,46,53,55,59):
   # A bowed wash leading to a downbeat, its tail kept behind the acoustic instruments.
   i=candidates('cymbal')[1];w=sample(i,None)[:round(2.77*FS)]
   swell=filt(w[::-1].copy(),6260)
   edge(swell,.248,.023)
   e.add(3*b-len(w)/FS-.011,swell,.00421 if active else .00241,.48)
   play(b,.0,'cymbal',None,2.519,.112 if active else .061,soft=.626,release=1.1)
  if n%12==0:print('Bar',n,'after',round(time.time()-start,2),'s',flush=True)
 arr=e.finish(2.83,.916)
 edge(arr,.266,1.664)
 curve(arr,[(0.,.94),(24.,.884),(45.,.952),(66.,.845),(84.,.851),(93.,.887),(100.,1.),(112.,.916),(121.,1.),(136.,.885),(150.,.887),(155.,.901),(165.,.788),(171.,.819),(178.3,.635),(180.,.0)])
 print('EVENTS',len(e.ledger),'PEAK',peak(arr),'RMS',rms(arr),'TIME',round(time.time()-start,3),flush=True)
 (BASE/'events.json').write_text(json.dumps(e.ledger))
 sf.write(str(BASE/'music_raw.wav'),arr,FS,subtype='FLOAT')
 return arr
if __name__=='__main__':music()
