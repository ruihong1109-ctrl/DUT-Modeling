"""Prepare and preview a sequence from the Blender event stream, without restarting Blender."""
from pathlib import Path
import os,sys,json,struct,math,time,collections,subprocess
import numpy as np
from math import *
from takes import allocate,readlog,ease0
def flag(season):
 return {'spring':0x100,'summer':0x200,'autumn':0x400}[season]
def visibility(o):
 tag=o.get('tag','')
 if tag:
  result=flag(tag[1:])
  return result if tag[0]=='+' else 0x700-result
 return 0x700 if not o.get('hidden') else 0
def stock(folder):
 blocks=readlog(folder/'meshes.jsonl')
 objects=readlog(folder/'objects.jsonl')
 rows=readlog(folder/'record.jsonl')
 for o in objects:
  if 'replace'in o:objects[o['replace']]['last']=o['step']
 return blocks,objects,rows
def trajectory(e,t,sec,width,height):
 # Same path as Record.take, evaluated per output frame. The panel is
 # slightly taller relative to its width than Blender's original preview.
 d=e['port']
 if 'poses'in d:
  f=min(.99999999,max(0,t))*32;i=int(f)
  p=np.asarray(d['poses'][i])*(1.-f+i)+np.asarray(d['poses'][i+1])*(f-i)
  return p[:3],p[3:6],p[6],.071
 travel=copysign(min(abs(d['turn']),10.6*sec),d['turn'])
 a=radians(d['az']+travel*(t-.5));b=radians(d['el']-min(5,1.179*sec)*sin(pi*(t-.25)))
 dist=d['width']*(1+min(d['zoom'],sec*.073)*(.5-t))*1.65
 v=np.array((cos(a)*cos(b),sin(a)*cos(b),sin(b)))
 c=np.array(d['center'])
 return c+v*dist,c,55.271,max(.003,dist*.062)
# Review angles selected from the first pass of the event playback. All
# coordinates below are the recorded scene's coordinates, in metres.
PICKS={
 37:((195.843,-420.968,4.88),65.1,51,37,-36,.246),
 39:((232.39,-458.9,5.48),121.94,59,-124,35,.231),
 57:((427.5,111.4,19.33),83,24,196,-42,.323),
 64:((434.,110.4,24.44),66.4,8,165,26,.15),
 102:((-664.34,237.47,41.23),113,11,-32,34,.236),
 103:((-668.78,238.48,41.4),56,3,1,-27,.159),
 111:((-612.355,225.65,30.482),11.8,10,-7.87,34,.158),
 125:((-735.938,306.078,31.627),74.56,47,-170,37,.186),
 126:((-720.878,316.153,29.372),82.,59,28,36,.219),
 140:((-550.545,418.777,34.949),21.69,21,-119,43,.129),
 146:((-775.925,256.83,25.963),146.381,26,163,28,.145),
 176:((-229.92,71.5,23.9),32,21,-87,22,.182),
 221:((-66.74,485.325,15.221),29.983,9,82,38.67,.194),
 232:((315.18,542.6,25.37),67.6,49,-157,31,.191),
}
def step_pose(e,u,dur,w,h):
 ch=e['ch'];t=ease0(u)
 if ch in PICKS:
  center,width,el,az,turn,zoom=PICKS[ch]
  e=dict(e,port=dict(center=center,width=width,el=el,az=az,turn=turn,zoom=zoom))
 if ch==30:t=.273+.727*t
 a,b,l,clip=trajectory(e,t,dur,w,h)
 if ch==33:
  l*=.817
  b[2]+=.007*min(1.,t*2.)
  clip=.017
 if ch==39:
  # At the end, turn the view from the west car park to the pool steps.
  phase=max(0.,min(1.,(t-.175)/.723))
  phase=phase*phase*(3.-2.*phase)
  off=np.array((-3.1+18.5*phase,21.-64.*phase,-1.54*phase))
  a+=off;b+=off;l*=1.0+.179*t
 if ch==76:
  a=np.array((43.549-2.681*t,299.255-2.2*t,20.918-1.092*t))
  b=np.array((45.517-.613*t,284.829+1.987*t,14.772+.32*t))
  l=23.762+2.671*t;clip=.048
 if ch==140:
  a=b+(a-b)*.739;l*=.739;clip=.059
 if ch==142:
  a=np.array((-545.602+12.85*t,404.799+12.51*t,50.624+2.239*t))
  b=np.array((-567.28+13.857*t,443.475-15.37*t,32.738+.2*t))
  l=33.884-10.956*t;clip=.381
 if ch==107:
  def local(x,y,z):
   a=radians(77.1)
   return np.array((-690.7+x*cos(a)-y*sin(a),243.5+x*sin(a)+y*cos(a),27.4+z))
  a=local(38.9+2.12*t,-15.99+1.26*t,6.806+.22*t)
  b=local(40.74+1.17*t,-4.396,6.12)
  l=23.76+2.1*t
 if ch==114:
  u=max(0.,min(1.,(t-.012)/.539));b[2]=27.225+.1531*(u*u*(3.-2.*u))
  l*=.901+.082*t;clip=.022
 if ch==226:
  from stillpoints import point
  a=np.array(point(6.36-6.55*t,-28.625+4.028*t,6.269-4.686*t))
  b=np.array(point(.59-.558*t,1.119-1.051*t,3.026+.348*t))
  l=31.64+2.2*t;clip=.078
 if ch==165:
  a=np.array((-92.63-1.568*t,97.453-1.251*t,6.641+2.264*t))
  b=np.array((-93.62,102.23,6.147))
  l=43.55-7.17*t;clip=.04
 if ch==166:
  a=np.array((-99.416+1.317*t,69.85-3.631*t,7.543+2.51*t))
  b=np.array((-99.91-2.79*sin(t*pi*.536),75.299+.34*t,6.274-.26*t))
  l=46.42-7.76*t;clip=.081
 if ch==196:b[2]-=.47
 if ch==201:
  a=np.array((27.597-.58*t,35.27+12*t,10.772+1.26*t))
  b=np.array((26.28,65.3+9*t,13.65-.84*t))
  l=17.35+3.51*t;clip=.073
 mode=flag('summer')
 if '银杏' in e['chapter'] or '十一月' in e['chapter']:mode=flag('autumn')
 if '玉兰' in e['chapter'] or '春' in e['chapter'] or ch==51:mode=flag('spring')
 if e['inside'] or ch==201:mode|=3
 if ch in (29,30,65,66,67,69,72,77,80,106,107,108,131,132,196,201,202):mode|=8
 if os.getenv('NOSHADOW'):mode|=1
 return a,b,l,mode,clip
