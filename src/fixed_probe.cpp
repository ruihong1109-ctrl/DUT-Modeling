// Small CPU framing proof for a locked studiojob.pack stream, when Metal is
// inaccessible. Same projection, lifetimes and face colours. Flat directional
// shading only. --changes reports visible events without exporting images.
#include <simd/simd.h>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cmath>
#include <fstream>
#include <string>
#include <vector>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>

using namespace simd;
using U = uint32_t;
struct Meta { U nm, no, nf, w, h, aa, shadow, format; };
struct Mesh { uint64_t offset; U nv, nt; float lo[3], hi[3]; };
struct Object { U mid, first, last, flags; float m[12]; };
struct Key { U step, ch, flags, index; float eye[3], at[3], focal, amount, near, grid; };
struct Vertex { float pos[3]; U normal; };
struct Face { U a, b, c, color; };
static_assert(sizeof(Mesh)==40 && sizeof(Object)==64 && sizeof(Key)==56);

float3 vec(const float *v) { return {v[0],v[1],v[2]}; }
float3 world(const Object &o, float3 v) {
    return {dot(vec(o.m),v)+o.m[3], dot(vec(o.m+4),v)+o.m[7], dot(vec(o.m+8),v)+o.m[11]};
}

struct View {
    int w, h;
    float3 eye, forward, right, up, sun = normalize(float3{-.576f,-.53f,.707f});
    float near, px;
    std::vector<float> depth;
    std::vector<U> pixels;
    std::vector<float3> projected, local;
    bool touched = false;

    View(Meta m, Key k) : w(m.w), h(m.h), eye(vec(k.eye)), near(k.near),
                           px(w*k.focal/36), depth(w*h), pixels(w*h) {
        forward=normalize(vec(k.at)-eye);
        right=normalize(cross(forward,float3{0,0,1}));
        up=cross(right,forward);
    }
    void clear() {
        std::fill(depth.begin(),depth.end(),0.f);
        std::fill(pixels.begin(),pixels.end(),0xff374b5cu);
    }
    void draw(const char *bin, const Object &o, const Mesh &m) {
        float3 mid=(vec(m.hi)+vec(m.lo))*.5f, half=(vec(m.hi)-vec(m.lo))*.5f;
        float3 delta=world(o,mid)-eye;
        float r=length(float3{dot(simd_abs(vec(o.m)),half),dot(simd_abs(vec(o.m+4)),half),
                              dot(simd_abs(vec(o.m+8)),half)});
        float z=dot(delta,forward);
        if(z+r<near || 2*r*px < .74f*(z-r) ||
           std::abs(dot(delta,right))>r+(z+r)*w/(2*px) ||
           std::abs(dot(delta,up))>r+(z+r)*h/(2*px)) return;
        auto points=reinterpret_cast<const Vertex*>(bin+m.offset);
        auto faces=reinterpret_cast<const Face*>(points+m.nv);
        local.resize(m.nv);
        projected.resize(m.nv);
        for(U i=0;i<m.nv;++i) {
            float3 p=world(o,vec(points[i].pos))-eye;
            local[i]=p;
            float d=dot(p,forward);
            if(d<near) { projected[i]={0,0,0}; continue; }
            projected[i]={w*.5f-.5f+dot(p,right)*px/d, h*.5f-.5f-dot(p,up)*px/d,1.f/d};
        }
        for(U i=0;i<m.nt;++i) {
            auto f=faces[i];
            float3 a=projected[f.a],b=projected[f.b],c=projected[f.c];
            if(!a.z||!b.z||!c.z) continue;
            float3 lo=simd_min(a,simd_min(b,c)), hi=simd_max(a,simd_max(b,c));
            int x0=std::max(0,int(ceilf(lo.x))), x1=std::min(w-1,int(floorf(hi.x)));
            int y0=std::max(0,int(ceilf(lo.y))), y1=std::min(h-1,int(floorf(hi.y)));
            if(x0>x1 || y0>y1) continue;
            float3 u=b-a, v=c-a;
            float det=u.x*v.y-u.y*v.x;
            if(fabsf(det)<1.e-9f) continue;
            float3 p=local[f.a],n=normalize(cross(local[f.b]-p,local[f.c]-p));
            if(dot(p,n)>0) n=-n;
            float light=.59f+.12f*n.z+.48f*std::max(0.f,dot(n,sun));
            auto tint=[&](int shift) { return U(std::min(254.f,(.863f*((f.color>>shift)&255)+26)*light)); };
            U color=0xff000000u|(tint(0)<<16)|(tint(8)<<8)|tint(16);
            for(int y=y0;y<=y1;++y) for(int x=x0;x<=x1;++x) {
                float s=((x-a.x)*v.y-(y-a.y)*v.x)/det;
                float t=((y-a.y)*u.x-(x-a.x)*u.y)/det;
                if(s<0 || t<0 || s+t>1) continue;
                float d=a.z+s*u.z+t*v.z;
                int j=y*w+x;
                if(d>depth[j]) { depth[j]=d; pixels[j]=color; touched=true; }
            }
        }
    }
};

