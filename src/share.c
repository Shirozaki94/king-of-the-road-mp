typedef unsigned u32; typedef unsigned char u8;
#define I(p,o) (*(int*)((char*)(p)+(o)))
#define TH __attribute__((thiscall))
#define FRAME (*(volatile int*)0x77EFBC)
#define NEXT (*(volatile int*)0x77EF10)    /* urmatorul numar de verificat */
#define MAGIC 0x4B4F5452
extern void TH ctor(void*); extern void TH fill(void*,int,void*,int); extern void TH post(void*,void*); extern void TH dtor(void*);
static void send_(int type,void*d,int n){ int m[16]; ctor(m); fill(m,type,d,n); post((void*)I(0x695C00,0),m); dtor(m); }
static void str_(char*d,char*s){ int i; for(i=0;i<23&&s[i];i++) d[i]=s[i]; d[i]=0; }
/* o masina de-a mea e anuntata din nou: celalalt PC o creeaza daca ii lipseste (regiunea a fost descarcata intre timp) */
__attribute__((used,cdecl)) void ann_(char*lv){
  int i,k=NEXT; char*v=0,*w=(char*)I(0x695C00,0),*r,*e; char b[0xFC]; char on[8];
  if((FRAME>>3)&7) for(i=0;i<1000&&!v;i++){
    if(++k>=1000) k=0;
    e=(char*)I(w,0x2C0+400+(k>=500?4:0)); if(!e) continue;
    e=(char*)I(e,(k%500)*4); if(!e||I(e,0)!=1) continue;
    v=(char*)I(e,0x1C); if(v&&I(v,0x184)) v=0;
  } else v=lv;
  NEXT=k; if(!v) return;
  r=v+0x110; while(I(r,0x2C)) r=(char*)I(r,0x2C);
  if(r==v+0x110||!I(r,0x24)) return;
  for(i=0;i<0xFC;i+=4) I(b,i)=0;
  str_(b,(char*)I(I(r,0x24),0x3C)); str_(b+0x18,(char*)I(r,0xC)); str_(b+0x30,(char*)0x6970EE + I(v,0x28B4)*0x970);
  for(i=0;i<48;i+=4) I(b,0x48+i)=I(v,0x204+i);
  I(b,0x82)=I(v,0x130); I(b,0x8C)=I(v,0x24); I(b,0x90)=MAGIC; if(*(u8*)0x66E62A) I(b,0xB0)=0x4D4F4400|(I(I(0x6CDBCC,0),0x518)!=0);  /* gazda: arcade sau simulator */ I(b,0x96)=I(v,0x168); I(b,0xA0)=I(v,0x17C);
  send_(0x384,b,0xFA);
  I(on,0)=I(v,0x17C); on[4]=1; send_(0x388,on,5);
}

