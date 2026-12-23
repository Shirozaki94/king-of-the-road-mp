typedef unsigned u32; typedef unsigned char u8;
#define MP (*(volatile u8*)0x68C27C)
#define I(p,o) (*(int*)((char*)(p)+(o)))
#define D(p,o) (*(double*)((char*)(p)+(o)))
#define F(p,o) ((float*)((char*)(p)+(o)))
#define TH __attribute__((thiscall))
#define FRAME (*(volatile int*)0x77EFBC)   /* cadre, crescut la fiecare cadru */
#define LASTH (*(volatile int*)0x77EFF0)   /* claxonul jucatorului era apasat */
#define SIG 0x51BC                         /* la politie: girofar + sirena; la restul: claxon */
#define PEND  (*(volatile int*)0x77EFF4)   /* evenimentul de drum anuntat de gazda, 1.. */
#define SERVER (*(volatile u8*)0x66E62A)
#define EV0 (*(char***)0x68BB78)           /* lista evenimentelor de drum: caderi de pietre, inundatii, lucrari */
#define EV1 (*(char***)0x68BB7C)
#define SENT ((char*)I(0x68A8F0,0))
extern void TH ctor(void*); extern void TH fill(void*,int,void*,int); extern void TH post(void*,void*); extern void TH dtor(void*);
extern void*TH hornof(void*); extern void TH play3d(void*,float,float,float,int,int,int,int,int); extern int TH keyheld(void*,int);
__attribute__((used,noinline,cdecl)) void snd_(char*v,int on){
  int msg[16], d[5]={I(v,0x4B4),9,SIG,4,on};
  ctor(msg);
  fill(msg,*(short*)0x67C04A,d,20);
  post((void*)I(0x6EE15C,0),msg);
  dtor(msg);
}
__attribute__((used,cdecl)) void sig_(char*cv){
  char*v=cv-0x10,*lv=(char*)I(I(0x6D0FD8,0),0x268),*a,*ph; int cop,s,*g=(int*)(v+SIG);
  if(!MP||!lv) return;
  if(I(cv,0x174)){                         /* copia masinii de pe celalalt calculator */
    s=*g; if(s>>16){ PEND=s>>16; s&=0xffff; *g=s; } if(!s) return; --s; *g=s==1000?0:s;  /* fara vesti noi timp de 30 de cadre: se stinge singur */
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
    if(SERVER && !(FRAME&63)){ char**e; int i=0; for(e=EV0;e!=EV1;e++){ i++; if(e[0][0x1C]) snd_(v,i<<16); } }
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

/* celalalt calculator porneste evenimentul gazdei, daca jucatorul lui nu e chiar acolo */
extern char far_(char*); extern void start_(char*);
__attribute__((used,cdecl)) void evt_(void){
  char**e=EV0+PEND-1;
  if(!MP||SERVER||!PEND||e>=EV1||e[0][0x1C]) return;
  if(far_(*e)) start_(*e);
}
/* harta: jucatorii si oponentii mei; 1=deseneaza */
__attribute__((used,cdecl)) int map_(char*n){
  char**q; if(!MP) return I(n,0x60)&0x80;
  if(I(n,0x5C)==1) return 1;
  for(q=*(char***)0x6898E0;q!=*(char***)0x6898E4;q++) if(*q==n) return 1;
  return 0;
}

/* parcari: fiecare calculator foloseste locurile lui, din doua in doua, ca masinile de vanzare si soferii de angajat sa nu se suprapuna */
__attribute__((used,cdecl)) void slot_(char***vec,char*park){
  char**r,**w; int p=0; char**L=*(char***)0x68BBF8;
  if(!MP) return;
  *(int*)0x68C0B0=10;                      /* soferi de angajat, pe calculator (erau 20) */
  while(L[p]!=park) p++;
  w=vec[0];
  for(r=w;r!=vec[1];r++) if(!(((*r-*(char**)(park+0x1C))/36+p+I(0x68C280,0))&1)) *w++=*r;
  vec[1]=w;
}
__attribute__((used,cdecl)) void quota_(void){ int*q=(int*)0x68BE30; if(MP){ q[2]=10; q[6]=3; q[10]=3; } }
