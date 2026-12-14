"""Concert grand suitable for medium and close shots in the rehearsal hall.
No logo, hand-spec'd casework and keyboard. Local -Y toward the pianist."""
from hardscape import *
from valley import curve
def softbox(b,x,y,z,w,d,h,m,bevel=.0029):
 r=min(bevel,w*.21,d*.21,h*.3)
 xy=box(x-w/2+r,y-d/2+r,x+w/2-r,y+d/2-r).buffer(r,quad_segs=3)
 outline=list(orient(xy,1).exterior.coords[:-1])
 k=len(b.v);n=len(outline)
 for u,v in [(0,z),(0,z+h-r),(.31*r,z+h-.12*r),(r,z+h)]:
  b.v.extend([(x+(i-x)*(1-u/(w*.5)),y+(j-y)*(1-u/(d*.5)),v)for i,j in outline])
 for i in range(3):
  for j in range(n):
   c=k+n*i+j;e=k+n*i+(j+1)%n
   b.face((c,e,e+n,c+n),m,True)
 b.face(range(k+n-1,k-1,-1),m)
 b.face(range(k+3*n,k+4*n),m)
def make(cq,g,lightarray):
 black='concertblack'
 m=material(black,'121417',.173,.254,0,.042,8.39,.00007,True)
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Coat Weight'].default_value=.718;p.inputs['Coat Roughness'].default_value=.071
 material('keys88','f3f1e7',.238,.029,0,.06,26.458,.00026,True)
 material('keysebony','111215',.259,.027,0,.048,4.71,.00016)
 material('cordfelt','901022',.867,.004,0,.158,43.471,.00131)
 material('bellbronze','dda456',.261,.823,0,.143,36.424,.00042)
 material('wirebronze','cb9e60',.316,.882,0)
 material('brassplate','bb8541',.401,.684,0,.196,13.99,.00083)
 material('benchcloth','232025',.423,.023,0,.176,79.57,.0008)
 # Curved part of the shell and the straight span above the keys.
 tail=curve([(-.766,.709),(-.765,1.293),(-.708,1.506),(-.547,1.656),(-.337,1.713),(-.076,1.657),(.103,1.488),(.168,1.169),(.281,.792),(.466,.57),(.681,.382),(.764,.144),(.766,-.167)],.026)
 outline=Polygon([(-.766,-.928),*tail.coords,(.766,-.928)])
 inner=outline.buffer(-.078,quad_segs=7)
 rec.chapter('舞台上的八十八键','CONCERT GRAND',cq.xyz(24.463,28.103,1.961),5.071,28,177,48,6,.21)
 rec.view=lambda t:(cq.xyz(21.593+2.302*t,24.041-.345*sin(pi*t),3.219-.79*t),cq.xyz(24.431,28.214,1.976),40.271+4.172*t)
 delta=Vector((24.463,28.103,1.068))
 pieces=[]
 def emit(b,part,note,hold=False,ms=6):
  place(b,0,24.463,28.103,1.068,-.443)
  ob=cq.put(b,'三角钢琴 · '+part,g)
  ob.data.transform(Matrix.Translation(-delta));ob.location=cq.xyz(*delta)
  if pieces:
   bpy.context.view_layer.update()
   ob.parent=pieces[0];ob.matrix_parent_inverse=pieces[0].matrix_world.inverted()
  pieces.append(ob)
  rec.take(note,ms,hold,hold)
  return ob
 b=Mesh()
 b.extrude(outline,.631,.094,black,'bronzerim')
 b.extrude(outline-inner,.722,.251,black)
 b.extrude(inner,.705,.063,'hickory','maple2')
 b.extrude(inner-inner.buffer(-.017),.767,.156,'hickory','bellbronze')
 b.extrude(outline.buffer(.003)-outline.buffer(-.023),.947,.012,black,'bellbronze')
 b.extrude(outline.buffer(.004)-outline.buffer(-.012),.685,.007,'bellbronze')
 for x,y in [(-.622,-.723),(.63,-.721),(-.337,1.395)]:
  softbox(b,x,y,.592,.158,.219,.072,black,.012)
  for h0,r0,r1,h1,mat in [(.102,.052,.065,.192,black),(.189,.062,.075,.568,black),(.561,.081,.088,.601,black),(.493,.073,.076,.503,'bellbronze'),(.091,.049,.056,.122,'bellbronze')]:
   b.cyl(x,y,h0,r0,h1-h0,mat,20,r1)
  b.cyl(x,y,.061,.057,.041,'bellbronze',20)
  for d in [-1,1]:
   u=x+d*.032
   b.tube((u-.015,y,.036),(u+.015,y,.036),.036,'bronzerim',18)
   b.tube((u-.016,y,.036),(u+.016,y,.036),.029,'bellbronze',18)
   b.tube((u-.018,y,.036),(u+.018,y,.036),.007,'bronzerim',9)
  b.block(x,y,.032,.034,.028,.05,'bellbronze')
 b.block(0,-.942,.642,1.531,.43,.069,black)
 b.block(0,-1.14,.651,1.532,.031,.021,'keysebony')
 for x in [-.701,.701]:
  softbox(b,x,-1.037,.706,.13,.263,.112,black,.011)
  softbox(b,x,-1.031,.818,.113,.257,.006,black,.003)
 emit(b,'弦框与足轮','把黑色弧形琴身架到三只铜质脚轮上，调平键床')
 b=Mesh()
 b.block(0,-1.055,.706,1.283,.206,.008,'keysebony')
 b.block(0,-.952,.747,1.272,.025,.012,'cordfelt')
 w=.02429;wb=.0127
 nk=0
 for j in range(52):
  x=(j-25.5)*w
  # From A0 to C8, gaps follow each B and E.
  right=(j<51 and j%7 not in (1,4))
  left=(j>0 and (j-1)%7 not in (1,4))
  l=wb*.51 if left else 0;r=wb*.51 if right else 0
  softbox(b,x,-1.113,.711,w-.00085,.085,.04,'keys88',.00071)
  b.block(x+.5*(l-r),-1.0132,.711,w-.00085-l-r,.1153,.04,'keys88')
  if right:
   softbox(b,x+w/2,-1.012,.72,wb-.00029,.109,.049,'keysebony',.00143)
   nk+=1
 assert nk==36
 b.block(0,-.946,.762,1.395,.036,.214,black)
 b.tube((-.645,-.973,.781),(.645,-.973,.781),.007,'bellbronze',8)
 # A small original lyre-shaped inlay, plus hinge rail.
 for d in [-1,1]:
  pts=[(.037*d,-.968,.902),(.029*d,-.968,.89),(.036*d,-.968,.861),(.031*d,-.968,.843),(.008*d,-.968,.833),(0,-.968,.833)]
  strand(b,pts,[.0036,.004,.005,.004,.003,.002],'bellbronze',8)
 b.beam((-.032,-.969,.892),(.032,-.969,.892),.003,'bellbronze')
 for j in range(-2,3):b.cyl(j*.0091,-.969,.842,.0011,.051,'bellbronze',5)
 b.block(0,-.969,.83,.047,.004,.005,'bellbronze')
 ob=emit(b,'键盘与红呢','从低音 A 起逐键装配，分开五十二枚白键和三十六枚黑键',ms=8)
 ob['白键']=52;ob['黑键']=36
 b=Mesh()
 # Spruce soundboard and two fans at different heights, with cast structural ribs.
 for k in range(18):
  xx=-.62+k*.073
  xsect=inner.intersection(LineString([(xx,-.792),(xx,1.867)]))
  if xsect.length>.1:
   pts=list(xsect.coords)
   b.beam((*pts[0],.767),(*pts[-1],.767),.005,'hickory',.004)
 b.block(0,-.696,.766,1.341,.214,.051,'brassplate')
 b.block(0,-.591,.81,1.327,.024,.018,'cordfelt')
 for k in [-.649,-.33,-.043,.313,.617]:
  foot=(k,-.694,.854);tip=(k*.582-.198,1.351-max(k+.184,.0)*1.483,.856)
  b.beam(foot,tip,.053,'brassplate',.073);b.beam((*foot[:2],.891),(*tip[:2],.891),.039,'bellbronze',.008)
  for x,y,z in [foot,tip]:
   b.cyl(x,y,.761,.044,.135,'brassplate',16)
   b.cyl(x,y,.893,.021,.012,'bellbronze',8)
   b.cyl(x,y,.905,.012,.007,'bronzerim',6)
 count_string=0
 for j in range(88):
  u=j/87;xx=-.594+1.19*u
  h=.843 if j<22 else .826
  yy=max(-.324,1.365-1.628*(u**1.36))
  v=xx*.697-.173
  if j<22:v+=.231-.198*u
  cnt=1 if j<9 else 2 if j<26 else 3
  for k in range(cnt):
   dx=(k-(cnt-1)*.5)*.00331;x=xx+dx
   radius=.00131 if j<13 else .00071
   b.tube((x,-.624,h),(v+dx,yy,h),radius,'wirebronze' if j<23 else 'silver',5)
   b.cyl(x,-.65-.025*k,.803,.004,.046,'silver',7)
   b.tube((x,-.65-.025*k,.841),(x,-.624,h),radius,'wirebronze',5)
   b.cyl(v+dx,yy,.781,.0029,h-.765,'wirebronze',7)
   count_string+=1
  b.block(v,yy,.764,.017,.043,h-.765,'hickory')
  if j<67:
   b.block(xx,-.401,.842,.011,.096,.014,'cordfelt')
   b.block(xx,-.4,.856,.011,.09,.023,'keysebony')
 ob=emit(b,'音板与弦列','固定音板、交叠的高低音弦、弦钉和止音毡',ms=7)
 ob['模型弦数']=count_string
 b=Mesh()
 # Split lid on brass hinges. The support ends on the exact tilted underside.
 tilt=.533;pin=(-.77,.0,.983)
 j=len(b.v)
 cap=outline.buffer(.014,quad_segs=6).intersection(box(-1,-.871,1.,2.))
 b.extrude(cap,.983,.042,black)
 b.extrude(cap.buffer(-.006),1.024,.004,black)
 b.extrude(cap-cap.buffer(-.009),.979,.006,'keysebony')
 b.block(-.007,-.836,1.021,1.543,.007,.008,'bellbronze')
 b.block(.528,.264,.975,.052,.067,.014,'bellbronze')
 tilted(b,j,pin,'Y',-tilt)
 arm=(pin[0]+(.528-pin[0])*cos(tilt),.264,pin[2]+(.528-pin[0])*sin(tilt))
 foot=(.683,.249,.925)
 b.block(.688,.249,.909,.093,.084,.039,'bellbronze')
 b.tube(foot,arm,.016,black,14,.013)
 b.sphere(*arm,.018,.019,.019,'bellbronze',10,6)
 for y in [-.727,-.095,.598,1.162]:
  b.tube((-.769,y-.071,.98),(-.769,y+.071,.98),.011,'bellbronze',12)
  b.block(-.766,y,.949,.014,.151,.031,'bellbronze')
 b.block(.0,-.907,.974,1.533,.079,.026,black)
 # Three pedals on a lyre with two braces.
 for x in [-.076,.076]:
  b.block(x,-.618,.118,.048,.066,.553,black)
  b.tube((x,-.61,.123),(x,.034,.648),.014,black,9)
  b.cyl(x,-.615,.567,.051,.015,'bellbronze',10)
 softbox(b,0,-.611,.071,.248,.148,.073,black,.009)
 for x in [-.079,0,.079]:
  b.beam((x,-.621,.104),(x,-.826,.073),.033,'bellbronze',.021)
  b.sphere(x,-.832,.072,.024,.056,.013,'bellbronze',14,6)
  b.cyl(x,-.564,.101,.004,.557,'wirebronze',6)
 emit(b,'翻起的琴盖与踏板','沿铰链抬起琴盖，校准支杆末端和三个踏板的落点')
 b=Mesh()
 softbox(b,0,-1.716,.429,.785,.373,.087,'benchcloth',.018)
 softbox(b,0,-1.716,.387,.79,.375,.049,black,.011)
 for u in [-.321,.321]:
  for v in [-.113,.113]:
   b.cyl(u,-1.716+v,0,.024,.409,black,12,.039)
   b.cyl(u,-1.716+v,.012,.027,.014,'bronzerim',12)
 for k in range(6):
  x=(k-2.5)*.12
  for i in [0,1]:b.sphere(x,-1.792+i*.146,.515,.011,.011,.003,black,8,4)
 for sg in [-1,1]:b.tube((.374*sg,-1.716,.423),(.423*sg,-1.716,.423),.033,black,13)
 lightarray('音乐厅 · 琴面光',(20.146,25.221,8.724),(24.69,28.116,1.891),3.176,387,(1,.935,.826),group=g)
 lightarray('音乐厅 · 背光',(27.982,31.17,6.166),(24.67,27.98,1.998),.946,161,(1,.902,.83),'RECTANGLE',2.172,group=g)
 emit(b,'琴凳与补光','安放琴凳，打开一束侧后方轮廓光',True,9)