/* ---- vehicul de vanzare predat celuilalt jucator, cand el sta langa el si eu nu ---- */
#define GIVE 0x45564947
#define GOT  0x21544F47
#define RVN  I(0x77EFF8,0)                 /* numarul camionului celuilalt jucator */
#define TKN  I(0x77EF14,0)                 /* ultimul vehicul preluat si cadrul */
#define TKF  I(0x77EF18,0)
#define SENT ((char*)I(0x68A8F0,0))
#define PF(v) ((float*)((char*)(v)+0x228))
extern void save_(void); extern void kill_(char*); extern void load_(int); extern void TH region_(void*,char*,void*,int);
typedef struct{int d[8];} loc_t; extern void deal_(char**,loc_t,int,int);
static char*ent_(int nr){ char*e; if(nr<0||nr>=500) return 0; e=(char*)I(I(0x695C00,0),0x2C0+400); return e?(char*)I(e,nr*4):0; }
static void cp_(void*d,void*s,int n){ int i; for(i=0;i<n;i+=4) I(d,i)=I(s,i); }
static float d2_(float*a,float*b){ float x=a[0]-b[0],y=a[1]-b[1]; return x*x+y*y; }
__attribute__((used,cdecl)) void give_(char*lv){
  char*e=ent_(RVN-100000),*rv,*n,*v,*o,*st,*r; char b[0x98]; float dr;
  if(!e||I(e,0)!=1||!(rv=(char*)I(e,0x1C))||!I(rv,0x184)) return;
  for(n=(char*)I(SENT,0);n!=SENT;n=(char*)I(n,0)){
    if(I(n,0x5C)!=9||(I(n,0x60)&0x20140)!=0x40) continue;
    e=ent_(I(n,0x54)-100000); if(!e||I(e,0)!=1) continue;
    v=(char*)I(e,0x1C); if(!v||I(v,0x184)||!I(e,0x18)) continue;
    dr=d2_(PF(v),PF(rv)); if(dr>225.0f||d2_(PF(v),PF(lv))<2.0f*dr+16.0f) continue;
    save_(); st=(char*)I(e,0x18); o=(char*)I(n,0x204); if(!o) return;
    r=v+0x110; while(I(r,0x2C)) r=(char*)I(r,0x2C); if(r==v+0x110||!I(r,0x24)) return;
    I(b,0)=I(st,0); I(b,4)=I(o,4); I(b,8)=I(o,0x28); I(b,0x8C)=I(n,0x54);
    str_(b+0x10,(char*)I(r,0xC)); str_(b+0x28,(char*)I(I(r,0x24),0x3C)); cp_(b+0x40,st+0xF8,48); cp_(b+0x70,n+0x28,28);
    I(b,0x90)=GIVE; send_(0x384,b,0x94); return;
  }
}
/* mesajele mele, venite in locul unui anunt de masina */
__attribute__((used,cdecl)) void recv_(char*b){
  char*lv=(char*)I(I(0x6D0FD8,0),0x268),*n,*e,*st; int nr=I(b,0x8C),i; loc_t l; char a[0x98];
  if(I(b,0x90)==GOT){
    for(n=(char*)I(SENT,0);n!=SENT;n=(char*)I(n,0)) if(I(n,0x54)==nr&&I(n,0x5C)==9&&!(I(n,0x60)&0x100)){ kill_(n); return; }
    return;
  }
  if(!lv||d2_((float*)(b+0x40+36),PF(lv))>625.0f) return;
  if(TKN!=nr||(u32)(FRAME-TKF)>1800u){
    cp_(&l,b+0x70,28); l.d[7]=-1; n=0; deal_(&n,l,0,I(b,4)); if(!n) return;
    TKN=nr; TKF=FRAME;
    I(n,0x64)=0x100; I(n,0x78)=I(n,0x7C)=-1; I(n,0x3CC)=0x68BE30; I(0x68BE34,0)++; I(0x68BE3C,0)++; I(n,0x60)|=0x40;
    if(I(n,0x204)) I(I(n,0x204),0x28)=I(b,8);
    e=ent_(I(n,0x54)-100000); st=e?(char*)I(e,0x18):0;
    if(st){ I(st,0)=I(b,0); for(i=0;i<32;i+=4) I(st,0x10+i)=0; str_(st+0x10,b+0x10); cp_(st+0xF8,b+0x40,48);
      region_((char*)I(0x695C00,0)+0x2C0,b+0x28,e,0); load_(I(n,0x54)); }
  }
  for(i=0;i<0x94;i+=4) I(a,i)=0; I(a,0x8C)=nr; I(a,0x90)=GOT; send_(0x384,a,0x94);
}
/* camionul dat la schimb nu are loc de parcare (+0x78 = -1), iar jocul refuza sa-l vanda: ii imprumut un loc cat citeste pretul */
extern int slot_(int,int,char*); extern int info_(char*,char*);
__attribute__((used,cdecl)) int buy_(char*n,char*i){
  int s[9],*p,k,r; char*pk;
  if(I(n,0x78)!=-1) return info_(n,i);
  if(!I(n,0x204)||!(I(n,0x60)&0x40)) return -1;
  pk=(char*)I(I(0x68BBF8,0),0); p=(int*)I(pk,0x1C); if(!p) return -1;
  for(k=0;k<9;k++) s[k]=p[k];
  p[1]=1; p[2]=(int)n; I(i,0x30)=-1; I(i,0x34)=0; slot_(0,0,i);
  for(k=0;k<9;k++) p[k]=s[k];
  return 0;
}
