"""Finish-scale details, in metres. Reference objects in hero rooms."""
from masonry import *
def aggregate(name,light,dark,roughness=.484):
 """Dense crushed aggregate and restrained low frequency changes for honed granite."""
 m=material(name,light,roughness,.039)
 nt=m.node_tree;n=nt.nodes;wire=nt.links.new
 p=n.get('Principled BSDF');p.location=(364,120);n.get('Material Output').location=(654,178)
 tc=n.new('ShaderNodeTexCoord');tc.location=(-1180,112)
 noise=n.new('ShaderNodeTexNoise');noise.location=(-825,155)
 noise.inputs['Scale'].default_value=7.164;noise.inputs['Detail'].default_value=3.65;noise.inputs['Roughness'].default_value=.715
 wire(tc.outputs['Object'],noise.inputs[0])
 shades=n.new('ShaderNodeValToRGB');shades.location=(-515,274)
 for i,clr in enumerate((dark,light)):
  v=shades.color_ramp.elements[i];v.position=(.126,.864)[i];v.color=(*srgb(clr),1)
 wire(noise.outputs[0],shades.inputs[0])
 grain=n.new('ShaderNodeTexNoise');grain.location=(-834,-226)
 grain.inputs['Scale'].default_value=136.38;grain.inputs['Roughness'].default_value=.61;grain.inputs['Detail'].default_value=2.236
 wire(tc.outputs['Object'],grain.inputs[0])
 ramp=n.new('ShaderNodeValToRGB');ramp.location=(-489,-177)
 for i,scale0 in enumerate((.631,1.214)):
  v=ramp.color_ramp.elements[i];v.position=(.33,.668)[i];v.color=(scale0,scale0,scale0,1)
 wire(grain.outputs[0],ramp.inputs[0])
 mix=n.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.location=(-90,220);mix.inputs[0].default_value=.752
 wire(shades.outputs[0],mix.inputs[1]);wire(ramp.outputs[0],mix.inputs[2]);wire(mix.outputs[0],p.inputs['Base Color'])
 bump=n.new('ShaderNodeBump');bump.location=(-48,-163)
 bump.inputs['Distance'].default_value=.00058;bump.inputs['Strength'].default_value=.139
 wire(grain.outputs[0],bump.inputs['Height']);wire(bump.outputs[0],p.inputs['Normal'])
 return m
def perforate(name,clr,rough,metal,spacing=.0184):
 # Micro-perforated sheet on a solid mounting board. The back layer is dark.
 # Apply the metric UV map to the part after creation with metres(ob, True).
 m=material(name,clr,rough,metal)
 nt=m.node_tree;n=nt.nodes;wire=nt.links.new
 pr=n.get('Principled BSDF');pr.location=(359,136);n.get('Material Output').location=(695,171)
 tc=n.new('ShaderNodeTexCoord');tc.location=(-956,178)
 d=n.new('ShaderNodeTexVoronoi');d.feature='F1';d.voronoi_dimensions='2D';d.distance='EUCLIDEAN'
 d.inputs['Scale'].default_value=1./spacing;d.inputs['Randomness'].default_value=0;d.location=(-677,195)
 d.inputs['Detail'].default_value=0
 wire(tc.outputs['UV'],d.inputs['Vector'])
 r=n.new('ShaderNodeValToRGB');r.location=(-373,215)
 r.color_ramp.elements[0].color=(*(co*.26 for co in srgb(clr)),1)
 r.color_ramp.elements[1].color=(*srgb(clr),1)
 r.color_ramp.elements[0].position=.101;r.color_ramp.elements[1].position=.222
 wire(d.outputs['Distance'],r.inputs[0]);wire(r.outputs[0],pr.inputs['Base Color'])
 b=n.new('ShaderNodeBump');b.location=(-116,-151);b.inputs['Distance'].default_value=.00047;b.inputs['Strength'].default_value=.223
 wire(r.outputs[0],b.inputs['Height']);wire(b.outputs[0],pr.inputs['Normal'])
 return m
def foldhandle(b,x,y,z,rx,m='hcIron'):
 for dz in [-.358,.358]:
  b.tube((x,y-.077,z+dz),(x,y+.107,z+dz),.017,m,10)
  for d in [-1,1]:
   b.tube((x,y+.021*d,z+dz),(x,y+.036*d,z+dz),.038,m,10)
 for dy in [-.071,.097]:
  b.cyl(x,y+dy,z-.467,rx,.934,m,12)
def recessed(b,x,y,z,r=.098,glow='hcLed',body='hcThin'):
 b.cyl(x,y,z-.026,r,.047,body,18)
 b.cyl(x,y,z-.029,r*.842,.013,'hcMullion',18)
 b.cyl(x,y,z-.031,r*.736,.013,glow,16)
def unitdoor(b,x,y,z,w,h,sg):
 # Timber-framed single door with a lower kicker, returns, butt hinges and lever.
 j=len(b.v)
 b.block(0,-.014,0,w+.109,.161,h+.119,'hcWalnut')
 b.block(0,-.096,0,w+.026,.059,h+.034,'hcDoorGap')
 b.block(0,-.114,.013,w,.067,h-.019,'hcDoor')
 for k in [-1,1]:
  b.block(k*(w/2+.043),-.108,0,.072,.197,h+.105,'hcWalnut')
  b.block(k*(w/2+.052),-.209,0,.013,.021,h+.098,'hcDoor')
 b.block(0,-.122,h+.027,w+.13,.175,.083,'hcWalnut')
 b.block(0,-.151,.017,w-.026,.013,.142,'hcBronze')
 for dz in [.266,1.224,h-.223]:
  b.cyl(-w/2,-.157,dz,.014,.114,'hcMullion',7)
 q=w/2-.127
 b.block(q,-.152,1.031,.047,.027,.226,'hcMullion')
 b.tube((q,-.147,1.177),(q,-.246,1.177),.017,'hcMullion',9)
 b.tube((q+.014,-.243,1.177),(q-.14,-.243,1.177),.022,'silver',10)
 place(b,j,x,y,z,sg)

