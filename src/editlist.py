"""Editorial plan at 80 bpm, in seconds at native 30fps.
Final scene markers and cut timing use this table."""
from pathlib import Path
import json,sys
from filmplan import registry,FPS
shots=[
 ["daybreak",7.5,"凌水主校区 · 序"],
 ["stonegate",4.5,"南门校名石"],
 ["axes",6,"主楼前广场"],
 ["april",4.5],
 ["wings",6],
 ["hcarch",6,"海川楼广场"],
 ["arcade",4.5],
 ["court",6],
 ["class",4.5],
 ["lantern",7.5],
 ["rotunda",4.5,"海涵楼圆厅"],
 ["openbook",4.5,"修齐路 · 书型座椅"],
 ["naval",4.5,"船舶工程学院"],
 ["basin",6],
 ["wind",4.5],
 ["windtip",3],
 ["redbridge",4.5,"修远路桥"],
 ["steps",3,"凌水湖 · 亲水坐阶"],
 ["lakewide",6,"凌水湖"],
 ["lotus",4.5],
 ["scarlet",3],
 ["flock",6],
 ["cygnus",6],
 ["lakesign",4.5,"凌水湖名石"],
 ["pedals",3],
 ["fan",4.5],
 ["walk",7.5],
 ["track",6,"刘长春体育馆和田径场"],
 ["library",6,"令希图书馆"],
 ["arts",6,"学生文化中心"],
 ["ivory",4.5],
 ["hall",6],
 ["bochuan",4.5,"伯川图书馆"],
 ["mirror",3,"伯川图书馆 · 水镜"],
 ["closing",7.5,"尾声"],
]
def plan():
 f=0
 for slot,values in enumerate(shots,1):
  name,seconds=values[:2];expected=round(seconds*FPS);take=registry.get(name)
  if take:
   assert take.count==expected,(name,expected,take.count)
  title=values[2] if len(values)>2 else take.focus
  yield (slot,name,title,f,expected)
  f+=expected
 assert f==5400,f
if __name__=='__main__':
 n=0;nf=0;complete=0;cost=0.
 for k,key,title,f,count in plan():
  path=Path('reel/a')/key
  seq=len(list(path.glob('????.png')))
  if seq==count:complete+=1
  n+=seq;nf+=count
  if (path/'render.jsonl').exists():cost+=sum(json.loads(q)['seconds'] for q in (path/'render.jsonl').read_text().splitlines())
  print('%02d %3d.%d %-13s %4d/%3d  %s'%(k,f//FPS,f%FPS*10/FPS,key,seq,count,title))
 print('%d of %d takes, %d/%d frames, %.2f seconds, %.3f h of rendering, %.2f s per frame'%(complete,len(shots),n,nf,n/FPS,cost/3600,cost/max(1,n)))
