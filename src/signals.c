typedef unsigned u32; typedef unsigned char u8;
#define MP (*(volatile u8*)0x68C27C)
#define I(p,o) (*(int*)((char*)(p)+(o)))
#define D(p,o) (*(double*)((char*)(p)+(o)))
#define F(p,o) ((float*)((char*)(p)+(o)))
#define TH __attribute__((thiscall))
#define FRAME (*(volatile int*)0x77EFBC)   /* cadre, crescut la fiecare cadru */
#define LASTH (*(volatile int*)0x77EFF0)   /* claxonul jucatorului era apasat */
#define SIG 0x51BC                         /* la politie: girofar + sirena; la restul: claxon */
#define SENT ((char*)I(0x68A8F0,0))
extern void TH ctor(void*); extern void TH fill(void*,int,void*,int); extern void TH post(void*,void*); extern void TH dtor(void*);
extern void*TH hornof(void*); extern void TH play3d(void*,float,float,float,int,int,int,int,int); extern int TH keyheld(void*,int);
static __attribute__((noinline)) void snd_(char*v,int on){
  int msg[16], d[5]={I(v,0x4B4),9,SIG,4,on};
  ctor(msg);
  fill(msg,*(short*)0x67C04A,d,20);
  post((void*)I(0x6EE15C,0),msg);
  dtor(msg);
}
__attribute__((used,cdecl)) void sig_(char*cv){
  char*v=cv-0x10,*lv=(char*)I(0x6952A0,0),*a,*ph; int cop,s,*g=(int*)(v+SIG);
  if(!MP||!lv) return;
  if(I(cv,0x174)){                         /* copia masinii de pe celalalt calculator */
    s=*g; if(!s) return; --s; *g=s==1000?0:s;  /* fara vesti noi timp de 30 de cadre: se stinge singur */
    if(s<1000){                            /* peste 1000 = politie: girofarul si sirena pornesc din desenare */
      float*m=F(lv,0x204),*q=F(v,0x228),x=q[0]-m[9],y=q[1]-m[10],z=q[2]-m[11],r[3]; int i; void*h;
      for(i=0;i<3;i++) r[i]=x*m[3*i]+y*m[3*i+1]+z*m[3*i+2];
      h=hornof(v);
      if(h) play3d(h,r[0],r[1],r[2],0,0x40340000,0,0x3FF00000,2);
    }
    return;
  }
  ph=(char*)I(v,0x5460); if(!ph) return;
  a=(char*)I(v,0x509C); cop=I(a,0x58)==0x12345678 && I(a,0x5C)==5;
  if(cop) s=I(v,0x55A4);
  else if(v==lv){
    s=keyheld((void*)0x6D0D18,0x15) && !I(ph,0x3344);
    if(!s && LASTH) snd_(v,0);
    LASTH=s;
  } else s=(I(ph,0x4070)&8) && I(ph,0x40B4)>=0;
  if(s && !(FRAME&3)) snd_(v,cop?1030:30);
}
/* postul (politie sau mafie) e al acestui calculator? 1=da */
__attribute__((used,cdecl)) int mine_(char*p){
  char*e=SENT,*n; if(!MP) return 1;
  for(n=(char*)I(e,0);n!=e;n=(char*)I(n,0)) if(I(n,0x60)&0x100){
    float x=D(n,0x138)-D(p,0x38),y=D(n,0x140)-D(p,0x40),d=x*x+y*y; int t=I(n,0x5C);
    if(t==1 && d<1500.0f*1500.0f && ((I(p,0xB0)^I(0x68C280,0))&1)) return 0;
    if((t==5||t==6) && d<200.0f*200.0f) return 0;
  }
  return 1;
}
