from valley import *
from PIL import Image, ImageDraw, ImageFont
import sys
cw,ch=960,1210;s=4.3
def transform(x,y):return(round((x+244)*s),round((239-y)*s))
def polys(pg):
 if pg.geom_type=='Polygon': yield pg
 else:
  for g in getattr(pg,'geoms',[]):yield from polys(g)
def drawpoly(pg,c):
 for p in polys(pg):
  pen.polygon([transform(x,y)for x,y in p.exterior.coords],fill=c)
  if len(p.interiors):
   for h in p.interiors:
    pts0=[transform(x,y)for x,y in h.coords]
    pen.polygon(pts0,fill='#6bc4cb')
im=Image.new('RGB',(cw,ch),'#cedcb7');pen=ImageDraw.Draw(im)
for k,(p,d)in build.items():
 if p.intersects(box(-245,-40,-18,228)):drawpoly(p,'#abab95')
for k,(p,d)in ws.items():
 if 'highway'in d and LineString(p).intersects(box(-245,-40,-18,228)):drawpoly(LineString(p).buffer(5.4),'#bbb6ae')
drawpoly(river,'#529db3');drawpoly(lake,'#6bc4cb');drawpoly(glasspond,'#459391')
drawpoly(lakerun.buffer(1.86),'#d46545');drawpoly(archdeck,'#e087a8')
drawpoly(pavlink.buffer(1.2),'#a48158');drawpoly(island,'#7d9b3e');drawpoly(Point(-119,119).buffer(4.5),'#887269')
drawpoly(west_bank.buffer(1.16),'#e0c2a6');drawpoly(up_bank.buffer(1.48),'#f9e4cf');drawpoly(stage,'#9c8f7d')
for c,a,l,w,h in bridge_little:drawpoly(at(box(-l/2,-w/2,l/2,w/2),*c,a),'#fefefe')
for i in range(-24,-2):
 for j in range(-4,24):
  x,y=transform(i*10,j*10)
  pen.line((x-2,y,x+2,y),'#777c75');pen.line((x,y-2,x,y+2),'#777c75')
  if not i%2 and not j%2:pen.text((x+1,y-11),str(i*10)+','+str(j*10),fill='#3a4142')
im.save('preview/valley.jpg',quality=94)