def frames(data,w,h,idx=None,rate=1.):
 grouped=collections.defaultdict(list);count=0
 for e in data:grouped[e['ch']].append(e)
 frames=[]
 for ch,group in grouped.items():
  steps=allocate(group,30,rate)
  for e,entry in zip(group,steps):
   chapter,action,start,n,nf,dur=entry
   if idx and e['step'] not in idx:continue
   for f in (range(n) if not idx else [int(n*.635)]):
    p,q,l,mode,near=step_pose(e,(start+f+.5)/nf,dur,w,h)
    phase=(f+.5)/n
    boost=0. if e['step']==1 else .885*(1-sin(.5*pi*min(1.,phase*1.068)))
    grid=10.**floor(log10(max(.0001,float(math.dist(p,q))))-.789)
    frames.append((e['step'],ch,mode,start+f,*p,*q,l,boost,near,grid))
 return frames
def fixed_frames(rows,steps,center,width,el,az):
 """One exterior camera for a whole build, regardless of chapter or recorded port.

 width is the horizontal field of view in metres at center. Keep the light,
 season, near plane and grid fixed too. No per-action flash during fast cuts.
 """
 focal=55.271
 dist=width*focal/36.
 a,b=radians(az),radians(el)
 eye=np.asarray(center)+dist*np.array((cos(a)*cos(b),sin(a)*cos(b),sin(b)))
 grid=10.**floor(log10(dist)-.789)
 camera=(*eye,*center,focal,0.,max(.003,dist*.062),grid)
 return [(step,rows[step-1]['ch'],flag('summer'),i,*camera) for i,step in enumerate(steps)]
def pack(job,meshes,objects,frames,width,height,aa=2,shadow=2048):
 with open(job,'wb')as f:
  f.write(struct.pack('<8I',len(meshes),len(objects),len(frames),width,height,aa,shadow,0))
  for b in meshes:
   f.write(struct.pack('<Q2I6f',b['offset'],b['vertices'],b['triangles'],*b['lo'],*b['hi']))
  for o in objects:
   f.write(struct.pack('<4I12f',o['mesh'],o['step'],o.get('last',999999999),visibility(o)+65536*o.get('sector',0),*o['m']))
  for a in frames:f.write(struct.pack('<4I10f',*a))
def view(dataset,indices,base='probe',w=1024,h=672,aa=2,ss=2048,other=None):
 import cv2
 folder=Path('capture')/dataset
 ms,ob,rows=stock(folder)
 if not indices:indices=[row[-1]['step'] for row in groupbychapter(rows).values()]
 fs=frames(rows,w,h,set(indices))
 if other is not None:fs=other(ms,ob,rows,fs)
 path=Path('preview')/base
 path.mkdir(exist_ok=True,parents=True)
 job=path/'stream.job'
 pack(job,ms,ob,fs,w,h,aa,ss)
 with subprocess.Popen(['env/studio',str(folder),str(job)],stdout=subprocess.PIPE)as pr:
  for i,f in enumerate(fs):
   buf=pr.stdout.read(w*h*4)
   if len(buf)!=w*h*4:raise RuntimeError((i,f,len(buf),pr.poll()))
   array=np.frombuffer(buf,'uint8').reshape(h,w,4)
   cv2.imwrite(str(path/f'{f[0]:04}.jpg'),array[:,:,:3],[cv2.IMWRITE_JPEG_QUALITY,97])
  if pr.wait()!=0:raise RuntimeError('Studio renderer did not exit cleanly')
def groupbychapter(rows):
 groups=collections.defaultdict(list)
 for e in rows:groups[e['ch']].append(e)
 return groups
if __name__=='__main__':
 view(sys.argv[1],list(map(int,sys.argv[3:])),sys.argv[2],int(os.getenv('W',1040)),int(os.getenv('H',700)),int(os.getenv('AA',2)),int(os.getenv('SMAP',2048)))
