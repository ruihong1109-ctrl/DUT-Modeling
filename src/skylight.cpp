// 凌水 | A procedural coastal sky for the film's outdoor locations.
// All integration distances are km.  Three-channel optical model, spherical
// atmosphere and nested domain-warped cloud fields.  Face polar axis +Z.
// No disk illumination twice: the direct solar source lives in Blender.
// Reference physics only, see fieldnotes. This routine is original to the film.
#include <algorithm>
#include <array>
#include <atomic>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <thread>
#include <vector>
#include <random>
using std::min;
using std::max;
constexpr double pi=3.141592653589793;
struct Vec {
 double x,y,z;
 Vec(double d=0.):x(d),y(d),z(d){}
 Vec(double a,double b,double c):x(a),y(b),z(c){}
 Vec operator+(const Vec& v)const{return Vec(x+v.x,y+v.y,z+v.z);}
 Vec operator-(const Vec& v)const{return Vec(x-v.x,y-v.y,z-v.z);}
 Vec operator*(const Vec& v)const{return Vec(x*v.x,y*v.y,z*v.z);}
 Vec operator*(double t)const{return Vec(x*t,y*t,z*t);}
 double dot(const Vec& v)const{return x*v.x+y*v.y+z*v.z;}
 double luma()const{return x*.2126+y*.7152+z*.0722;}
 Vec invexp()const{return Vec(exp(-x),exp(-y),exp(-z));}
};
using V=Vec;
struct F32 {float r,g,b;};
inline double sat(double z){return max(0.,min(1.,z));}
inline double cubic(double t){return t*t*(3.-2.*t);}
inline double soft(double a,double b,double t){return cubic(sat((t-a)/(b-a)));}
template<class T> inline T fade(T a,T b,double t){return a+(b-a)*t;}
constexpr int nv=128;
float seed[nv*nv*nv];
inline float val(int x,int y,int z){return seed[(x&127)+((y&127)<<7)+((z&127)<<14)];}
inline double noise(V p){
 int x=int(floor(p.x)),y=int(floor(p.y)),z=int(floor(p.z));
 double a=cubic(p.x-x),b=cubic(p.y-y),c=cubic(p.z-z);
 double i0=fade(double(val(x,y,z)),double(val(x+1,y,z)),a);
 double i1=fade(double(val(x,y+1,z)),double(val(x+1,y+1,z)),a);
 double i2=fade(double(val(x,y,z+1)),double(val(x+1,y,z+1)),a);
 double i3=fade(double(val(x,y+1,z+1)),double(val(x+1,y+1,z+1)),a);
 return fade(fade(i0,i1,b),fade(i2,i3,b),c);
}
inline V rotate(V p){
 return V(1.67*p.x+1.18*p.y+.38*p.z, -.88*p.x+1.62*p.y-1.01*p.z, -.863*p.x+.714*p.y+1.761*p.z);
}
inline double fb(V p,int layers){
 double r=0.,w=.55;
 for(int i=0;i<layers;++i){
  r+=w*(noise(p)-.5);
  p=rotate(p)+V(3.31,7.08,-11.717);w*=.52;
 }
 return r;
}
const double radius=6371.0;
inline double reach(double elevation,double z){
 return sqrt(radius*radius*z*z+elevation*(radius*2.+elevation))-radius*z;
}
inline double height(double distance,double z){
 return sqrt(radius*radius+distance*(distance+2.*radius*z))-radius;
}
struct Sky {
 int mode;
 bool open;
 V sun,tone,amb,light,ground,offset;
 double aerosol,coverage;
 Sky(int sel,int variation){
  open=sel==4||sel==5;
  if(open)sel-=4;
  mode=sel;
  double az=-128,el=39;
  tone=V(1.065,1.,1.013);amb=V(.54,.767,1.192);light=V(1.,.966,.892);
  ground=V(.178,.183,.207);aerosol=.0097;coverage=.124;
  if(sel==1){
   az=-40;el=27;tone=V(1.29,1.09,.946);amb=V(.672,.75,1.087);light=V(1.29,1.087,.723);
   aerosol=.01221;ground=V(.219,.207,.193);coverage=.154;
  }else if(sel==2){
   az=200;el=16;tone=V(1.56,1.023,.798);amb=V(.519,.519,.775);light=V(1.76,.879,.379);
   aerosol=.0191;ground=V(.236,.188,.169);coverage=.037;
  }else if(sel==3){
   az=195;el=6.144;tone=V(1.796,1.164,.846);amb=V(.274,.295,.458);light=V(1.946,.736,.296);
   aerosol=.0104;ground=V(.187,.143,.145);coverage=.113;
  }
  if(sel==6){
   az=195.;el=-3.851;tone=V(.611,.972,1.402);amb=V(.322,.372,.592);light=V(.261,.157,.19);
   aerosol=.0123;ground=V(.097,.109,.168);coverage=.161;
  }
  if(sel==7){
   az=197.4;el=9.717;tone=V(1.274,1.147,1.138);amb=V(.391,.469,.736);light=V(1.948,.945,.411);
   aerosol=.0089;ground=V(.205,.196,.206);coverage=.184;
  }
  if(open){aerosol*=.73;coverage+=.078;}
  sun=V(cos(el*pi/180)*cos(az*pi/180),cos(el*pi/180)*sin(az*pi/180),sin(el*pi/180));
  offset=V(.12+sel*17.71+variation*7.18,-7.43-sel*21.59+variation*2.41,11.07+sel*2.483-variation*.932);
 }
 struct Layers {
  V ray,aer,second;
  double z;
 };
 Layers integrate(double z)const{
  // Stable non-uniform quadrature, with more samples below the aerosol layer.
  const V beta(.005802,.013558,.0331);
  const V vap(aerosol);
  const V absorption(.000623,.001881,.000105);
  V ray(0.),aer(0.),tau(0.);
  double extent=reach(90.,z);
  double path=1./max(.08,sun.z);
  int n=54;
  for(int i=0;i<n;i++){
   double a=double(i)/n,b=double(i+1)/n;
   double ds=extent*(b*b-a*a);
   double t=extent*(a*a+b*b)*.5;
   double h=height(t,z);
   double r=exp(-h/8.),m=exp(-h/1.28),oz=max(0.,1.-fabs(h-25.)/15.);
   V od=(beta*r+vap*(m*1.115)+absorption*oz)*ds;
   double ozTotal=15.*(1.-soft(10.,40.,h));
   V toSun=(beta*(r*8.)+vap*(m*1.28*1.115)+absorption*ozTotal)*path;
   V tr=(tau+od*.5+toSun).invexp();
   ray=ray+tr*beta*(r*ds);
   aer=aer+tr*vap*(m*ds);
   tau=tau+od;
  }
  V ambient=V(.131,.17,.217)*(V(1.)-(tau*3.4).invexp());
  return {ray,aer,ambient,z};
 }
 V blue(Layers l,double mu)const{
  if(mode==6){
   double scatter=pow(max(0.,mu),3.681);double t=soft(.0,.227,l.z);
   V hl=fade(V(.771,.878,1.169),V(2.016,1.178,.811),scatter);
   V twilight=fade(V(.247,.492,1.029),V(.086,.185,.493),soft(.176,.823,l.z));
   return fade(hl,twilight,t)+l.second*V(.627,.721,.829);
  }
  double rayleigh=.75*(1.+mu*mu);
  double g=.749;
  double mie=(1.-g*g)/pow(1.+g*g-2*g*mu,1.5);
  V col=((l.ray*rayleigh+l.aer*mie)*5.74+l.second)*tone;
  double forward=pow(max(mu,0.),10.);
  double clear=soft(.0,.451,l.z);
  V horizon=mode==2?V(2.31,1.108,.679):mode==1?V(1.83,1.495,1.207):mode==3?V(2.28,.949,.535):V(1.275,1.474,1.738);
  V sky=fade(horizon*(.922+forward*.288),col,.262+.738*clear);
  V rich=mode==3?V(.083,.137,.309):mode==2?V(.116,.272,.685):mode==1?V(.129,.335,.716):V(.091,.301,.871);
  sky=fade(sky,rich*(1.+.38*forward),(.246+.427*clear)*(1.-forward*.903));
  sky=sky*V(.856,.938,.977);
  if(open){double hit=soft(.957,.266,mu)*soft(.0,.256,l.z);sky=sky*fade(V(.934,.963,.999),V(.413,.685,1.031),hit);}

  if(mode==7){
   V hem=fade(V(.833,1.197,1.537),V(2.43,1.357,.653),pow(max(0.,mu),3.163));
   V clearSky=fade(V(.285,.563,1.063),V(.061,.166,.452),soft(.261,.912,l.z));
   double t=soft(.013,.493,l.z);
   sky=fade(fade(hem,clearSky,t),sky,.38-.18*t);
  }
  sky=sky+light*(1.616*pow(max(0.,mu),186.));
  return sky;
 }
 inline double cloud(V p,double h,int resolution)const{
  double k=(h-1.16)/1.449;
  if(k<0 || k>1.)return 0.;
  double envelope=soft(.001,.138,k)*(1.-soft(.274,1.,k));
  V q=p*(mode==7?V(.619,.283,1.126):V(.55,.472,.843))+offset;
  q.x+=.311*k+.216*fb(rotate(q)*1.306,3);
  double field=.816*(noise(q)-.5)+.163*(noise(q*1.977+V(2.84,1.68,.11))-.5);
  double t=field-coverage-.324*(1.-envelope);
  if(t<-.291)return 0.;
  V r=rotate(q*2.233)+V(7.7,3.8,.267);
  double detail=fb(r,resolution);
  return soft(-.081,.291,t+.62*detail+.256*fb(r*4.326,resolution>3?3:1))*envelope;
 }
 V view(V dir,double mu,Layers l,int precision)const{
  double z=dir.z;
  if(z<-.145)return ground;
  V sky=blue(l,mu);
  if(z<.0)return fade(ground,sky,soft(-.145,.0,z));
  if(z<.012)return sky;
  // Upper veil: stretched high ice with its own scale and azimuth.
  V p=dir*reach(7.65,z);
  V m((p.x*.29+p.y*.37),(-p.x*.09+p.y*.071),.041*p.z);
  if(mode==7)m=V(p.x*.095+p.y*.087,p.x*.031-p.y*.129,.057*p.z);
  m=m+offset;
  m.x+=1.624*fb(m*.511,3);
  double high=soft(-.097,.356,fb(m,7))*.228*soft(.032,.386,z);
  if(mode==7)high*=2.141;
  sky=fade(sky,light*1.71,high*(open?.423:1.));
  double a=reach(1.16,z),b=reach(2.609,z);
  if(a>53.)return sky;
  int n=int(precision*min(1.77,1.+.027*(b-a)));
  double dd=(b-a)/n;
  double shade=1.;
  V sum(0.);
  // Integrate transmittance from a sample to the sun. The first layer of
  // elevation is sampled at a shorter interval to retain fine edge shading.
  double edge=pow(max(0.,mu),7.);
  double forward=pow(max(0.,mu),76.);
  double sunClear=soft(.99978,.987,mu);
  for(int j=0;j<n;j++){
   double d=a+dd*(j+.5);
   V spot=dir*d;
   double altitude=height(d,z);
   double density=cloud(spot,altitude,precision>=25?6:5)*sunClear;
   if(density<.00052)continue;
   double tau=density*dd*5.081;
   double alpha=shade*(-expm1(-tau));
   double optical=0.;
   double ls=.039;
   for(int step=0;step<6;step++){
    double h2=altitude+ls*sun.z;
    if(h2>2.609)break;
    optical+=cloud(spot+sun*ls,h2,3)*ls*.919;
    ls=ls*1.708+.026;
   }
   double ht=sat((altitude-1.16)/1.449);
   double direct=exp(-optical*5.619);
   double broad=exp(-optical*.947);
   double stripe=soft(.186,.943,density);
   V colour=amb*(.764+ht*.386-stripe*.128)+light*((1.29+edge*.63+forward*5.15)*direct+.451*broad+.324*ht);
   double vis=exp(-.0261*d)*soft(.017,.099,z);
   colour=fade(sky,colour,vis);
   sum=sum+colour*alpha;
   shade*=exp(-tau);
   if(shade<.0024)break;
  }
  return sum+sky*shade;
 }
};
int main(int argc,char**argv){
 if(argc!=7){std::cerr<<"skylight mode width steps variation workers rawfile\n";return 2;}
 int mode=atoi(argv[1]),width=atoi(argv[2]),steps=atoi(argv[3]),v=atoi(argv[4]),nt=atoi(argv[5]),h=width/2;
 std::mt19937_64 gen(23521469);
 for(float &x:seed)x=std::generate_canonical<double,42>(gen);
 Sky s(mode,v);
 std::vector<F32> pix(width*h);
 std::atomic<int> line(0);
 auto worker=[&](){
  while(true){
   int j=line++;
   if(j>=h)return;
   double latitude=pi*(.5-(.5+j)/h),z=sin(latitude);
   auto layers=s.integrate(max(.0,z));
   for(int i=0;i<width;i++){
    double a=pi*(1.-2.*(i+.5)/width);
    V dir(cos(latitude)*cos(a),cos(latitude)*sin(a),z);
    V colour=s.view(dir,dir.dot(s.sun),layers,steps);
    int k=j*width+i;
    pix[k]={(float)colour.x,(float)colour.y,(float)colour.z};
   }
  }
 };
 std::vector<std::thread> pool;
 for(int t=0;t<nt;t++)pool.emplace_back(worker);
 for(auto& t:pool)t.join();
 FILE *fp=fopen(argv[6],"wb");
 if(!fp)return 3;
 fwrite(pix.data(),sizeof(F32),pix.size(),fp);
 fclose(fp);
 return 0;
}

