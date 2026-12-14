from font_paths import font_path
from geodata import *
from PIL import Image, ImageDraw,ImageFont
s=1;im=Image.new('RGB',(2260,1990),'#f5f3ee');dr=ImageDraw.Draw(im)
def a(x,y):return round(1100+x*s),round(1030-y*s)
def path(co):return [a(*p)for p in co]
ft=ImageFont.truetype(font_path('STHeiti Medium.ttc'),13);fs=ImageFont.truetype(font_path('STHeiti Medium.ttc'),11)
dr.polygon(path(camp.exterior.coords),fill='#dfedd9',outline='#45904e',width=3)
for k,(co,d)in ws.items():
 if len(co)<2:continue
 if (d.get('highway') or d.get('railway')) and len(co)>=2:
  dr.line(path(co),fill='#bbaca2'if not d.get('bridge')else '#d7354c',width=4 if d.get('highway')=='living_street' else 8)
  pp=LineString(co).centroid
  if d.get('name'):dr.text(a(pp.x,pp.y),d['name'],font=fs,anchor='mm',fill='#c36d0b')
 if d.get('leisure')or d.get('natural')=='water' or d.get('place')=='square':
  if len(co)>=3: dr.polygon(path(co),fill='#6ebede'if d.get('natural') else '#c5d3a7' if not d.get('place') else '#f6dfbf',outline='#869d91')
for j,xx in enumerate(range(-1000,1140,100)):
 dr.line([a(xx,-905),a(xx,950)],fill='#dddcd7',width=1)
 for yy in range(-900,1000,100):
  if j==0:dr.line([a(-1050,yy),a(1140,yy)],fill='#dddcd7',width=1)
  dr.text(a(xx,yy),str(xx)+','+str(yy),font=fs,fill='#ababa4')
for i,(k,(p,d))in enumerate(sorted(build.items(),key=lambda q:-q[1][0].centroid.y)):
 for g in ([p]if p.geom_type=='Polygon'else p.geoms):
  dr.polygon(path(g.exterior.coords),fill='#779395'if k in inside else '#b7bbbc',outline='#476567')
  for hole in g.interiors:dr.polygon(path(hole.coords),fill='white')
 name=d.get('name','').replace('大连理工大学','').replace('大工','')
 dr.text(a(*p.centroid.coords[0]),name or k[-4:],font=ft,fill='#141424',anchor='mm')
im.resize((2020,1778)).save('preview/plan.jpg',quality=94)
