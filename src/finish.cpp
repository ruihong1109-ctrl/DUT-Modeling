// Luma-dependent colour transforms and low-amplitude temporal noise reduction.
// All source centres are independently rendered Cycles frames, never synthesized.
// Neighbours have been mapped to the shutter-centre grid. Disagreements are rejected.
#include <cmath>
#include <cstdint>
#include <algorithm>
using namespace std;
using Byte=uint8_t;
inline float luma(const Byte* x) {return .2126f*x[2]+.7152f*x[1]+.0722f*x[0];}
inline float trust(const Byte* p,const Byte* q,float l0) {
 float y=luma(q);
 float d=y-l0,dr=q[2]-p[2]-d,db=q[0]-p[0]-d;
 float delta=d*d+.255f*(dr*dr+db*db);
 // Soft falloff keeps stationary, fine-grained light changes from strobing;
 // a 22-code edge has less than one percent influence on the result.
 float x=max(.0f,1.f-delta*.001971f);
 return .227f*x*x;
}
inline float sat(float v){return min(1.f,max(0.f,v));}
inline Byte softlimit(float v) {
 float u=v>238.f ? 238.f+(v-238.f)/(1.f+.0267f*(v-238.f)) : v;
 return (Byte)min(255.f,max(1.f,u+.5f));
}
extern "C" void colour(const Byte* p,const Byte* left,const Byte* right,const float* tone,const float* light,const float* smooth,const float* shade,const float* params,Byte* out,int count){
 float warmth=params[0],cool=params[1],sat0=params[2],vign=params[3],bloom=params[4],contrast=params[5],mix=params[6];
 for(int i=0;i<count;i++){
  int k=3*i;const Byte*q=p+k;
  float w0=0,w1=0;
  float y0=luma(q);
  if(left)w0=mix*trust(q,left+k,y0);
  if(right)w1=mix*trust(q,right+k,y0);
  float B=q[0],G=q[1],R=q[2];
  if(left){B+=w0*(left[k]-q[0]);G+=w0*(left[k+1]-q[1]);R+=w0*(left[k+2]-q[2]);}
  if(right){B+=w1*(right[k]-q[0]);G+=w1*(right[k+1]-q[1]);R+=w1*(right[k+2]-q[2]);}
  float y=.2126f*R+.7152f*G+.0722f*B;
  float grey=tone[std::min(4080,int(y*16.f+.5f))];
  float ad=std::clamp(y-smooth[i],-40.f,40.f);
  float r=R-y,g=G-y,b=B-y;
  float sh=sat(1.f-y*.00763f),hi=sat((y-102.f)*.00742f);
  float satcoef=sat0*(1.0f-.055f*sh-.077f*hi);
  // Ease into the highlights and keep chroma away from clipped shadows.
  satcoef*=std::min(1.065f,(grey+12.f)/(y+10.f));
  float amplitude=max(abs(r),max(abs(g),abs(b)));
  satcoef*=1.f-.072f*sat((amplitude-60.f)*.014f);
  float flare=light[i]*bloom;
  float L=grey+contrast*ad;
  float z=1.f-vign*shade[i];
  float warm=warmth*(hi*.82f+.273f);
  float cold=cool*sh*sh;
  float m=flare*(.309f+.691f*(1.f-hi));
  float red=L+r*satcoef+warm-cold*.933f+1.092f*m;
  float grn=L+g*satcoef+warm*.064f+cold*.335f+m;
  float blu=L+b*satcoef-warm*.743f+cold*1.117f+.875f*m;
  out[k]=softlimit(z*blu);out[k+1]=softlimit(z*grn);out[k+2]=softlimit(z*red);
 }
}
extern "C" void overlay(Byte*target,const Byte*ink,const Byte*alpha,const float*shadows,float fade,int width,int height,int pitch){
 for(int y=0;y<height;y++){
  for(int x=0;x<width;x++){
   int a=y*width+x;
   int k=3*a;
   int q=y*pitch+3*x;
   float text=alpha[a]*(fade/255.f);
   float multi=1.f-shadows[a]*fade;
   for(int c=0;c<3;c++){
    float base=(target[q+c]-6.f)*multi+6.f;
    float val=base+text*(ink[k+c]-base);
    target[q+c]=(Byte)std::clamp(val+.5f,0.f,255.f);
   }
  }
 }
}

