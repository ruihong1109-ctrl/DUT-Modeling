from spatial import *
import re
from collections import Counter
def info(g):
 a=np.load('build/heightcheck.npz')
 root=a['pts'].copy()
 trees=a['ids'].astype('i')
 out=np.full((len(trees),4),-1.e4,'d')
 sl=a['report']
 return trees,root,out,sl
IGNORE=r'枝|林带|杆叶|木本|植被|枝干|草丛|竹竿|花朵|桂花|修剪灌木|常青篱|绿篱|树撑|三脚撑|公英|落叶|花器|林下拉杆|绣球|丁香|榆叶|枝梢|鸢尾|叶簇|紫薇|枝条|花瓣|叶片|木槿|新枝|小叶|银杏苗|球篱|树穴|林下座椅|春树|枝组|花床|植物|盆景|枝冠|树杈|绿球|球形灌木|树干|叶芽|枝叶|榆树|枫树|海棠花|天鹅|野鸭|银杏树|微距|荷花|莲花|松针|球形柏|圆柏|海棠|花坛|外缘绿带|松树|树冠|树干|刺槐|枝节|地被|弯铁|三角撑|花蕊|柳叶|球柏|校道 · 灯头|层林|牵引绳|扶树|拉线|丁香|枫叶|乔木|红叶|叶篱|开花|樱花|叶面|树形|紫叶|黄杨|路灯光|庭灯|路灯杆|攀援|签字台|花钵|观赏草|灌丛|天际线|月季|花梗|荷塘 ·|羽片|跳跃的水|喷泉 · 雾|樟树|仿真草|地貌 ·|大连丘陵|黄海 ·'
def structural(g):
 return np.asarray([('idx'not in o)and not o.get('tag') and not re.search(IGNORE,o['name'])for o in g.ob])&g.live&(g.kind=='')
def down(g,mask,p):
 act=np.flatnonzero(mask).astype('i')
 out=np.full((len(p),4),-1.e4,'d')
 q=np.ascontiguousarray(p,'d')
 n=lib.support(*g.inputs,act.ctypes.data,len(act),q.ctypes.data,len(q),out.ctypes.data)
 return out
def inspect(g):
 trees,root,out,sl=info(g)
 top=down(g,structural(g),root+np.array([0.,0.,172.]))
 mask=top[:,0]-root[:,2]>.88
 result=[]
 for idx in np.where(mask)[0]:
  q=int(trees[idx]);k=int(top[idx,1]);e=g.ob[q]
  result.append(dict(id=q,tree=e['name'],asset=g.ms[e['mesh']]['name'],step=e['step'],tag=e.get('tag'),root=list(np.round(root[idx],4)),pts=e.get('idx'),object=k,name=g.ob[k]['name'],depth=round(top[idx,0]-root[idx,2],3),group=e['group']))
 for k,n in Counter(x['object']for x in result).most_common():
  elements=[x for x in result if x['object']==k]
  depths=[x['depth']for x in elements]
  print(n,k,g.ob[k]['name'],elements[0]['tree'],round(min(depths),1),round(max(depths),1),','.join(str(x['id'])for x in elements[:5]))
 print('SUMMARY',len(result),len(set(x['object']for x in result)),len(set(x['step']for x in result)),flush=True)
 Path('log/structurecanopy.json').write_text(json.dumps(result,ensure_ascii=False,indent=1))
if __name__=='__main__':inspect(Geo())
