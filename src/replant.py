"""Re-seat background point instancers and individual trees after all sectors have met.
All checks here operate on the original, read-only build recording. No scene edits here.
Every accepted site must sit on a grass triangle and have an unoccupied root plate.
"""
from snags import *
from scipy.spatial import cKDTree
# Deliberate plantations: top of support poles, topiary/raised beds or a clear arch.
SUPPORTED=[53159,38427,12663,13449,38056,12809]
# Additional low steps, sports turf, forecourt and the side walkway, verified by hand.
STEPS=[32067,32165,32158,32156,12273,14683,13448,12493,31374]
OUTPUT=Path('build/tree_sites.json')
def baseline(g):
 a=np.load('build/heightcheckbase.npz')
 h=np.load('build/obstructbase.npy')
 root=a['pts'];trees=a['ids'];r=h[:,0]-root[:,2]
 mask=((r>.88)&~np.isin(h[:,1],SUPPORTED))|((r>.048)&np.isin(h[:,1],STEPS))|np.isin(trees,[53889,54240])
 # Second check for shallow building and footpath overlays in background planting.
 # Tree pits in the designed terraces and clipped juniper hedges stay exactly as planted.
 original=set(trees[mask])
 shallow=set([34437,34564,34573,34577,34581,34587,34588,48832,48859,48916,49072,56489,56515,58045,59414,64824,53870])
 # Avoid the edge of the sparse forest coinciding with another stand's trunks.
 room=set([34583,34960])
 ids=np.setdiff1d(trees[g.allowed("summer")[trees]],trees[mask])
 for k,l in ids[cKDTree(g.shift[ids,:2]).query_pairs(2.42,output_type='ndarray')]:
  if g.ob[k]['name']=='东门外 · 远景林木' and g.ob[k]['group']!=g.ob[l]['group']:
   room.add(int(k))
 mask=mask|np.isin(trees,list(room|shallow))
 pick=np.where(mask)[0]
 print('CHECKS',len(original),'shallow',len(shallow),'spacing',len(room),'union',len(pick),flush=True)
 assert np.max(np.abs(root-g.shift[trees]))<.000012
 return trees,root,h,pick
