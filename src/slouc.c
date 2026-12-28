// Slučování plošek: sousední plošky s malým rozdílem barev se spojí, výrazné drobnosti (oči, lesky) zůstanou.
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{int a,b;float l;}Hr;
static int *P; static int naj(int x){while(P[x]!=x){P[x]=P[P[x]];x=P[x];}return x;}
// L: w*h*3 Lab, m: 0 mimo, 1 tělo, 2 obrys (nemění se), lam: síla, out: číslo plošky
void slouc(const float*L,const unsigned char*m,int w,int h,float lam,int*out){
 int n=w*h; P=malloc(n*sizeof(int)); double*S=malloc(n*3*sizeof(double)); double*A=malloc(n*sizeof(double));
 for(int i=0;i<n;i++){P[i]=i;A[i]=1;for(int k=0;k<3;k++)S[i*3+k]=L[i*3+k];}
 for(float la=lam/64;la<=lam*1.001f;la*=1.41421356f){
  for(int kolo=0;kolo<6;kolo++){
   // hranice mezi ploškami
   int cap=1<<18; int*hk=malloc(cap*2*sizeof(int)); float*hl=calloc(cap,sizeof(float)); memset(hk,-1,cap*2*sizeof(int));
   for(int y=0;y<h;y++)for(int x=0;x<w;x++){int i=y*w+x; if(m[i]!=1)continue; int nb[2]={x+1<w?i+1:-1,y+1<h?i+w:-1};
    for(int q=0;q<2;q++){int j=nb[q]; if(j<0||m[j]!=1)continue; int a=naj(i),b=naj(j); if(a==b)continue; if(a>b){int t=a;a=b;b=t;}
     unsigned u=((unsigned)a*73856093u^(unsigned)b*19349663u)&(cap-1); while(hk[u*2]!=-1&&(hk[u*2]!=a||hk[u*2+1]!=b))u=(u+1)&(cap-1); hk[u*2]=a;hk[u*2+1]=b;hl[u]+=1;}}
   // pro každou plošku nejlepší soused
   float*bc=malloc(n*sizeof(float)); int*bj=malloc(n*sizeof(int)); for(int i=0;i<n;i++){bc[i]=1e30f;bj[i]=-1;}
   for(int u=0;u<cap;u++){if(hk[u*2]<0)continue; int a=hk[u*2],b=hk[u*2+1]; double d=0; for(int k=0;k<3;k++){double t=S[a*3+k]/A[a]-S[b*3+k]/A[b]; d+=t*t;}
    float c=(float)(A[a]*A[b]/(A[a]+A[b])*d/hl[u]); if(c<bc[a]){bc[a]=c;bj[a]=b;} if(c<bc[b]){bc[b]=c;bj[b]=a;}}
   int zm=0; for(int i=0;i<n;i++){if(m[i]!=1||P[i]!=i||bj[i]<0||bc[i]>la)continue; int j=bj[i]; if(bj[j]!=i&&bc[j]<bc[i])continue; int a=naj(i),b=naj(j); if(a==b)continue; P[b]=a;A[a]+=A[b];for(int k=0;k<3;k++)S[a*3+k]+=S[b*3+k];zm++;}
   free(hk);free(hl);free(bc);free(bj); if(!zm)break;}
 }
 for(int i=0;i<n;i++)out[i]=naj(i); free(P);free(S);free(A);}
