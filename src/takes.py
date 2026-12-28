"""Two-pass time allocation for live build capture. No footage is generated here."""
from math import sin,pi
from collections import defaultdict
import json,sys
from pathlib import Path
def allocate(rows,fps=30,rate=1.0):
 segments=defaultdict(list)
 for e in rows:segments[e['ch']].append(e)
 plan=[]
 for section in segments.values():
  n=len(section)
  weight=[(max(3,min(e.get('suggested',6),14))/6)**.51*(1.33 if e['hold'] else 1.)for e in section]
  weight[-1]*=1.28;weight[0]*=1.04
  if n==1:sec=1.51
  elif section[0].get('inside'):sec=2.79+min(8.,.416*n)
  else:sec=1.347+.317*n
  if section[0]['ch']==1:sec=1.
  if n>1 and '全景' in section[0]['chapter']:sec+=.64
  N=max(3*n,round(rate*sec*fps))
  if rate>2.1:
   # Allow the longer technical annotations to be read. Keep camera
   # moves continuous within each module, even across brief modelling steps.
   for i,e in enumerate(section):weight[i]*=.76+.24*len(e['action'])/21.
   if section[0]['ch']==326:N=round(6*fps)
   if section[0]['ch']==1:N=round(3*fps)
   total=sum(weight)
   weight=[max(30+max(0,(len(e['action'])-17)*.84),v*N/total)for v,e in zip(weight,section)]
   N=round(sum(weight))
  total=sum(weight);j=0;k=0
  for i,row in enumerate(section):
   k+=weight[i]
   hi=round(k/total*N)
   plan.append([row['chapter'],row['action'],j,hi-j,N,round(N/fps,5)])
   j=hi
 return plan
def ease0(t):return t-.485*sin(2*pi*t)/(2*pi)
def readlog(path):
 # Keep the parsed records, without retaining a second copy of every JSON line.
 with Path(path).open() as stream:
  return [json.loads(row) for row in stream]
if __name__=='__main__':
 src=sys.argv[1]
 frames=int(sys.argv[2]) if len(sys.argv)>2 else 30
 rate=float(sys.argv[3]) if len(sys.argv)>3 else 1.
 steps=readlog('capture/'+src+'/record.jsonl')
 p=allocate(steps,frames,rate)
 out=Path('build/'+src+'_schedule.json')
 out.write_text(json.dumps(p,ensure_ascii=False))
 print(out,'steps',len(p),'shots',steps[-1]['ch'],'frames',sum(t[3]for t in p),'sec',sum(t[3]for t in p)/frames)

