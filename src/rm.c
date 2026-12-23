// SDF sochař -> buffery pro pixel art. 1 jednotka = 1 pixel spritu.
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef struct{float x,y,z;}V;
static inline V v(float x,float y,float z){V a={x,y,z};return a;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);} static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline float len(V a){return sqrtf(dot(a,a));} static inline V nrm(V a){float l=len(a);return mul(a,1/(l>1e-9f?l:1));}
static inline float cl(float a,float l,float h){return a<l?l:a>h?h:a;}
#define NP 164
typedef struct{int type,mat,grp,mode;float k;V bc;float br;int n;float p[NP];}P; // mode 0 add,1 paint,2 cut
static float sdP(const P*q,V p){const float*a=q->p;
 switch(q->type){
 case 0:{V d=v(p.x-a[0],p.y-a[1],p.z-a[2]);V l=v(dot(d,v(a[6],a[7],a[8])),dot(d,v(a[9],a[10],a[11])),dot(d,v(a[12],a[13],a[14])));V r=v(l.x/a[3],l.y/a[4],l.z/a[5]);float k0=len(r);V s=v(r.x/a[3],r.y/a[4],r.z/a[5]);float k1=len(s);return k1<1e-6f?-fminf(a[3],fminf(a[4],a[5])):k0*(k0-1)/k1;}
 case 1:{V A=v(a[0],a[1],a[2]),B=v(a[3],a[4],a[5]);float r1=a[6],r2=a[7];V ba=sub(B,A);float l2=dot(ba,ba),rr=r1-r2,a2=l2-rr*rr,il=1/l2;V pa=sub(p,A);float y=dot(pa,ba),z=y-l2;V xv=sub(mul(pa,l2),mul(ba,y));float x2=dot(xv,xv),y2=y*y*l2,z2=z*z*l2;float k=(rr>0?1:rr<0?-1:0)*rr*rr*x2;
   if((z>0?1:-1)*a2*z2>k)return sqrtf(x2+z2)*il-r2; if((y>0?1:-1)*a2*y2<k)return sqrtf(x2+y2)*il-r1; return (sqrtf(x2*a2*il)+y*rr)*il-r1;}
 case 2:{float m=-1e9;for(int i=0;i<q->n;i++){float d=p.x*a[i*4]+p.y*a[i*4+1]+p.z*a[i*4+2]-a[i*4+3];if(d>m)m=d;}return m;}
 case 3:{ // plochý mnohoúhelník: o,u,v,w, t(tloušťka), e(zaoblení), bend
   V d=v(p.x-a[0],p.y-a[1],p.z-a[2]);float x=dot(d,v(a[3],a[4],a[5])),y=dot(d,v(a[6],a[7],a[8])),w=dot(d,v(a[9],a[10],a[11]));float t=a[12],e=a[13];w-=a[14]*y*y+a[15]*x*x;const float*g=a+16;int n=q->n;
   float dd=1e18f,s=1;for(int i=0,j=n-1;i<n;j=i++){float ex=g[j*2]-g[i*2],ey=g[j*2+1]-g[i*2+1],wx=x-g[i*2],wy=y-g[i*2+1];float h=cl((wx*ex+wy*ey)/(ex*ex+ey*ey+1e-9f),0,1),bx=wx-ex*h,by=wy-ey*h;float q2=bx*bx+by*by;if(q2<dd)dd=q2;int c1=y>=g[i*2+1],c2=y<g[j*2+1],c3=ex*wy>ey*wx;if((c1&&c2&&c3)||(!c1&&!c2&&!c3))s=-s;}
   float d2=s*sqrtf(dd);float in=-d2;float th=t*(in<=0?.15f:in>=e?1:.15f+.85f*sqrtf(1-(1-in/e)*(1-in/e)));float dw=fabsf(w)-th;float ax=fmaxf(d2,0),aw=fmaxf(dw,0);return (fminf(fmaxf(d2,dw),0)+sqrtf(ax*ax+aw*aw))*.8f;}
 }return 1e9;}
static inline float h3(int x,int y,int z){unsigned h=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffff)/65535.f;}
static float vn(V p){int x=floorf(p.x),y=floorf(p.y),z=floorf(p.z);float fx=p.x-x,fy=p.y-y,fz=p.z-z;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);fz=fz*fz*(3-2*fz);float r=0;for(int i=0;i<8;i++){int a=i&1,b=(i>>1)&1,c=i>>2;r+=h3(x+a,y+b,z+c)*(a?fx:1-fx)*(b?fy:1-fy)*(c?fz:1-fz);}return r;}
#define MG 400
static int NG=64;
typedef struct{float d;int prim,mat,grp;}H;
static H scene(const P*ps,const int*ix,int n,V p,int full){float gd[MG];int gp[MG];float gr[MG];for(int i=0;i<NG;i++){gd[i]=1e9;gp[i]=-1;gr[i]=1e9;}
 for(int j=0;j<n;j++){const P*q=ps+ix[j];if(q->mode==1)continue;float bb=len(sub(p,q->bc))-q->br;int g=q->grp;if(bb>gd[g]+q->k&&bb>4)continue;float d=sdP(q,p);
  if(q->mode==2){float k=q->k;float h=k>0?cl(.5f-.5f*(gd[g]+d)/k,0,1):0;if(k>0)gd[g]=gd[g]*(1-h)-d*h+k*h*(1-h);else if(-d>gd[g])gd[g]=-d;continue;}
  float k=q->k;if(d<gr[g]){gr[g]=d;gp[g]=ix[j];}
  if(k>0&&gd[g]<1e8){float h=fmaxf(k-fabsf(gd[g]-d),0)/k;gd[g]=fminf(gd[g],d)-h*h*k*.25f;}else gd[g]=fminf(gd[g],d);}
 H r={1e9,-1,-1,-1};for(int i=0;i<NG;i++)if(gd[i]<r.d){r.d=gd[i];r.prim=gp[i];r.grp=i;}
 if(full&&r.prim>=0){r.mat=ps[r.prim].mat;for(int j=0;j<n;j++){const P*q=ps+ix[j];if(q->mode==1&&(q->grp<0||q->grp==r.grp)&&len(sub(p,q->bc))<q->br+1&&sdP(q,p)<0)r.mat=q->mat;}}
 return r;}
