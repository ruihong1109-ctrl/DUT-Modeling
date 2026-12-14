// Offline viewer for the per-step Blender mesh stream. No application window.
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#import <simd/simd.h>
#include <vector>
#include <chrono>
#include <string>
#include <cmath>
#include <algorithm>
#include <numeric>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
#include <stdexcept>
using namespace std;
using namespace simd;
using U=uint32_t;
struct Metadata {U nm,no,nf,w,h,aa,shadow,format;};
struct Block {uint64_t offset;U nvertex,nface;float lo[3],hi[3];};
struct Source {U mid,first,last,flags;float m[12];};
struct Key {U step,ch,flags,source;float eye[3],at[3],focal,amount,clip,spacing;};
struct View {float4 eye,fwd,side,up,sun,sx,sy,center,size;};
struct Instance {float4 a,b,c,data;};
struct Bound {float3 c,h;Instance instance;};
struct Packet {U mid,start,count;};
static_assert(sizeof(Metadata)==32 && sizeof(Block)==40 && sizeof(Source)==64 && sizeof(Key)==56 && sizeof(View)==144);
inline float3 vec(const float *a){return {a[0],a[1],a[2]};}
inline float4 with(float3 a,float w) {return {a.x,a.y,a.z,w};}
template <typename T>void take(FILE *f,T*p,size_t n){if(fread(p,sizeof(T),n,f)!=n)throw runtime_error("Could not read the complete job file");}
inline Bound compute(const Source&o,const Block&b) {
 float3 lo=vec(b.lo),hi=vec(b.hi);
 float3 mid=(lo+hi)*.5f,sz=(hi-lo)*.5f;
 Instance v={with(vec(o.m),o.m[3]),with(vec(o.m+4),o.m[7]),with(vec(o.m+8),o.m[11]),{0,0,0,0}};
 float3 c,h,n;
 for(int i=0;i<3;i++) {
  float3 row=vec(o.m+4*i);
  c[i]=dot(mid,row)+o.m[4*i+3];h[i]=dot(simd_abs(row),sz);
  n[i]=1.f/std::max(1.e-10f,o.m[i]*o.m[i]+o.m[i+4]*o.m[i+4]+o.m[i+8]*o.m[i+8]);
 }
 v.data=with(n,0);
 return {c,h,v};
}
View viewpoint(const Metadata &meta,const Key& f){
 float3 p=vec(f.eye),c=vec(f.at),v=normalize(c-p),r=normalize(cross(v,float3{0.f,0.f,1.f})),up=cross(r,v);
 float3 sun=normalize(float3{-.576,-.53,.707});
 if(f.flags&2)sun=normalize(.82f*up-.48f*r-.43f*v);
 float3 sx=normalize(cross(float3{0.f,0.f,1.f},sun)),sy=cross(sun,sx);
 float foc=f.focal/18.f,span=length(c-p)/foc;
 float radius=span*1.559f;
 return {with(p,f.clip),with(v,span),with(r,foc),with(up,foc*(float)meta.w/meta.h),
         with(sun,1.f/radius),with(sx,1.f/meta.shadow),with(sy,(f.flags&1)?.0f:.928f),with(c,1.f/f.spacing),
         {(float)meta.w,(float)meta.h,f.amount,(float)f.flags}};
}
struct Clip {
 float3 norm[5];float3 absn[5];
 Clip(const View&v){
  norm[0]=v.fwd.xyz;
  norm[1]=v.fwd.xyz+v.side.xyz*v.side.w;norm[2]=v.fwd.xyz-v.side.xyz*v.side.w;
  norm[3]=v.fwd.xyz+v.up.xyz*v.up.w;norm[4]=v.fwd.xyz-v.up.xyz*v.up.w;
  for(int j=0;j<5;j++)absn[j]=simd_abs(norm[j]);
 }
 bool visible(const View&v,const Bound& o,U nface)const {
  float3 delta=o.c-v.eye.xyz;
  float z=dot(delta,norm[0]);
  float radius=dot(o.h,absn[0]);
  if(z+radius<v.eye.w)return false;
  if(((U)v.size.w &8u) && z-radius>std::max(v.fwd.w*6.45f,16.f))return false;
  if(z-radius>v.fwd.w*13.1f && simd_reduce_max(o.h)<.38f*v.fwd.w)return false;
  float screen=simd_reduce_max(o.h)*v.side.w*v.size.x;
  if(screen<(z-radius)*(.74f+(nface>9000?1.5f:.0f)))return false;
  for(int i=1;i<5;i++)if(dot(delta,norm[i])+dot(o.h,absn[i])<-.0001f)return false;
  return true;
 }
 bool casts(const View&v,const Bound&o,U nface)const{
  if(v.sy.w<=0)return false;
  float3 delta=o.c-v.center.xyz;
  float radius=1.f/v.sun.w;
  if(simd_reduce_max(o.h)<radius*v.sx.w*(nface>4000?2.6f:.68f))return false;
  if(abs(dot(v.sx.xyz,delta))>radius+dot(simd_abs(v.sx.xyz),o.h))return false;
  if(abs(dot(v.sy.xyz,delta))>radius+dot(simd_abs(v.sy.xyz),o.h))return false;
  return abs(dot(v.sun.xyz,delta))<radius*4.9f+dot(simd_abs(v.sun.xyz),o.h);
 }
};
struct Draw {
 vector<Packet> calls;
 vector<Instance> instances;
 uint64_t tri=0;
 void clear(){calls.clear();instances.clear();tri=0;}
 void push(Instance q,U which,U faces,float accent){
  if(calls.empty()||calls.back().mid!=which)calls.push_back({which,(U)instances.size(),0});
  q.data.w=accent;instances.push_back(q);calls.back().count++;tri+=faces;
 }
};
struct Config {
 Metadata meta;
 vector<Block> meshes;vector<Source> objects;vector<Key> frames;vector<Bound> bounds;
 vector<U> order;
 string bin;
 Config(const string&root,const string&job):bin(root+"/geometry.bin") {
  FILE *f=fopen(job.c_str(),"rb");if(!f) throw runtime_error("No scene description");
  take(f,&meta,1);
  auto& a=meta;
  if(a.nm>500000||a.no>3000000||a.nf>1000000||a.w>9000||a.h>9000)throw runtime_error("Invalid range");
  meshes.resize(a.nm);objects.resize(a.no);frames.resize(a.nf);
  take(f,meshes.data(),a.nm);take(f,objects.data(),a.no);take(f,frames.data(),a.nf);
  fclose(f);
  for(auto& obj:objects)bounds.emplace_back(compute(obj,meshes.at(obj.mid)));
  order.resize(a.no);iota(order.begin(),order.end(),0);
  stable_sort(order.begin(),order.end(),[this](U a,U b){return objects[a].mid<objects[b].mid;});
  fprintf(stderr,"STUDIO  %u blocks, %u objects, %u frames, %ux%u @ %ux\n",a.nm,a.no,a.nf,a.w,a.h,a.aa);
 }
 void prepare(const View &v,const Key &f,Draw&objectsToDraw,Draw&shadow){
  Clip planes(v);objectsToDraw.clear();shadow.clear();
  for(auto i:order) {
   const Source&o=objects[i];
   if(f.step<o.first||f.step>=o.last)continue;
   // Spring, summer or autumn. A section may also isolate one scene group.
   if(!(o.flags & f.flags & 0x700u))continue;
   if((f.flags>>16) && (o.flags>>16)!=0 && (f.flags>>16)!=(o.flags>>16))continue;
   auto& b=bounds[i];
   U face=meshes[o.mid].nface;
   if(planes.visible(v,b,face))
    objectsToDraw.push(b.instance,o.mid,face,o.first==f.step?f.amount:0.f);
   if(planes.casts(v,b,face))
    shadow.push(b.instance,o.mid,face,0.f);
  }
 }
};
id<MTLTexture> target(id<MTLDevice> dev,NSUInteger w,NSUInteger h,MTLPixelFormat fmt,U n=1,bool cpu=false,bool sampled=true) {
 MTLTextureDescriptor *d=[MTLTextureDescriptor texture2DDescriptorWithPixelFormat:fmt width:w height:h mipmapped:NO];
 d.textureType=n>1?MTLTextureType2DMultisample:MTLTextureType2D;
 d.sampleCount=n;
 d.usage=MTLTextureUsageRenderTarget;
 if(sampled)d.usage|=MTLTextureUsageShaderRead;
 d.storageMode=cpu?MTLStorageModeShared:MTLStorageModePrivate;
 auto out=[dev newTextureWithDescriptor:d];if(!out)throw runtime_error("Cannot allocate render target");return out;
}
id<MTLRenderPipelineState> pipe3d(id<MTLDevice> device,id<MTLLibrary> lib,int i,int samples){
 MTLRenderPipelineDescriptor *d=[MTLRenderPipelineDescriptor new];
 d.vertexFunction=[lib newFunctionWithName:i==0?@"shade3d":i==1?@"draw3d":@"screen"];
 if(i!=0){
  d.fragmentFunction=[lib newFunctionWithName:i==1?@"surface":@"finish"];
  d.colorAttachments[0].pixelFormat=MTLPixelFormatBGRA8Unorm;
 }
 if(i==1)d.colorAttachments[1].pixelFormat=MTLPixelFormatR32Float;
 if(i!=2)d.depthAttachmentPixelFormat=MTLPixelFormatDepth32Float;
 d.rasterSampleCount=i==1?samples:1;
 NSError *err=nil;auto p=[device newRenderPipelineStateWithDescriptor:d error:&err];
 if(!p){NSLog(@"pipeline error %@",err);throw runtime_error("pipeline");}
 return p;
}
void loadAttachment(MTLRenderPassColorAttachmentDescriptor *c,id<MTLTexture>a,id<MTLTexture>resolve=nil){
 c.texture=a;c.clearColor=MTLClearColorMake(0,0,0,0);c.loadAction=MTLLoadActionClear;
 if(resolve){c.resolveTexture=resolve;c.storeAction=MTLStoreActionMultisampleResolve;}
 else c.storeAction=MTLStoreActionStore;
}
void loadDepth(MTLRenderPassDepthAttachmentDescriptor*c,id<MTLTexture>a,bool keep){
 c.texture=a;c.clearDepth=0;c.loadAction=MTLLoadActionClear;c.storeAction=keep?MTLStoreActionStore:MTLStoreActionDontCare;
}
void encode(id<MTLRenderCommandEncoder> cmd,const View &v,const Draw &q,const Config &cfg,id<MTLBuffer> geometry,id<MTLDevice> dev) {
 if(q.calls.empty())return;
 [cmd setVertexBytes:&v length:sizeof(v) atIndex:0];
 [cmd setVertexBuffer:geometry offset:0 atIndex:1];
 [cmd setVertexBuffer:geometry offset:0 atIndex:2];
 auto buf=[dev newBufferWithBytes:q.instances.data() length:sizeof(Instance)*q.instances.size() options:MTLResourceStorageModeShared];
 [cmd setVertexBuffer:buf offset:0 atIndex:3];
 [cmd setCullMode:MTLCullModeNone];
 for(auto &p:q.calls) {
  auto& b=cfg.meshes[p.mid];
  [cmd setVertexBufferOffset:b.offset atIndex:1];
  [cmd setVertexBufferOffset:b.offset+16ull*b.nvertex atIndex:2];
  [cmd setVertexBufferOffset:sizeof(Instance)*p.start atIndex:3];
  [cmd drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:0 vertexCount:3ull*b.nface instanceCount:p.count];
 }
}
int main(int argc,const char**argv) {
 @autoreleasepool {
  if(argc<2)return 2;
  auto dev=MTLCreateSystemDefaultDevice();if(!dev)return 3;
  NSError *err=nil;
  NSString *shader=[NSString stringWithContentsOfFile:@"src/studio.metal" encoding:NSUTF8StringEncoding error:&err];
  auto lib=[dev newLibraryWithSource:shader options:nil error:&err];
  if(!lib){NSLog(@"shader error %@",err);return 4;}
  fprintf(stderr,"Device: %s  max buffer %zu MB\n",dev.name.UTF8String,(size_t)[dev maxBufferLength]/1048576);
  if(argc<3)return 0;
  try {
   Config cfg(argv[1],argv[2]);auto m=cfg.meta;
   auto queue=[dev newCommandQueue];U n=m.aa,W=m.w,H=m.h;
   auto ps=pipe3d(dev,lib,0,n),pg=pipe3d(dev,lib,1,n),pc=pipe3d(dev,lib,2,n);
   auto dep=[MTLDepthStencilDescriptor new];dep.depthWriteEnabled=YES;dep.depthCompareFunction=MTLCompareFunctionGreater;
   auto closer=[dev newDepthStencilStateWithDescriptor:dep];
   id<MTLTexture> shadow=target(dev,m.shadow,m.shadow,MTLPixelFormatDepth32Float);
   id<MTLTexture> output=target(dev,W,H,MTLPixelFormatBGRA8Unorm,1,true);
   id<MTLTexture> depth=target(dev,W,H,MTLPixelFormatDepth32Float,n,false,false);
   auto base=target(dev,W,H,MTLPixelFormatBGRA8Unorm);
   auto invz=target(dev,W,H,MTLPixelFormatR32Float);
   id<MTLTexture> cAA=n>1?target(dev,W,H,MTLPixelFormatBGRA8Unorm,n,false,false):nil;
   id<MTLTexture> zAA=n>1?target(dev,W,H,MTLPixelFormatR32Float,n,false,false):nil;
   int fd=open(cfg.bin.c_str(),O_RDONLY);
   if(fd<0)throw runtime_error("Cannot open geometry stream");
   struct stat st;fstat(fd,&st);
   size_t span=(st.st_size+getpagesize()-1)&~(getpagesize()-1);
   if(span>[dev maxBufferLength])throw runtime_error("Geometry block too large");
   void* mapped=mmap(nullptr,span,PROT_READ|PROT_WRITE,MAP_PRIVATE,fd,0);
   if(mapped==MAP_FAILED)throw runtime_error("Cannot map geometry");
   close(fd);
   auto geo=[dev newBufferWithBytesNoCopy:mapped length:span options:MTLResourceStorageModeShared deallocator:^(void*ptr,NSUInteger len){munmap(ptr,len);}];
   if(!geo)throw runtime_error("Memory-mapped GPU geometry unavailable");
   Draw primary,casters;
   auto t0=chrono::steady_clock::now();
   vector<unsigned char> image(W*H*4);
   for(U j=0;j<m.nf;++j) @autoreleasepool {
    auto t1=chrono::steady_clock::now();
    const Key &f=cfg.frames[j];View v=viewpoint(m,f);cfg.prepare(v,f,primary,casters);
    id<MTLCommandBuffer> cb=[queue commandBuffer];
    MTLRenderPassDescriptor *a=[MTLRenderPassDescriptor renderPassDescriptor];
    loadDepth(a.depthAttachment,shadow,true);
    id<MTLRenderCommandEncoder> cs=[cb renderCommandEncoderWithDescriptor:a];[cs setRenderPipelineState:ps];[cs setDepthStencilState:closer];
    encode(cs,v,casters,cfg,geo,dev);[cs endEncoding];
    MTLRenderPassDescriptor *g=[MTLRenderPassDescriptor renderPassDescriptor];
    loadDepth(g.depthAttachment,depth,false);
    if(n>1){loadAttachment(g.colorAttachments[0],cAA,base);loadAttachment(g.colorAttachments[1],zAA,invz);}
    else{loadAttachment(g.colorAttachments[0],base);loadAttachment(g.colorAttachments[1],invz);}
    id<MTLRenderCommandEncoder> cg=[cb renderCommandEncoderWithDescriptor:g];
    [cg setRenderPipelineState:pg];[cg setDepthStencilState:closer];
    [cg setFragmentTexture:shadow atIndex:0];[cg setFragmentBytes:&v length:sizeof(v) atIndex:0];
    encode(cg,v,primary,cfg,geo,dev);[cg endEncoding];
    MTLRenderPassDescriptor *b=[MTLRenderPassDescriptor renderPassDescriptor];
    loadAttachment(b.colorAttachments[0],output);
    id<MTLRenderCommandEncoder> cc=[cb renderCommandEncoderWithDescriptor:b];
    [cc setRenderPipelineState:pc];
    [cc setFragmentTexture:base atIndex:0];[cc setFragmentTexture:invz atIndex:1];[cc setFragmentBytes:&v length:sizeof(v) atIndex:0];
    [cc drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:0 vertexCount:3];[cc endEncoding];
    [cb commit];[cb waitUntilCompleted];
    if(cb.status!=MTLCommandBufferStatusCompleted){NSLog(@"Metal frame error %@",cb.error);return 5;}
    [output getBytes:image.data() bytesPerRow:W*4 fromRegion:MTLRegionMake2D(0,0,W,H) mipmapLevel:0];
    if(fwrite(image.data(),1,image.size(),stdout)!=image.size())return 8;
    if(m.nf<60||j%30==0||j+1==m.nf){
     auto now=chrono::steady_clock::now();
     fprintf(stderr,"frame %u ch %u step %u onscreen %zu, %.3f M + %.3f M, %.2f ms GPU, %.1f ms wall, %.2f fps\n",j,f.ch,f.step,primary.instances.size(),primary.tri*1e-6,casters.tri*1e-6,(cb.GPUEndTime-cb.GPUStartTime)*1.e3,chrono::duration<double>(now-t1).count()*1000.,(1.+j)/chrono::duration<double>(now-t0).count());
    }
   }
   fflush(stdout);
  }catch(const exception &e){fprintf(stderr,"ERROR %s\n",e.what());return 7;}
 }
 return 0;
}
