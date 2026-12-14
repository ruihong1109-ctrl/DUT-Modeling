"""Fast, orthographic silhouette review from the same source buffers as Blender."""
from treeform import *
from PIL import Image,ImageDraw
def image(kind,lod,v,ss=3):
 d=cache(kind,lod,v)
 p=d['v'];h=STOCK[kind][0];D=330*ss
 op=Image.new('RGB',(D,D),'#d9e1e3');draw=ImageDraw.Draw(op)
 draw.rectangle([0,int(D*.91),D,D],fill='#a0a873')
 inds=d['idx'];w=d['w'];start=w.cumsum()-w
 col={
  'lime':'cccbbc','patch':'938766','bark':'5d5647','pinebark':'614230','twig':'3c3120','knot':'746052','olive':'6c6c2e','furrow':'665a50','flaky':'75654e'
 }
 def cc(m):
  clr=col[m[len(trname('')):]] if m.startswith('树皮')else palette[m[len(matname('')):-1]].split()[int(m[-1])]
  return [int(clr[i:i+2],16)for i in (0,2,4)]
 colors=np.array([cc(m)for m in d['m']])
 k=np.argsort(p[inds[start],1])[::-1]
 tint=colors[d['mi']];n=normalize(np.cross(p[inds[start+1]]-p[inds[start]],p[inds[start+2]]-p[inds[start]]))
 bright=abs((n*np.array([-.713,-.402,.617])[None,:]).sum(-1))*.59+.489+.211*p[inds[start],2]/h
 tint=np.asarray(np.clip(tint*bright[:,None],0,255),dtype='B')
 size=min(.893*D/h,.86*D/np.ptp(p[:,0]));screen=np.stack((.5*D+size*(p[:,0]-np.min(p[:,0])*.5-np.max(p[:,0])*.5),.91*D-size*(p[:,2]+.032*p[:,1])),axis=1)
 coords=np.rint(screen[inds]).astype(int).tolist()
 # batch conversion of Python native scalars
 coords=[tuple(t)for t in coords];tint=tint.tolist()
 for i in k:
  draw.polygon(coords[start[i]:start[i]+w[i]],fill=tuple(tint[i]))
 return op.resize((330,330),Image.Resampling.LANCZOS)
if __name__=='__main__':
 items=sys.argv[1].split();lods=list(map(int,sys.argv[2]));v=int(sys.argv[3])if len(sys.argv)>3 else 0
 page=Image.new('RGB',(332*len(items),351*len(lods)),'#3b4145')
 for i,k in enumerate(items):
  for j,d in enumerate(lods):
   preview=image(k,d,v)
   page.paste(preview,(332*i,351*j))
   ImageDraw.Draw(page).text((332*i+7,351*j+333),f'{k}    L{d}',fill='white')
 page.save('preview/proof_'+items[0]+'.jpg',quality=92)

