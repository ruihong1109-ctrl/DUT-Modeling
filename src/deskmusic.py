"""From an Empty Scene. Thirty-six small piano, harp and string miniatures.
Each part uses its actual editorial duration. Shared material from the display score
is revoiced and placed in new metres; there are no repeated loops of rendered audio.
"""
from scorelib import *
from scoreplan import NOTES
from workbook import parts,BODY
from soundtrack import eq,compress
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
from pathlib import Path
DIR=BASE/'desk';DIR.mkdir(exist_ok=True)
# Tempo, transposition, metre in eighths, attack pattern, voices and harmonic arc.
#  p piano, h harp, a viola, c cello, s first violin, m woodwind, t high bell,
#  v breathy wind, b pizzicato. D is home. A half-cadence leads to the next scene.
ARC=[
 (67,0,8,0,'phact','Ds G7 D A3 B Fa G9 A9 D6 G7 D'),
 (58,0,6,1,'pc','D6 A3 G7 D'),
 (69,0,8,2,'pbh','D A3 B Fa G7 Df E A9 Ds D6 G D'),
 (63,0,8,3,'pacms','D G9 Df G7 E9 A B F G7 Df Gb A9 Ds D G7 A3 D'),
 (59,-2,6,4,'phacs','D6 A3 G7 B9 A9 G Df E9 A D6 Df G E9 F B G7 Df E A D'),
 (76,-2,6,2,'hpt','Ds G7 E A9 D'),
 (61,0,6,5,'hmcp','Ds G7 D6 B A9 G9 E Df G A D'),
 (69,0,8,3,'pcab','D B G A3 B F G Df E A Ds'),
 (60,0,8,6,'phasc','D6 G7 D A3 B Fa G Df E9 A9 B D6 G Gs A D'),
 (68,0,8,7,'pbha','D G9 B A3 G7 D A9 B F G Df E9 A D Df G9 A3 D6'),
 (71,0,6,1,'hmca','D G7 B A3 E9 G9 D G7 Gb A D'),
 (76,2,8,2,'pbchm','Ds A3 B G Df E9 G7 A B F G D6 Gb D A9 G7 E A D'),
 (58,2,8,3,'pac','D6 E A3 B G Df G7 E A Df Gb G9 B Fa G7 A D6'),
 (64,2,6,0,'htpc','Ds E9 Df E9 A B A3 G9 Df G9 E9 A3 G7 A D'),
 (61,2,6,4,'pavc','Ds B A3 G E9 Df E A9 F B G Df G9 A D'),
 (64,0,8,1,'pbhc','D G7 A3 D Gb Df E A9 D6 G7 A D'),
 (72,0,8,7,'pachm','D B Df G7 E9 A3 B G E9 A D Gb G7 A9 D'),
 (60,0,6,5,'hcaps','Ds A3 E9 G7 B BmA G Df E9 A9 B Fa G A D6'),
 (66,0,6,0,'htpc','D6 G9 D6 E9 B A3 D G7 A D'),
 (68,0,8,6,'phac','Ds G Df G9 A B Fa G7 Df G9 E9 A9 D'),
 (54,-3,6,3,'pca','Ds BmA E9 G9 Df G7 A D6'),
 (64,-3,6,2,'hbpv','D A3 G Df E9 A D6 A9 B G A9 D'),
 (57,-3,8,5,'pacs','Ds G7 B A3 G7 A D'),
 (71,-3,8,1,'phabc','D6 G7 A B F G Df E9 A D'),
 (58,0,6,4,'phcam','D A3 E9 Df G E A B Fa G D A3 D6 G7 E9 A9 D'),
 (68,0,8,3,'pbca','Ds G7 A3 B G Df E9 A9 D'),
 (64,0,8,7,'phmc','D B G A3 B Fa G9 E A D'),
 (69,0,8,6,'pabc','D6 B A3 G7 B A3 E9 G9 A9 D'),
 (55,0,8,1,'pas','Ds A3 B Fa G7 A9 D'),
 (62,3,6,0,'phca','Ds G9 B A3 D6 G F B E9 A G Df E9 A3 D'),
 (60,3,6,3,'pcahs','D E9 B A3 G7 Df E9 A3 B9 F G7 Df E9 A9 D6'),
 (70,3,8,5,'phbt','Ds A3 B G7 E Df G9 A D'),
 (62,0,6,4,'phcas','D6 G7 Df B E9 A9 D6 G A3 B G A9 D'),
 (56,0,8,3,'phc','D E9 Df G7 Df E9 A D'),
 (63,0,8,0,'hpas','Ds G9 D A9 G7 D'),
 (68,0,8,2,'phcsta','D A3 G7 A9 B F G9 E Df Gb G7 A D6 A9 G7 D'),
]
# The melody and the answering line are in indices of open piano voicings.
# 0-6 original notes; 7-10 are index 3-6 taken up one octave.
CELLS={
 8:[
 [(1,5,1),(2,7,2),(4,8,1),(5,9,3)],
 [(0,7,3),(3,6,1),(4,5,2),(6,4,2)],
 [(0,4,2),(2,6,1),(3,7,1),(4,6,2),(7,5,1)],
 [(0,6,4),(4,5,1),(5,4,1),(6,3,2)],
 [(2,5,1),(3,6,3),(6,7,2)],
 [(0,8,4),(5,7,2.75)],
 [(0,4,3),(3,6,2),(5,5,1),(6,4,2)],
 [(0,5,1),(1.5,6,1),(3,4,1),(4,3,4)],
 [(1,7,2),(3,8,1),(4,7,1),(5,6,3)],
 [(0,5,6.7)],[(0,6,2),(2,4,1),(3,5,4)],[(0,7,2),(2,5,1),(4,4,3.)]],
 6:[
 [(0,6,3),(3,7,1),(4,8,2)],
 [(1,7,1),(2,6,1),(3,5,3)],
 [(0,4,1),(1,5,1),(2,6,1),(3,5,2.65)],
 [(0,5,5.8)],[(0,6,3),(4,5,2)],[(0,7,2),(2,8,1),(3,9,3)],
 [(0,8,1),(1,7,2),(3,6,1),(4,5,2)],
 [(2,4,2),(4,6,2)],[(0,7,1),(1,6,1),(2,7,1),(4,5,2)],
 [(1,5,1),(2,6,2),(4,4,2)],[(0,7,4.5)],[(0,6,2),(2,4,1),(3,3,3)]]
}
SEQS=[[0,1,4,3,5,8,10,9],[7,2,6,4,7,3,8,11],[2,4,0,1,5,6,8,11],[9,7,6,3,0,4,8,1],[7,3,8,1,4,0,9,11],[1,5,8,9,0,10,2,11],[9,7,4,3,10,6,5,1],[2,8,10,1,0,6,7,9]]
def score(i,length):
 secs=length/30.
 tempo,transpose,size,style,voice,harmony=ARC[i]
 last=i==35
 tail=3.37
 ens=Ensemble(secs+tail,2545+i*139)
 rng=ens.r
 keys=harmony.split()
 nbars=max(4,round((secs-(2.4 if last else .236))*tempo/(size*30.)))
 eighth=(secs-(2.4 if last else .236))/nbars/size
 tm=.303;ga=tm
 durations=1.-.031*np.cos((np.arange(nbars)+rng.random())*1.487)
 durations[-1]+=min(.132,nbars*.0089)
 durations*=nbars/durations.sum()
 state=0
 for bar in range(nbars):
  d=eighth*durations[bar];span=size*d
  index=bar%(len(keys)-1)
  h=keys[index]
  if bar==nbars-1:h='D6'if i in (4,11,18,21,26,29)else 'D'
  elif bar==nbars-2:h='G9' if i%4==0 else 'A9'
  elif bar==nbars-3 and nbars>7:h='E9' if i%5 in(1,3)else 'G7'
  elif bar>=len(keys)-1 and bar%3==1:h={'D':'D6','B':'B9','G7':'G9','A':'A9','E9':'E'}.get(h,h)
  base,chor=NOTES[h];a=[z+transpose for z in base+list(map(lambda z:z+12,base[3:]))];b=[z+transpose for z in chor]
  # The principal key stays in a warm central register.
  def m(k):
   if k<0:return b[-k-1]
   n=a[k];return n
  phase=bar/(nbars-1)
  wave=.883+.135*math.sin(math.pi*phase)**.72+.082*math.sin((bar/5+i/4.)*2.*math.pi)
  if bar==nbars-1:wave=.823 if not last else .704
  def play(instrument,p,at,beats,amp,shape=0.,pan=None):
   event=m(p)
   when=tm+at*d+rng.uniform(-.014,.014)*(.74 if at==0 else 1.)
   event+=12 if event<37 and instrument not in ('piano','cello','pluck')else 0
   if instrument in ('vib','flute')and event<63:event+=12
   if instrument in ('piano','harp','bell'):rl=.916 if p>=3 else 1.11
   elif instrument in ('pizz','pluck'):rl=.343
   else:rl=.46
   if instrument=='piano' and event<=47:amp*=.727+.245*max(0,event-35)/12.
   if instrument=='bell':amp*=.734
   if instrument=='cello':amp*=.908
   ens.play(instrument,event,when,d*beats,amp*rng.uniform(.924,1.077)*wave,pan=pan,
            layer=2 if instrument=='piano'else 1,turn=.181,release=rl,swell=shape,soft=.642 if instrument=='piano'else .37,wet=1.32)
  # A breath between phrases, and one final open chord.
  if bar==nbars-1:
   play('piano',0,0,size*.954,.475)
   for n,k in enumerate([1,3,5,6]):play('harp'if n%2 and 'h'in voice else 'piano',k,.06+n*.219,(size-1)*.909,.289+n*.042)
   if last or i==0:play('piano',8,.91,size*.822,.453)
   if last:play('bell',9,1.37,size, .085)
   tm+=span
   continue
  pluck='b'in voice and (bar%4 in [1,2]or style==7)and phase<.94
  play('pluck'if pluck else 'piano',-1 if pluck else 0,0,1.92 if pluck else size*.742,.425 if pluck else .446)
  if (bar+style)%4!=2:play('piano',2 if h in ('A3','BmA','Fa','Df','Da')else 1,.121 if (bar+style)%3==2 else 1.02,size*.444,.257)
  # Four accompanying patterns move in and out behind the principal tune.
  if bar%6!=5:
   ins='harp' if 'h'in voice and (bar+style)%5!=4 else 'piano'
   notes=[[(.07,2),(2,3),(size-2,2)],[(2,3),(size/2,2),(size-1,4)],[(1,2),(2,3),(3,4),(size-2,3),(size-1,2)],[(.211,3),(size/2,4)]][(style+bar//4)%4]
   for j,(o,p)in enumerate(notes):
    if size==6 and j>2 and o<4:continue
    play(ins,p,o,1.87,.196 if j else .244,pan=.28 if ins=='harp' else -.178)
  if 'c'in voice and (bar+(i%5))%6 in (0,1,2,3)and bar!=0:play('cello',-1,.041,size-.195,.199,.91)
  if 'a'in voice and ((bar//3)%2==1 or bar in (nbars-3,nbars-2)):play('viola',-2,.165,size-.39,.182,.87)
  if 's'in voice and .32<phase<.866 and (bar%7 in [0,1,2,5,6]):play('violin',-3,.026,size-.3,.149,.82)
  if pluck and (style!=3 or size==6):play('pizz',-2,size*.5,.78,.238,pan=-.286)
  # Melodic cells written in phrase pairs, with varied answers.
  j=bar%8;p=bar//8;motif=SEQS[style][j]
  if p%3==1 and j in (2,4,6):motif=SEQS[(style+3)%8][j]
  if p%3==2 and j in (1,3,5):motif=SEQS[(style+2)%8][j]
  if bar==nbars-2:motif=1
  hand='piano' if style not in (0,5)or 'h'not in voice or bar%4<2 else 'harp'
  if bar%8 in (4,5,6)and ('m'in voice or 'v'in voice)and .13<=phase<=.9:hand='flute' if 'm'in voice else 'vib'
  elif 'h'in voice and ((p%2==1 and j<4)or (style==2 and j in (3,7))):hand='harp'
  if j!=7 or p%2==0:
   for u,k,dur in CELLS[size][motif]:
    level={'piano':.57,'harp':.565,'vib':.357,'flute':.349}[hand]
    play(hand,k,u,dur*(.97 if hand in ('vib','flute')else 1.144),level*(1. if dur>=2 else .783),.35)
  if 't'in voice and bar%6==2:play('bell',9,size/2,3.,.108)
  if bar%8==7 and 'h'in voice:
   for v,rk in enumerate([4,5,6]):play('harp',rk,size-2.5+v*.59,2,.291)
  tm+=span
 x=ens.finish(3.46,.896)
 x=filt(x,34,'high');x=eq(x,203.,.81,-1.42);x=eq(x,2796.,.91,-.712)
 x=eq(x,7732.,.835,-.962)
 # Preserve phrase dynamics, matching the average level between movements.
 x=edge(x,.054,2.55 if not last else 1.12)
 target=-25.45+([.3,.048,-.278,-.668,.01,.49,-.094][i%7])+(1.2 if i in (0,35)else 0.)
 ratio=db(target)/max(rms(x[:length*1600]),1.e-5)
 x=compress(x*ratio,-4.675)
 assert np.isfinite(x).all()
 return x,ens.ledger
def layout():
 yield 0,1170,'工作台'
 for i,c,e,a,b,t in parts():yield i,b-a,t
 yield 35,1727,'回看与修订'
def cue(i,n,title,force=False):
 f=DIR/f'cue{i:02d}.wav';j=f.with_suffix('.json')
 if not force and f.exists()and j.exists()and sf.info(f).frames>1600*n:return
 t=time.time();y,ledger=score(i,n)
 sf.write(f,y,FS,subtype='FLOAT')
 meta=dict(id=i,name=title,frames=n,samples=len(y),program=ARC[i],peak=peak(y),rms=rms(y),notes=ledger)
 j.write_text(json.dumps(meta,ensure_ascii=False))
 print('CUE',i,title,len(ledger),'notes',n,len(y),round(peak(y),4),round(rms(y),4),round(time.time()-t,2),'seconds',flush=True)
def combine():
 tmp=BASE/'desk_mix.part.wav'
 previous=None;n=0;events=0
 with sf.SoundFile(tmp,'w',samplerate=FS,channels=2,subtype='PCM_24')as out:
  for i,count,title in layout():
   f=DIR/f'cue{i:02}.wav';doc=json.load(open(f.with_suffix('.json')))
   assert doc['frames']==count
   y,fs=sf.read(f,dtype='float32')
   events+=len(doc['notes'])
   assert len(y)==doc['samples'] and fs==FS
   if previous is not None:y[:len(previous)]+=previous
   previous=y[count*1600:].copy()
   block=y[:count*1600]
   if i==35:edge(block,0,2.74)
   assert peak(block)<.9
   out.write(block)
   n+=len(block)
 assert n==108000000 and sf.info(tmp).frames==n
 tmp.replace(BASE/'desk_mix.wav')
 print('SOUNDTRACK',n,events,n/FS,'seconds',flush=True)
if __name__=='__main__':
 ids=sys.argv[1:]
 if ids==['join']:combine()
 else:
  assert len(ARC)==len(list(layout()))
  for i,n,label in layout():
   if ids and str(i)not in ids:continue
   cue(i,n,label,bool(os.getenv('FORCE')))
  if not ids:combine()