int main(int argc, char **argv) {
    bool changes=argc==4 && std::string(argv[3])=="--changes";
    if(argc!=3 && !changes) return 2;
    std::ifstream job(argv[2],std::ios::binary);
    Meta m;
    if(!job.read((char*)&m,sizeof m) || !m.nf || m.w>1920 || m.h>1080) return 3;
    std::vector<Mesh> meshes(m.nm);
    std::vector<Object> objects(m.no);
    job.read((char*)meshes.data(),m.nm*sizeof(Mesh));
    job.read((char*)objects.data(),m.no*sizeof(Object));
    int fd=open((std::string(argv[1])+"/geometry.bin").c_str(),O_RDONLY);
    struct stat st;
    if(fd<0 || fstat(fd,&st)) return 4;
    for(auto &b:meshes)
        if(b.offset+16ull*(uint64_t(b.nv)+b.nt)>uint64_t(st.st_size)) return 4;
    auto bin=(const char*)mmap(nullptr,st.st_size,PROT_READ,MAP_PRIVATE,fd,0);
    close(fd);
    if(bin==MAP_FAILED) return 5;
    Key k;
    if(!job.read((char*)&k,sizeof k)) return 6;
    View view(m,k);
    // The archive is in creation order. A full redraw is needed even when
    // the replacement is hidden, out of view or in a different season.
    if(!std::is_sorted(objects.begin(),objects.end(),
        [](const Object &a,const Object &b){return a.first<b.first;})) return 6;
    size_t next=0;
    U expire=0, flags=k.flags;
    std::vector<U> previous;
    std::vector<float> previousDepth;
    for(U i=0;i<m.nf;++i) {
        if(i && !job.read((char*)&k,sizeof k)) return 6;
        view.touched=k.step>=expire || flags!=k.flags;
        if(view.touched) {
            next=0;
            expire=UINT32_MAX;
            flags=k.flags;
            view.clear();
        }
        while(next<objects.size() && objects[next].first<=k.step) {
            const auto &o=objects[next++];
            if(k.step>=o.last || !(o.flags&k.flags&0x700)) continue;
            expire=std::min(expire,o.last);
            view.draw(bin,o,meshes.at(o.mid));
        }
        if(changes) {
            if(!view.touched) continue;
            // The first key establishes the baseline. Compare the visible
            // surfaces after all additions and removals for the current key.
            if(i) {
                U count=0;
                for(size_t j=0;j<view.pixels.size();++j)
                    count+=previous[j]!=view.pixels[j] || previousDepth[j]!=view.depth[j];
                if(count) printf("%u %u\n",k.step,count);
            }
            previous=view.pixels;
            previousDepth=view.depth;
        } else if(fwrite(view.pixels.data(),4,m.w*m.h,stdout)!=m.w*m.h) return 7;
    }
    munmap((void*)bin,st.st_size);
}