// výstupy: mat,grp,prim,depth,shade,spec
void render(const P*ps,int np,int W,int Hh,int SS,float ox,float oy,float sc,const float*cam,const float*Lt,int*mat,int*grp,int*prim,float*dep,float*sh,float*nrmo){
 NG=1;for(int i=0;i<np;i++)if(ps[i].grp+1>NG)NG=ps[i].grp+1;if(NG>MG)NG=MG;
 V R={cam[0],cam[1],cam[2]},U={cam[3],cam[4],cam[5]},F={cam[6],cam[7],cam[8]};V L={Lt[0],Lt[1],Lt[2]};int w=W*SS,h=Hh*SS;int TS=4*SS;
 int tx=(w+TS-1)/TS,ty=(h+TS-1)/TS;int*all=malloc(np*sizeof(int));for(int i=0;i<np;i++)all[i]=i;
 #pragma omp parallel for schedule(dynamic,2)
 for(int t=0;t<tx*ty;t++){int X=t%tx*TS,Y=t/tx*TS;int*ix=malloc(np*sizeof(int)),n=0;float cx=(X+TS*.5f)/SS/sc+ox,cy=oy-(Y+TS*.5f)/SS/sc;float m=TS*.75f/SS/sc,zmax=-1e9,zmin=1e9;
  for(int i=0;i<np;i++){float px=dot(ps[i].bc,R),py=dot(ps[i].bc,U);float d=hypotf(px-cx,py-cy);if(d<ps[i].br+m+ps[i].k+1){ix[n++]=i;float z=dot(ps[i].bc,F);if(ps[i].mode==0){zmax=fmaxf(zmax,z+ps[i].br+3);zmin=fminf(zmin,z-ps[i].br-3);}}}
  for(int y=Y;y<Y+TS&&y<h;y++)for(int x=X;x<X+TS&&x<w;x++){int o=y*w+x;mat[o]=-1;grp[o]=-1;prim[o]=-1;dep[o]=-1e9;sh[o]=0;if(!n||zmax<zmin)continue;float sx=(x+.5f)/SS/sc+ox,sy=oy-(y+.5f)/SS/sc;V O=add(mul(R,sx),mul(U,sy));float z=zmax;int hit=0;V p;H s;
   for(int i=0;i<120;i++){p=add(O,mul(F,z));s=scene(ps,ix,n,p,0);if(s.d<.04f){hit=1;break;}z-=fmaxf(s.d*.85f,.05f);if(z<zmin)break;}
   if(!hit)continue;s=scene(ps,ix,n,p,1);mat[o]=s.mat;grp[o]=s.grp;prim[o]=s.prim;dep[o]=z;float e=.12f;V N;N.x=scene(ps,ix,n,v(p.x+e,p.y,p.z),0).d-scene(ps,ix,n,v(p.x-e,p.y,p.z),0).d;N.y=scene(ps,ix,n,v(p.x,p.y+e,p.z),0).d-scene(ps,ix,n,v(p.x,p.y-e,p.z),0).d;N.z=scene(ps,ix,n,v(p.x,p.y,p.z+e),0).d-scene(ps,ix,n,v(p.x,p.y,p.z-e),0).d;N=nrm(N);
   nrmo[o*3]=dot(N,R);nrmo[o*3+1]=dot(N,U);nrmo[o*3+2]=dot(N,F);
   float ao=0,sc=1;for(int i=1;i<=4;i++){float dd=i*1.7f;V q=add(p,mul(N,dd));ao+=(dd-fmaxf(scene(ps,all,np,q,0).d,-1))*sc;sc*=.62f;}ao=cl(1-ao*.098f,0,1);
   float so=1,tt=1.5f;for(int i=0;i<16;i++){V q=add(add(p,mul(N,.6f)),mul(L,tt));float d=scene(ps,all,np,q,0).d;so=fminf(so,.5f+.5f*d/(tt*.18f));if(so<0||tt>46)break;tt+=cl(d,1.5f,6);}so=cl(so,0,1);so=so*so*(3-2*so);
   float df=dot(N,L);float dl=cl(df,0,1);
   // v2: měkké klíčové světlo, obloha shora, odraz zespodu, hlubší kouty
   float nr=dot(N,R),nu=dot(N,U),nf=dot(N,F);float a2=ao*ao;dl=cl((df+.10f)/1.10f,0,1);dl=dl*(.62f+.38f*dl);
   float bn=cl(.62f*nr-.55f*nu+.25f*nf,0,1);
   sh[o]=cl(.255f*(.58f+.42f*nu)*(.35f*ao+.65f*a2)+.70f*dl*(.26f+.74f*so)*(.50f+.50f*ao)+.055f*bn*ao+.080f*cl(nf,0,1)*ao,0,1.1f);}
  free(ix);}free(all);}
