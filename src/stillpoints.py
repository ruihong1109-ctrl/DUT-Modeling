"""Additional named cameras for inspecting the full editable model."""
import math
def local(x,y,z,A,p):
 u,v,w=p;return (x+u*math.cos(A)-v*math.sin(A),y+u*math.sin(A)+v*math.cos(A),z+w)
def point(u,v,w):return local(-66.74,485.325,11.79,math.pi+.18076,(u,v,w))
def old(u,v,w):return local(505.205,588.525,31.52,math.pi-.013625,(u,v,w))
STILLS=[
 ('新北门 · 双柱',point(.296,-24.94,1.328),point(-.536,.721,3.628),33.47),
 ('新北门 · 马蹄石铺地',point(-15.,-21.,7.47),point(.3,3.,2.),34.64),
 ('北门 · 蓝瓦门房',old(-8.671,11.046,1.296),old(-9.223,2.544,1.943),25.342),
 ('北侧 · 两条进校路',(285.,924.,391.),(219.,435.,12.73),24.),
 ('南北中轴 · 两翼树池',(163,-419,121),(260,-298,7.41),34.),
 ('伯川图书馆 · 两翼',(301.,-289.,26.3),(263.,-412.,15.4),33.),
 ('令希图书馆 · 东广场',(-558.,194.,44.8),(-664.,236.,39.89),34.),
 ('令希图书馆 · 电子学习区',(-666.94,279.36,34.272),(-676.87,282.732,33.58),21.96),
 ('凌水湖 · 水岸与红桥',(-58.,6.,44.3),(-145.,122.,7.81),29.86),
 ('海山楼与研教楼',(332.,284.,97.),(435.,502.,59.82),31.866),
 ('全校 · 北向鸟瞰',(0.,-5945.,4620.),(0.,-40.,12.),119.),
 ('全校 · 垂直俯视',(0.,108.,1840.),(0.,108.,12.),24.0),
]
if __name__=='__main__':
 import sys,numpy as np
 from studiojob import *
 def views(ms,ob,rows,fs):
  vf=[(len(rows),500+j,0x200+(3 if j==7 else 0),0,*p,*q,l,0,.135,10.)for j,(name,p,q,l)in enumerate(STILLS)]
  if len(sys.argv)>1:vf=[vf[int(j)-1] for j in sys.argv[1:]]
  return vf
 folder=Path('capture/layoutstaging7')
 ms,ob,rows=stock(folder)
 job=Path('preview/bookmarks');job.mkdir(exist_ok=True)
 test=job/'stream.job'
 fs=views(ms,ob,rows,None);w=832;h=468
 import cv2
 pack(test,ms,ob,fs,w,h,2,1920)
 with subprocess.Popen(['env/studio',str(folder),str(test)],stdout=subprocess.PIPE)as pr:
  for j,f in enumerate(fs):
   mat=np.frombuffer(pr.stdout.read(w*h*4),dtype='uint8').reshape(h,w,4)
   cv2.imwrite(str(job/f'{f[1]-499:04}.jpg'),mat[:,:,:3])
  assert not pr.wait()
