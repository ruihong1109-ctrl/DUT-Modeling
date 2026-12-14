// Geometry reports over the untouched modelling archive. C++17, single-threaded.
#include <algorithm>
#include <array>
#include <vector>
#include <cmath>
#include <cstdint>
#include <limits>
#include <unordered_map>
#include <cstdio>
using namespace std;
struct P { double x,y,z;
 P operator+(const P&r)const{return{x+r.x,y+r.y,z+r.z};}
 P operator-(const P&r)const{return{x-r.x,y-r.y,z-r.z};}
 P operator*(double f)const{return{x*f,y*f,z*f};}
 P lo(P r)const{return{min(x,r.x),min(y,r.y),min(z,r.z)};}
 P hi(P r)const{return{max(x,r.x),max(y,r.y),max(z,r.z)};}
};
static inline P cr(P a,P b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static inline double dot(P a,P b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline double square(P p){return dot(p,p);}
struct B {P lo{1.e16,1.e16,1.e16};P hi{-1.e16,-1.e16,-1.e16};
 void include(P p){lo=lo.lo(p);hi=hi.hi(p);}
 bool touch(const B&b,double r=0.)const{
  return b.hi.x+r>=lo.x&&b.lo.x-r<=hi.x&&b.hi.y+r>=lo.y&&b.lo.y-r<=hi.y&&b.hi.z+r>=lo.z&&b.lo.z-r<=hi.z;
 }
 bool touch2(const B&b)const{return b.hi.x>=lo.x&&b.lo.x<=hi.x&&b.hi.y>=lo.y&&b.lo.y<=hi.y;}
};
struct Face{uint32_t i,j,k,material;};
struct Pt{float x,y,z;uint32_t normal;};
struct Mesh {uint64_t offset,vertices,triangles;};
struct Placement {double a[12];
 P move(Pt p)const{return{a[0]*p.x+a[1]*p.y+a[2]*p.z+a[3],a[4]*p.x+a[5]*p.y+a[6]*p.z+a[7],a[8]*p.x+a[9]*p.y+a[10]*p.z+a[11]};}
};
static double ptseg(P p,P a,P b){
 P ab=b-a;
 double u=clamp(dot(p-a,ab)/max(1.e-20,square(ab)),0.,1.);
 return square((p-a)-ab*u);
}
static double pttri(P p,P a,P b,P c){
 P ab=b-a,ac=c-a,bc=c-b,normal=cr(ab,ac);
 double n2=square(normal);
 if(n2>1.e-24&&dot(cr(ab,p-a),normal)>=0&&dot(cr(bc,p-b),normal)>=0&&dot(cr(a-c,p-c),normal)>=0)
  return pow(dot(p-a,normal),2)/n2;
 return min({ptseg(p,a,b),ptseg(p,b,c),ptseg(p,c,a)});
}
static double pierce(P p,P q,P a,P b,P c){
 P f=q-p,u=b-a,v=c-a;
 P xx=cr(f,v);
 double det=dot(u,xx);
 if(abs(det)<1.e-16)return -1.;
 double r=dot(p-a,xx)/det;
 if(r<0||r>1)return -1.;
 P y=cr(p-a,u);
 double s=dot(f,y)/det;
 if(s<0||r+s>1)return -1.;
 double h=dot(v,y)/det;
 return h>=0.&&h<=1.?h:-1.;
}
// prop[4]={minimum squared distance from lens,object ID, first crossing ID, frame fraction}
extern "C" long long safety(const char* raw,const Mesh* mes,const int* mid,const Placement* mat,const int* active,int count,const P* frame,int nframe,double radius,double* prop){
 vector<P> pos;vector<B> groups;
 const int tile=9;
 for(int f=0;f<nframe;f+=tile){
  B t;
  for(int j=f;j<=min(f+tile,nframe-1);j++)t.include(frame[j]);
  groups.push_back(t);
 }
 B sweep;for(int j=0;j<nframe;j++)sweep.include(frame[j]);
 double limit=radius*radius;
 long long narrow=0;
 for(int r=0;r<count;r++){
  int id=active[r];auto &m=mes[mid[id]];auto &tr=mat[id];
  auto vs=reinterpret_cast<const Pt*>(raw+m.offset);
  auto fs=reinterpret_cast<const Face*>(vs+m.vertices);
  pos.resize(m.vertices);
  B object;
  for(int k=0;k<m.vertices;k++){pos[k]=tr.move(vs[k]);object.include(pos[k]);}
  if(!sweep.touch(object,radius))continue;
  vector<int> in;
  for(int b=0;b<groups.size();b++)if(groups[b].touch(object,radius))in.push_back(b);
  for(int k=0;k<m.triangles;k++){
   const Face &ff=fs[k];P a=pos[ff.i],b=pos[ff.j],c=pos[ff.k];
   B tri{a.lo(b).lo(c),a.hi(b).hi(c)};
   if(!tri.touch(sweep,radius))continue;
   for(int g:in){
    if(!tri.touch(groups[g],radius))continue;
    for(int j=g*tile;j<min(nframe,(g+1)*tile);j++){
     int f=min(j+1,nframe-1);
     P p=frame[j],q=frame[f];B bb{p.lo(q),p.hi(q)};
     if(!bb.touch(tri,radius))continue;
     narrow++;
     double s=pttri(p,a,b,c);double*h=prop+4*j;
     if(s<limit && (h[0]<0 || s<h[0])){h[0]=s;h[1]=id;}
     if(j<nframe-1&&bb.touch(tri)&&h[2]<0){
      double hit=pierce(p,q,a,b,c);
      if(hit>=0.){h[2]=id;h[3]=hit;}
     }
    }
   }
  }
 }
 return narrow;
}
static long long cell(int a,int b){return (int64_t(a)+10000)*100000+int64_t(b)+10000;}
extern "C" long long support(const char*raw,const Mesh*mes,const int*mid,const Placement*mat,const int*active,int count,const P*roots,int nroot,double*prop){
 const double size=7.5;
 vector<P> pos;
 unordered_map<int64_t,vector<int>> bins;
 for(int n=0;n<nroot;n++){
  P v=roots[n];int x=int(floor(v.x/size)),y=int(floor(v.y/size));
  bins[cell(x,y)].push_back(n);
 }
 long long cycles=0;
 for(int r=0;r<count;r++){
  int id=active[r];auto &m=mes[mid[id]];auto &tr=mat[id];
  auto vs=reinterpret_cast<const Pt*>(raw+m.offset);
  auto fs=reinterpret_cast<const Face*>(vs+m.vertices);
  pos.resize(m.vertices);
  B object;
  for(int k=0;k<m.vertices;k++){pos[k]=tr.move(vs[k]);object.include(pos[k]);}
  bool skip=false;
  int u=int(floor(object.lo.x/size)),v=int(floor(object.hi.x/size)),w=int(floor(object.lo.y/size)),l=int(floor(object.hi.y/size));
  if(u==v&&w==l&&bins.find(cell(u,w))==bins.end())skip=true;
  if(skip)continue;
  for(int k=0;k<m.triangles;k++){
   const Face &ff=fs[k];P a=pos[ff.i],b=pos[ff.j],c=pos[ff.k];
   P ab=b-a,ac=c-a;P N=cr(ab,ac);
   if(abs(N.z)<1.e-11||abs(N.z)*4.<sqrt(N.x*N.x+N.y*N.y))continue;
   B tri{a.lo(b).lo(c),a.hi(b).hi(c)};
   int x1=int(floor(tri.lo.x/size)),x2=int(floor(tri.hi.x/size)),y1=int(floor(tri.lo.y/size)),y2=int(floor(tri.hi.y/size));
   for(int i=x1;i<=x2;i++)for(int j=y1;j<=y2;j++){
    auto p=bins.find(cell(i,j));if(p==bins.end())continue;
    for(int k:p->second){
     P root=roots[k];if(root.x<tri.lo.x||root.x>tri.hi.x||root.y<tri.lo.y||root.y>tri.hi.y)continue;
     P ad=root-a;cycles++;
     double aa=(ad.x*ac.y-ad.y*ac.x)/N.z;
     double bb=(ab.x*ad.y-ab.y*ad.x)/N.z;
     if(aa<-1.e-6||bb<-1.e-6||aa+bb>1.+1.e-6)continue;
     double z=a.z+ab.z*aa+ac.z*bb;
     double *f=prop+4*k;
     if(z<=root.z+.94&&z>f[0]){f[0]=z;f[1]=id;}
     if(z<=root.z+13.&&z>f[2]){f[2]=z;f[3]=id;}
    }
   }
  }
 }
 return cycles;
}

// Intersect a group of rays against the meshes present at the actual source step.
// Each mesh is index-built at most once, in the local coordinate system of the mesh.
#include <numeric>
namespace playback{
struct Sel{int first,last,bits;};
struct Ray{P o,d;double lo,hi;int step,flags;};
struct Node{B box;int i,j,l=-1,r=-1;};
struct Hit{double t;int64_t id;};
struct Job{P a,b;int target,id;};
double axis(P p,int a){return a==0?p.x:a==1?p.y:p.z;}
static bool crossed(B box,P a,P b,double low,double high){
 P d=b-a;
 for(int j=0;j<3;j++){
  double p=axis(a,j),q=axis(d,j);
  double s=axis(box.lo,j)-p-.000021,t=axis(box.hi,j)-p+.000021;
  if(abs(q)<1.e-14){if(s>0||t<0)return false;continue;}
  double u=s/q,v=t/q;
  low=max(low,min(u,v));high=min(high,max(u,v));
  if(low>high)return false;
 }
 return true;
}
struct Index{
 vector<int> order;vector<Node> nodes;const B* items;
 int split(int i,int j){
  int id=(int)nodes.size();B root,c;
  for(int k=i;k<j;k++){
   auto &b=items[order[k]];root.include(b.lo);root.include(b.hi);c.include(b.lo+b.hi);
  }
  nodes.push_back({root,i,j});
  if(j-i>16){
   P extent=c.hi-c.lo;
   int a=(extent.x>extent.y&&extent.x>extent.z)?0:extent.y>extent.z?1:2;
   int m=(i+j)/2;
   nth_element(order.begin()+i,order.begin()+m,order.begin()+j,[&](int i,int j){
    return axis(items[i].lo+items[i].hi,a)<axis(items[j].lo+items[j].hi,a);
   });
   int left=split(i,m),right=split(m,j);
   nodes[id].l=left;nodes[id].r=right;
  }
  return id;
 }
 void init(int n,const B*b){items=b;order.resize(n);iota(order.begin(),order.end(),0);nodes.clear();split(0,n);}
 template<class F>
 void query(int root,P p,P q,double lo,double hi,F &callback){
  auto n=nodes[root];if(!crossed(n.box,p,q,lo,hi))return;
  if(n.l>=0){query(n.l,p,q,lo,hi,callback);query(n.r,p,q,lo,hi,callback);}
  else for(int i=n.i;i<n.j;i++)if(crossed(items[order[i]],p,q,lo,hi))callback(order[i]);
 }
};
inline P inv(const Placement&t,P p){
 P a{t.a[0],t.a[4],t.a[8]},b{t.a[1],t.a[5],t.a[9]},c{t.a[2],t.a[6],t.a[10]},r{t.a[3],t.a[7],t.a[11]};
 P v=p-r;double k=dot(a,cr(b,c));
 if(abs(k)<1.e-17)return {1.e10,1.e10,1.e10};
 return {dot(v,cr(b,c))/k,dot(v,cr(c,a))/k,dot(v,cr(a,b))/k};
}
extern "C" long long matched(const char*raw,const Mesh*mes,const int*mid,const Placement*mat,int nm,int no,const B*boxes,const Sel*state,int nr,const Ray*input,double*out){
 vector<vector<Job>> jobs(nm);Index spine;
 spine.init(no,boxes);
 for(int j=0;j<nr;j++){
  const Ray&r=input[j];
  out[j*2]=r.hi;out[j*2+1]=-1;
  auto take=[&](int id){
   auto &s=state[id];
   if(s.first>r.step||s.last<=r.step||!(s.bits&r.flags&0x700))return;
   auto &m=mat[id];
   jobs[mid[id]].push_back({inv(m,r.o),inv(m,r.d),j,id});
  };
  spine.query(0,r.o,r.d,r.lo,r.hi,take);
 }
 vector<B> tris;Index idx;long long tested=0;
 for(int k=0;k<nm;k++){
  auto &bat=jobs[k];if(bat.empty())continue;
  const Mesh &m=mes[k];
  auto vs=reinterpret_cast<const Pt*>(raw+m.offset);
  auto fs=reinterpret_cast<const Face*>(vs+m.vertices);
  auto pt=[&](uint32_t i)->P{auto &p=vs[i];return {p.x,p.y,p.z};};
  bool build=bat.size()>12 && m.triangles>48;
  if(build){
   tris.resize(m.triangles);
   for(int j=0;j<m.triangles;j++){auto f=fs[j];P a=pt(f.i),b=pt(f.j),c=pt(f.k);tris[j]={a.lo(b).lo(c),a.hi(b).hi(c)};}
   idx.init((int)m.triangles,tris.data());
  }
  for(auto &job:bat){
   auto j=job.target;double low=input[j].lo;double *dst=out+2*j;
   auto jobtest=[&](int i){
    auto f=fs[i];tested++;
    double t=pierce(job.a,job.b,pt(f.i),pt(f.j),pt(f.k));
    if(t>=low && t<dst[0]){dst[0]=t;dst[1]=job.id;}
   };
   if(build)idx.query(0,job.a,job.b,low,dst[0],jobtest);
   else for(int i=0;i<m.triangles;i++)jobtest(i);
  }
 }
 return tested;
}
}