def plan_sites(g,quality=0):
 t=time.time()
 grass=np.isin(np.arange(len(g.ob)),[8,9,10])
 structures=structural(g)
 hard=np.isin(np.arange(len(g.ob)),[11,12,14,15,16,17,18,19,1582])
 check=structures|hard
 trees,root,h,pick=baseline(g)
 to_move=trees[pick];stay=np.setdiff1d(trees,to_move)
 near=cKDTree(g.shift[stay,:2])
 print('TARGET',len(to_move),len(stay),'ALL',len(trees),flush=True)
 def phase(ids,sample=1400,gap=3.35,factor=.792):
  origins=g.shift[ids].copy()
  r=np.arange(.53,sample)
  # Rotated phyllotaxis gives an unbiased set of nearby candidates.
  angle=(r*2.39996322972865)[None,:]+(np.array(ids)[:,None]%117)*.113
  disp=np.stack((np.cos(angle),np.sin(angle)),axis=-1)*np.sqrt(r[None,:,None])*factor
  distance=np.tile(np.sqrt(r)*factor,(len(ids),1)).ravel()
  xy=(origins[:,None,:2]+disp).reshape(-1,2)
  idn=np.repeat(ids,len(r))
  sep,_=near.query(xy,k=1)
  indices=np.where(sep>gap)[0]
  xyz=np.column_stack((xy[indices],np.full(len(indices),220.)))
  gr=down(g,grass,xyz);obs=down(g,check,xyz)
  valid=(gr[:,1]>0)&(obs[:,1]<0)
  prev=indices[valid]
  src=idn[prev]
  # Do not shift a tree across the campus perimeter to replace a background stand.
  s=np.where(np.array([g.ob[k]['group'].startswith('12 ·')or g.ob[k]['name'].startswith('远景 · 东南')for k in src]),8.,9.)
  keep=(gr[valid,1]==8.)==(s==8.)
  prev=prev[keep]
  center=xyz[valid][keep]
  center[:,2]=gr[valid,0][keep]
  # Examine a detailed circle for the lowest roots, then a taller clearance at crown edge.
  count=10
  a0=np.arange(count)*math.tau/count
  d0=np.column_stack((np.cos(a0),np.sin(a0),np.zeros(count)))
  def round_of_tests(centers,rr):
   p=(centers[:,None,:]+d0[None,:,:]*rr[:,None,None]).reshape(-1,3)
   p[:,2]=220.
   return p
  rad=np.clip(np.mean(g.r[idn[prev],:2],1)*.274,.85,1.48)
  psmall=round_of_tests(center,rad)
  gr1=down(g,grass,psmall).reshape(-1,count,4)
  obs1=down(g,check,psmall).reshape(-1,count,4)
  grade=np.max(np.abs(gr1[:,:,0]-center[:,2:3]),axis=1)/rad
  room=(gr1[:,:,1]>0).all(1)&(obs1[:,:,1]<0).all(1)&(grade<.39)
  prev=prev[room];center=center[room];grade=grade[room]
  sid=idn[prev]
  # Discourage placing mature crowns against facades, while allowing shade over small paths.
  rad2=np.clip(.87*np.mean(g.r[sid,:2],1),2.,5.12)
  inner=round_of_tests(center,rad2*.655)
  outer=round_of_tests(center,rad2)
  up=down(g,structures&~hard,np.vstack([inner,outer])).reshape(2,len(center),count,4)
  bad=(up[:,:,:,0]>center[None,:,2:3]+1.442)
  cost=distance[prev]+grade*8.1+np.maximum(0.,6.1-sep[prev])*.99+np.abs(center[:,2]-g.shift[sid,2])*.616+bad[0].sum(1)*6.+bad[1].sum(1)*3.496
  # Keep the sports field's east edge facing its street, not on the western hillside.
  cost+=np.where((sid>=36000)&(sid<=36040),np.abs(center[:,1]-g.shift[sid,1])*.51,0.)
  print('choices',len(ids),sample,len(center),round(time.time()-t,3),flush=True)
  return {int(k):[(float(cost[j]),center[j].copy(),float(sep[prev[j]]),float(grade[j]),int(bad[:,j,:].sum()))for j in a[np.argsort(cost[a])[:160]]]for k in ids for a in [np.where(sid==k)[0]]}
 sites={};used=[]
 # Resolve the most restricted positions first.
 for num,sp,scale in [(1230,3.644,.869),(3340,3.219,1.121),(5400,2.743,1.474)]:
  todo=[i for i in to_move if i not in sites]
  if not todo:break
  candidates=phase(todo,num,sp,scale)
  for k,options in sorted(candidates.items(),key=lambda e:(len(e[1]),-e[1][0][0] if e[1] else 0)):
   if not options:continue
   taken=np.array(used)
   top=1.e9;best=None
   for cost,point,clear,grade,hits in options:
    d=float(np.min(np.linalg.norm(taken[:,:2]-point[:2],axis=1))) if used else 1000.
    if d<sp or hits>0:continue
    cc=cost+max(0.,6.62-d)*1.443
    if cc<top:top=cc;best=(point,clear,grade,hits)
   if not best:continue
   center,clear,grade,hits=best
   used.append(center.copy())
   center[2]-=.045+min(.071,grade*.241)
   sites[k]=center.astype('f').astype('d')
 rows=[]
 for ix in pick:
  k=int(trees[ix]);ob=g.ob[k];key=int(h[ix,1])
  if k not in sites:
   print('NONE',k,ob['name'],g.ob[key]['name'])
   continue
  px=sites[k].tolist()
  dist=math.dist(root[ix,:2],px[:2])
  rows.append(dict(id=k,name=ob['name'],index=ob.get('idx'),step=ob['step'],asset=g.ms[ob['mesh']]['name'],old=root[ix].tolist(),new=px,offset=round(dist,3),avoid=key,site=g.ob[key]['name']if key>=0 else'林带 · 相邻树位'))
 print('MOVED',len(rows),'of',len(pick),round(time.time()-t,2),flush=True)
 print('BY ZONE',Counter(x['site'].split(' · ')[0]for x in rows))
 print('OFFSET',np.round(np.percentile([x['offset']for x in rows],[0,25,50,75,90,100]),2))
 Path('build/plant_sites_check.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
 assert len(rows)==len(pick)
 OUTPUT.write_text(json.dumps(rows,ensure_ascii=False,indent=1))
 return rows
def fit(g,data):
 for x in data:
  k=x['id'];p=np.array(x['new'])
  assert math.dist(g.shift[k],x['old'])<.002
  d=p-g.shift[k]
  g.md[k]+=d;g.a[k]+=d;g.b[k]+=d;g.shift[k]=p
 return g
def control(g,rows,full=True):
 ids=np.array([x['id'] for x in rows],dtype='i')
 q=g.shift[ids].copy()
 grass=down(g,np.isin(np.arange(len(g.ob)),[8,9,10]),q)
 obs=down(g,structural(g),q+np.array([0.,0.,210.]))
 div=grass[:,0]-q[:,2];assert div.min()>.036 and div.max()<.132
 assert np.all(obs[:,1]<0)
 a=np.load('build/heightcheckbase.npz')
 near=cKDTree(g.shift[a['ids'],:2]);dd,nn=near.query(q[:,:2],k=2)
 assert dd[:,1].min()>2.738
 stat=dict(positions=len(ids),index=sum(x['index']is not None for x in rows),free_objects=sum(x['index']is None for x in rows),under=[div.min(),div.max()],nearest=dd[:,1].min(),terrain=Counter(map(int,grass[:,1])),zone=Counter(x['site'].split(' · ')[0]for x in rows))
 print('SITES',stat,flush=True)
 Path('log/sited.json').write_text(json.dumps(stat,ensure_ascii=False,indent=2))
 if full:
  g.plants()
  inspect(g)
  g.cams()
if __name__=='__main__':
 g=Geo()
 rows=plan_sites(g)if 'check' not in sys.argv else json.loads(OUTPUT.read_text())
 control(fit(g,rows),rows,'planonly'not in sys.argv)

