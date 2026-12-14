// Cloth strip for the South Gate. SI units. Edge, bias and flexural
// constraints with pinned hoist, local air pressure, self- and pole clearance.
// Samples are baked to ordinary, editable absolute shape keys in Blender.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <vector>
#include <numeric>
#include <cstdlib>
#include <cstdint>
struct Vec{
 double x,y,z;
 Vec operator+(Vec q)const{return {x+q.x,y+q.y,z+q.z};}
 Vec operator-(Vec q)const{return {x-q.x,y-q.y,z-q.z};}
 Vec operator*(double a)const{return{x*a,y*a,z*a};}
 Vec& operator+=(Vec q){return *this=*this+q;}
 Vec& operator-=(Vec q){return *this=*this-q;}
 double dot(Vec q)const{return x*q.x+y*q.y+z*q.z;}
 double len2()const{return dot(*this);}
 Vec cross(Vec q)const{return{y*q.z-z*q.y,z*q.x-x*q.z,x*q.y-y*q.x};}
 Vec unit()const{return *this*(1./std::sqrt(1e-15+len2()));}
};
constexpr int X=45,Y=30,Stride=X+1,N=(X+1)*(Y+1),Steps=19;
constexpr double L=3.6/X,dt=1./(30*Steps),g=-9.81;
struct Link{int i,j;double length,factor,slack;};
std::array<Vec,N> prev,initial,P,v;
std::vector<Link> links;
double wind_s=1.;
constexpr int off(int i,int j){return i+Stride*j;}
void prepare(){
 for(int j=0;j<=Y;j++)for(int i=0;i<=X;i++){
  int k=off(i,j);
  double s=L*i;
  Vec p={-.961*s-.084,.112*s+.05*std::sin(5*s+j*.117)*s,-j*L-.156*s};
  P[k]=prev[k]=initial[k]=p;
  auto connect=[&](int dx,int dy,double factor,double slack){
   if(i+dx>X||i+dx<0||j+dy>Y)return;
   links.emplace_back(Link{k,off(i+dx,j+dy),L*std::hypot(dx,dy),factor,slack});
  };
  connect(1,0,1.0,0.);connect(0,1,1.0,0.);
  connect(1,1,.358,0.);connect(-1,1,.358,0.);
  connect(2,0,.098,.0045);connect(0,2,.117,.0054);
  connect(3,0,.061,.017);connect(0,3,.076,.016);
 }
}
void enforce(const Link&e){
 Vec d=P[e.j]-P[e.i];
 double mag=std::sqrt(d.len2()+1.e-10);
 double stretch=mag/e.length-1.;
 if(stretch<0&&-stretch<e.slack)return;
 double a=e.i%Stride?1.:0.,b=e.j%Stride?1.:0.;
 if(a+b==0.)return;
 Vec q=d*((mag-e.length)*e.factor/(mag*(a+b)));
 P[e.i]+=q*a;P[e.j]-=q*b;
}
constexpr int M=16384;
std::array<int,M> table;
std::array<int,N> nextnode;
static int hash(int i,int j,int k){return (uint32_t(i)*73856093u ^ uint32_t(j)*19349663u ^ uint32_t(k)*83492791u)&(M-1);}
void contacts(){
 constexpr double gap=.0467;
 table.fill(-1);
 for(int k=0;k<N;k++){
  int x=int(floor(P[k].x/gap)),y=int(floor(P[k].y/gap)),z=int(floor(P[k].z/gap));
  for(int a=-1;a<2;a++)for(int b=-1;b<2;b++)for(int c=-1;c<2;c++)
   for(int v=table[hash(x+a,y+b,z+c)];v!=-1;v=nextnode[v]){
    if(abs(k%Stride-v%Stride)+abs(k/Stride-v/Stride)<3)continue;
    Vec d=P[k]-P[v];double dd=d.len2();
    if(dd>=gap*gap)continue;
    Vec delta=d*(.5*(gap/std::sqrt(dd+1e-10)-1.));
    if(k%Stride)P[k]+=delta;
    if(v%Stride)P[v]-=delta;
   }
  int hx=hash(x,y,z);
  nextnode[k]=table[hx];table[hx]=k;
 }
}
void step(double time){
 prev=P;
 double u=std::sin(2.383*time)+.29*std::cos(4.47*time);
 double amp=(8.17+1.06*u+1.13*std::cos(3.591*time))*wind_s;
 double value=2.34*std::sin(3.751*time+1.077);
 for(int j=0;j<=Y;j++)for(int i=1;i<=X;i++){
  int k=off(i,j);
  Vec hor=prev[off(std::min(X,i+1),j)]-prev[k-1];
  Vec ver=prev[off(i,std::min(Y,j+1))]-prev[off(i,std::max(0,j-1))];
  Vec normal=hor.cross(ver).unit();
  double t=time+prev[k].x*.123+prev[k].z*.048;
  Vec wind={-amp,2.528+value+.835*std::sin(t*13.18)+.42*std::sin(t*7.72),.704+.887*std::cos(2.3*time)+.712*std::sin(9.121*t)};
  Vec air=wind-v[k];
  double speed=std::sqrt(air.len2()),s=normal.dot(air);
  double rho=.5*1.22/.136;
  Vec acc=Vec{0.,0.,g}+(air*(.0471*speed)+normal*(s*(.37*speed+.867*std::abs(s))))*rho;
  if(acc.len2()>116000.)acc=acc.unit()*340.;
  v[k]+=acc*dt;
  P[k]+=v[k]*dt;
 }
 for(int iter=0;iter<17;iter++){
  if(iter==8)contacts();
  if(iter%2)for(auto e=links.rbegin();e!=links.rend();++e)enforce(*e);
  else for(auto&e:links)enforce(e);
  for(int k=0;k<N;k++)if(k%Stride){
   Vec d={P[k].x,P[k].y,0};
   if(d.len2()<.0064)P[k]+=d.unit()*(.08-std::sqrt(d.len2()));
  }
 }
 for(int k=0;k<N;k++)if(k%Stride){
  v[k]=(P[k]-prev[k])*(.99804/dt);
  double sp=v[k].len2();
  if(sp>334.)v[k]=v[k].unit()*18.;
 }
}
int main(int argc,char**argv){
 if(argc<2)return 1;
 if(argc>2)wind_s=atof(argv[2]);
 auto*out=fopen(argv[1],"wb");
 if(!out)return 2;
 prepare();
 double maxstretch=0.,sum=0.,trials=0.;
 for(int i=-81;i<150;i++){
  for(int j=0;j<Steps;j++)step((i+double(j)/Steps)/30.);
  if(i<0)continue;
  for(int k=0;k<N;k++){
   if(k%Stride==0&&(P[k]-initial[k]).len2()>1.e-9)return 4;
   if(!std::isfinite(P[k].len2()))return 3;
   float buf[3]={(float)P[k].x,(float)P[k].y,(float)P[k].z};fwrite(buf,4,3,out);
  }
  for(auto l:links)if(l.factor>.9){
   double err=std::abs(std::sqrt((P[l.i]-P[l.j]).len2())/L-1.);
   maxstretch=std::max(err,maxstretch);sum+=err;trials+=1.;
  }
  if(i%20==0)printf("%03d  fly %.3f %.3f %.3f   bottom %.3f %.3f %.3f\n",i,P[X].x,P[X].y,P[X].z,P[N-1].x,P[N-1].y,P[N-1].z);
 }
 fclose(out);
 printf("Structural edge deformation: peak %.6f mean %.6f\n",maxstretch,sum/trials);
 return 0;
}

