"""Terrain fit of the graduate building's north slope and the verges by the gate."""
from replant import *
import northgrade
rng=np.random.default_rng(127103)
def prepare():
 g=Geo()
 fit(g,json.loads(Path('build/tree_sites.json').read_text()))
 ix=np.arange(len(g.ob))
 green=np.isin(ix,[8,9,10])
 hard=structural(g)|np.isin(ix,[11,12,14,15,16,17,18,19,1582])
 ids=np.load('build/heightcheckbase.npz')['ids']
 tree=cKDTree(g.shift[ids,:2])
 placements=[]
 recent=[];diam=[]
 def select(name,scheme,radius,tolerance,min_clear,box,spread=.0):
  a,b,u,v=box
  pts=np.column_stack([rng.uniform(a,b,4300),rng.uniform(u,v,4300),np.full(4300,135.)])
  h=down(g,green,pts)
  r=down(g,hard,pts)
  d,j=tree.query(pts[:,:2],k=1)
  ok=(h[:,1]>0)&(r[:,1]<0)&(d>min_clear)
  i=np.where(ok)[0];p=pts[i];p[:,2]=h[i,0]
  closest=d[i];alpha=np.arange(12)*math.tau/12
  tips=(p[:,None,:]+np.column_stack([np.cos(alpha)*radius,np.sin(alpha)*radius,np.zeros(12)])[None,:,:]).reshape(-1,3)
  tips[:,2]=158.
  slopes=down(g,green,tips)[:,0].reshape(-1,12)
  steps=down(g,hard,tips)[:,1].reshape(-1,12)
  fall=np.max(abs(slopes-p[:,2:3]),axis=1)/radius
  valid=(steps<0).all(1)&(fall<tolerance)
  keep=np.where(valid)[0]
  pos=p[keep];space=closest[keep];slope=fall[keep]
  print(name,len(pos),'candidates',flush=True)
  assert len(pos)>0
  for k,target in enumerate(scheme):
   scores=np.linalg.norm(pos[:,:2]-target,axis=1)
   scores+=slope*2.81+np.maximum(6.-space,0)*.368
   if recent:
    dd=np.linalg.norm(np.array(recent)[None,:,:2]-pos[:,None,:2],axis=2)
    gap=dd-(np.array(diam)[None,:]+spread)
    scores+=np.maximum(1.21-gap.min(1),0.)*1.49
    scores[gap.min(1)<0.]=1.e6
   best=np.argmin(scores);q=pos[best].copy();score=scores[best]
   if name=='悬铃木'and score>10.:continue
   assert score<80.
   recent.append(q);diam.append(spread)
   scale=rng.uniform(.824,1.05) * dict(悬铃木=1.045,紫叶李=.771,紫丁香=.696,连翘=.975)[name]
   q0=q.copy();q0[2]-=min(.122,.041+.165*slope[best])
   placements.append(dict(species=name,sequence=k+1,xyz=q0.tolist(),ground=float(q[2]),incline=float(slope[best]),nearest=float(space[best]),scale=[float(scale*rng.uniform(.935,1.043)),float(scale*rng.uniform(.922,1.055)),float(scale*rng.uniform(.93,1.09))],spin=float(rng.uniform(-math.pi,math.pi))))
 select("悬铃木",[(490.,586.),(493.,593.),(487.,596.),(488.,629.),(514.,632.),(520.,632.),(519.8,601.),(520.,594.),(521.,585.),(487.1,579.3)],.935,.4,4.26,(477.31,528.,578.,636.),2.616)
 select("紫叶李",[(532.+(j%2)*2.36+k*7.41,584.+j*11.49+.064*k)for k in range(12)for j in range(2)],.76,.69,2.588,(523.,628.,579.1,606.),1.876)
 select("紫丁香",[(534.+k*5.938,589.93+1.86*math.cos(k*.783))for k in range(15)],.584,.705,1.941,(523.,628.,579.1,606.),1.061)
 select("连翘",[(532.+(k//2)*6.13116,581.7+(k%2)*1.447+math.cos(k*.482))for k in range(30)],.385,.732,1.27,(523.,628.,579.1,606.),.728)
 m=np.array(recent)
 assert (down(g,hard,m+[0,0,165.])[:,1]<0).all()
 assert np.max(abs(down(g,green,m+[0,0,165.])[:,0]-m[:,2]))<.001
 assert not np.any((m[:,0]>513.0)&(m[:,0]<519.6)&(m[:,1]<587.1))
 stats=dict(count=Counter(x['species']for x in placements),min_gap=float(cKDTree(m[:,:2]).query(m[:,:2],2)[0][:,1].min()),max_grade=max(x['incline']for x in placements))
 print('RESULT',stats,flush=True)
 Path('build/north_sites.json').write_text(json.dumps(dict(summary=stats,spots=placements),ensure_ascii=False,indent=1))
if __name__=='__main__':prepare()
