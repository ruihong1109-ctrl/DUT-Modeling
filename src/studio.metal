#include <metal_stdlib>
using namespace metal;
struct View {
 float4 eye;        // xyz eye, w near
 float4 fwd;        // xyz forward, w world units / half screen
 float4 side;       // xyz right, w cot(horizontal)
 float4 up;         // xyz vertical, w cot(vertical)
 float4 sun;        // xyz sun, w 1/orthographic radius
 float4 sx;         // xyz horizontal on light plane, w 1 / texture resolution
 float4 sy;         // xyz vertical on light plane, w amount
 float4 center;     // xyz shadow centre, w stage zoom
 float4 size;       // xy resolution, z progress of current operation, w mode
};
struct Instance { float4 a; float4 b; float4 c; float4 data; };
struct Pt { packed_float3 pos; uint n; };
struct VOut {
 float4 pos [[position]];
 float3 local;
 float3 normal;
 half3 col [[flat]];
 half2 flag [[flat]];
};
inline float3 globalPos(float3 p, Instance x) {
 float4 v=float4(p,1);
 return float3(dot(v,x.a),dot(v,x.b),dot(v,x.c));
}
inline float3 decode(uint n,Instance x) {
 float3 v=float3(int(n<<22)>>22,int(n<<12)>>22,int(n<<2)>>22);
 v*=x.data.xyz;
 return normalize(float3(dot(v,x.a.xyz),dot(v,x.b.xyz),dot(v,x.c.xyz))+1.e-7);
}
inline float3 lightpos(float3 p,constant View &cam){
 float3 q=(p-cam.center.xyz)*cam.sun.w;
 return float3(dot(q,cam.sx.xyz),dot(q,cam.sy.xyz),.5+.096*dot(q,cam.sun.xyz));
}
vertex VOut draw3d(uint id [[vertex_id]],uint which [[instance_id]],constant View &cam [[buffer(0)]],
 device const Pt *vert [[buffer(1)]],device const uint4 *face [[buffer(2)]],device const Instance* inst [[buffer(3)]]) {
 uint4 tri=face[id/3];Pt point=vert[tri[id%3]];Instance m=inst[which];
 VOut o;
 float3 p=globalPos(point.pos,m);
 float3 v=p-cam.eye.xyz;
 o.pos=float4(dot(v,cam.side.xyz)*cam.side.w,dot(v,cam.up.xyz)*cam.up.w,cam.eye.w,dot(v,cam.fwd.xyz));
 o.local=v;
 o.normal=(tri.w>>24)&1 ? decode(point.n,m):float3(0);
 o.col=half3(tri.w&255,(tri.w>>8)&255,(tri.w>>16)&255)*(1.h/255.h);
 o.flag=half2(half((tri.w>>24)&1),half(m.data.w));
 return o;
}
vertex float4 shade3d(uint id [[vertex_id]],uint which [[instance_id]],constant View &cam [[buffer(0)]],
 device const Pt *vert [[buffer(1)]],device const uint4 *face [[buffer(2)]],device const Instance* inst [[buffer(3)]]) {
 uint4 tri=face[id/3];
 float3 p=globalPos(vert[tri[id%3]].pos,inst[which]);
 return float4(lightpos(p,cam),1.f);
}
inline float shadepct(float3 p,constant View &cam,depth2d<float> shadow,float nl){
 if(cam.sy.w==0)return 1.f;
 float3 q=lightpos(p,cam);
 float2 uv=q.xy*float2(.5,-.5)+float2(.5);
 float fade=1.-smoothstep(.882,.999,max(abs(q.x),abs(q.y)));
 float bias=(.033+.121*sqrt(max(.0,1.-nl*nl)))*cam.sx.w;
 constexpr sampler test(coord::normalized,address::clamp_to_edge,filter::linear,compare_func::greater_equal);
 float lit=.0;
 for(int j=-1;j<=1;++j)for(int i=-1;i<=1;++i)
  lit+=shadow.sample_compare(test,uv+float2(i,j)*cam.sx.w*1.21f,q.z+bias);
 return 1.-(1.-lit*.111111)*fade*cam.sy.w;
}
struct GOut {half4 color [[color(0)]];float z [[color(1)]];};
fragment GOut surface(VOut i [[stage_in]],constant View &cam [[buffer(0)]],depth2d<float> shadow [[texture(0)]]) {
 float3 vd=-normalize(i.local);
 float3 n=normalize(cross(dfdy(i.local),dfdx(i.local))+float3(0,0,1.e-12));
 if (i.flag.x>.5h)n=normalize(i.normal+float3(0,0,1.e-9));
 if(dot(n,vd)<0)n=-n;
 float k=dot(n,cam.sun.xyz);
 float key=max(0.f,k);
 float lit=shadepct(i.local+cam.eye.xyz,cam,shadow,key);
 float edge=powr(max(.0,1.-min(1.,dot(n,vd))),3.);
 float sky=clamp(.47+.49*n.z,.04,1.);
 float wrap=.5+.5*dot(n,normalize(-.7*cam.side.xyz+float3(0,0,.74)));
 float3 alb=float3(i.col);
 alb=mix(alb,float3(.69,.76,.809),.137);
 float3 f=(.43+.254*sky+.112*wrap)*float3(.949,.998,1.059);
 f+=(.457*key*lit+.031*lit)*float3(1.048,.997,.934);
 float3 c=alb*f;
 float3 l=normalize(cam.sun.xyz+vd);
 c+=.062*lit*powr(max(dot(l,n),0.),24.)+.051*edge;
 float newness=clamp(float(i.flag.y),.0,1.);
 c=mix(c,c*float3(1.09,1.011,.941)+float3(.106,.052,.011),newness);
 c=mix(c,float3(.644,.739,.801),smoothstep(1.38f,6.f,length(i.local)/max(cam.fwd.w,.002f))*.32f);
 GOut o;o.color=half4(half3(min(c,float3(.996))),half(newness));o.z=i.pos.z;
 return o;
}
vertex float4 screen(uint id [[vertex_id]]){
 float x=float(id==2)*4.-1.;float y=float(id==1)*4.-1.;
 return float4(x,y,0,1);
}
inline float ht(texture2d<float> image,int2 p,int2 sz){
 return image.read(uint2(clamp(p,int2(0),sz-int2(1)))).x;
}
inline float2 pairdepth(float z,float a,float b,float pixels) {
 float l=(a-z)/max(1.e-9f,z)*pixels;
 float r=(b-z)/max(1.e-9f,z)*pixels;
 return float2(l,r);
}
inline float shadeAO(float2 pair,float radius){
 float2 r=clamp(pair/radius,-2.5,2.5);
 float shadow=max(.0,(r.x+r.y)*.5-.038);
 float falloff=1.-smoothstep(1.3,7.,max(abs(pair.x),abs(pair.y))/radius);
 return clamp(shadow,.0,1.)*falloff;
}
fragment half4 finish(float4 frag [[position]],constant View &cam [[buffer(0)]],
 texture2d<half> color [[texture(0)]],texture2d<float> depth [[texture(1)]]){
 int2 p=int2(frag.xy);int2 sz=int2(cam.size.xy);
 float2 uv=frag.xy/cam.size.xy;
 float z=depth.read(uint2(p)).x;
 half4 cl=color.read(uint2(p));
 float3 rgb=float3(cl.xyz);
 float px=cam.size.x*cam.side.w*.5;
 // A workbench horizon and a scale grid through the origin on the empty scene.
 float2 xy=(uv-.5)*float2(2.,-2.);
 float3 dir=cam.fwd.xyz+cam.side.xyz*(xy.x/cam.side.w)+cam.up.xyz*(xy.y/cam.up.w);
 float dist=(-cam.eye.z)/min(-.0001,dir.z);
 float2 gp=(cam.eye.xy+dist*dir.xy)*cam.center.w;
 float2 dd=max(fwidth(gp),float2(.00001));
 if(z<1.e-12){
  rgb=mix(float3(.103,.158,.216),float3(.285,.363,.433),sqrt(clamp(uv.y,.0,1.)));
  if(dir.z<-.0001 && dist>0.){
   float2 line=abs(fract(gp+.5)-.5)/dd;
   float2 major=abs(fract(.2*gp+.5)-.5)/(.2*dd);
   float grid=.064*(1.-smoothstep(.06,.891,min(line.x,line.y)))+.047*(1.-smoothstep(.07,1.05,min(major.x,major.y)));
   grid*=smoothstep(.0,.77,-dir.z);
   rgb+=grid;
  }
 }else{
  float ao=.0;float ridge=.0;
  constexpr int2 dirs[6]={int2(1,0),int2(0,1),int2(1,1),int2(1,-1),int2(2,1),int2(-1,2)};
  for(int k=0;k<6;++k){
   int2 step=dirs[k];
   float r=length(float2(step));
   float2 pair=pairdepth(z,ht(depth,p+step,sz),ht(depth,p-step,sz),px);
   ao+=shadeAO(pair,r);
   ridge+=shadeAO(-pair,r);
   step*=3;ao+=shadeAO(pairdepth(z,ht(depth,p+step,sz),ht(depth,p-step,sz),px),r*3.);
   step*=3;ao+=.74*shadeAO(pairdepth(z,ht(depth,p+step,sz),ht(depth,p-step,sz),px),r*9.);
  }
  rgb*=1.-.043*ao;
  rgb+=.013*ridge;
  if(cl.w>.02h){
   float rim=.0;
   for(int j=0;j<4;++j){
    int2 q=clamp(p+dirs[j],int2(0),sz-int2(1));
    rim+=max(.0,float(cl.w)-float(color.read(uint2(q)).w));
   }
   rgb=mix(rgb,float3(1.,.79,.402),.59*min(1.,rim));
  }
 }
 rgb*=1.-.046*dot(xy,xy);
 return half4(half3(clamp(rgb,0.,1.)),1.h);
}

