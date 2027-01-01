/* v17: continuare / joc nou, masina mica in meniu, bani intre jucatori, distanta pana la coleg, Alt+Tab */
typedef unsigned u32; typedef unsigned char u8;
#define I(p,o) (*(int*)((char*)(p)+(o)))
#define F(p,o) (*(float*)((char*)(p)+(o)))
#define D(p,o) (*(double*)((char*)(p)+(o)))
#define TH __attribute__((thiscall))
#define STD __attribute__((stdcall))
#define USED __attribute__((used,cdecl))
#define NK __attribute__((naked,used))
#define FRAME I(0x77EFBC,0)
int bg_;
#define RVN I(0x77EFF8,0)                       /* numarul camionului celuilalt jucator */
#define MP (*(volatile u8*)0x68C27C)
#define NLIST 21
#define CONT 21                                 /* pozitia CONTINUA */
#define SAVE_ID1 0x31565354                     /* 'TSV1': fara starea vehiculului */
#define SAVE_ID 0x32565354                      /* 'TSV2' */
#define NST 49                                  /* starea vehiculului, exact ce salveaza jocul in single-player: caroserie, uzura, benzina */
#define KORT 0x4B4F5452
#define GIVE 0x45564947
#define GOT 0x21544F47
#define BANI 0x494E4142
#define SUM 1000

extern int sprintf_(char*,const char*,...); extern int mask_(char*); extern void blit_(int,int,int,int,int); extern void text_(int,int,int,int,char*,int,int);
extern void toast_(char*); extern void money_(char*,double); extern void hud0_(int); extern void recv_(char*); extern int TH look_(char*,int);
extern void TH ctor(void*); extern void TH fill(void*,int,void*,int); extern void TH post(void*,void*); extern void TH dtor(void*);
#define CREATE ((int STD(*)(const char*,u32,u32,void*,u32,u32,int))I(0x64A23C,0))
#define READ ((int STD(*)(int,void*,u32,u32*,void*))I(0x64A22C,0))
#define WRITE ((int STD(*)(int,const void*,u32,u32*,void*))I(0x64A128,0))
#define CLOSE ((int STD(*)(int))I(0x64A240,0))

#define SLEEP ((void STD(*)(u32))I(0x64A298,0))
typedef struct { int id; double money; char model[32], tech[24]; float st[NST]; } save_t;
extern void TH vget_(char*,float*); extern void TH vset_(char*,float*);
static int stok_(const float*f){ int i; for(i=0;i<NST;i++) if(!(f[i]>-1e7f&&f[i]<1e7f)) return 0; return 1; }
static save_t SV,NEW;                           /* cel de pe disc, starea la inceputul unui joc nou */
static int HAVE,PEND,ON,FRESH,PICS[4][6],GKEY,RT; static float RP[2];
static const char FILE1[]="mp_save.dat",FILE2[]="mp_save_vechi.dat";

static const struct { char type[22],tech[14]; signed char pic,label; } CAR[NLIST]={
 {"JEEP_TOYOTA_","Offroad",-1,1},{"ZIL_LORRY","ZilR",5,2},
 {"PETERBILT_TRACTOR","Peterbilt",0,0},{"MERCEDES_TRACTOR","Mercedes",1,0},{"FREIGHTLINER_TRACTOR","Freightliner",2,0},{"VOLVO_TRACTOR","Volvo",3,0},{"SCANIA_TRACTOR","Scania",4,0},{"ZIL_TRACTOR","Zil",5,0},
 {"DAF_TRACTOR","Daf",6,0},{"KAMAZ_TRACTOR","Kamaz",7,0},{"RENAULT_TRACTOR","Renault",8,0},{"KENWORTH_TRACTOR","Kenworth",9,0},{"MACK_TRACTOR","Mack",10,0},
 {"DAF_LORRY","DafR",6,2},{"GAZEL_LORRY","Sobol",11,2},{"KAMAZ_LORRY","KamazR",7,2},{"MERCEDES_LORRY","MercedesR",1,2},{"RENAULT_LORRY","RenaultR",8,2},{"SCANIA_LORRY","ScaniaR",4,2},{"STORM_LORRY","StormR",12,2},{"VOLVO_LORRY","VolvoR",3,2}};
static const char JEEP[2][6]={"GREEN","BLACK"};   /* masina de start din campanie: verde; COLOUR o da si neagra */
static const char XPIC[6][8]={"Sobol","Storm","Patrol","Bmw","Gaz","Inter"};      /* pozele 11..16 */
static const struct { char pre[14]; char pic; } OTHER[6]={{"JEEP_N",13},{"BMW_",14},{"GAZEL_",15},{"INTERN",16},{"URAGAN",12},{"CAYMAN",-1}};

static int same_(const char*a,const char*b){ while(*a&&*a==*b) a++,b++; return *a==*b; }
static int starts_(const char*a,const char*pre){ while(*pre) if(*a++!=*pre++) return 0; return 1; }
static void copy_(char*d,const char*s,int n){ int i=0; for(;i<n-1&&s[i];i++) d[i]=s[i]; for(;i<n;i++) d[i]=0; }
static int bad_(int p){ return p<0x10000; }

static void load_(void){
  int f,k; u32 n=0; save_t s; HAVE=0;
  f=CREATE(FILE1,0x80000000u,1,0,3,0,0); if(f==-1) return;
  k=READ(f,&s,sizeof s,&n,0); CLOSE(f);
  if(!k||!(n==sizeof s&&s.id==SAVE_ID&&stok_(s.st))&&!(n==68&&s.id==SAVE_ID1)||s.model[31]||s.tech[23]||!(s.money>=-1e9&&s.money<=1e12)||!s.model[0]) return;
  SV=s; HAVE=1;
}
static int store_(const char*name,const save_t*s){
  u32 n=0; int k,f=CREATE(name,0x40000000u,0,0,2,0,0); if(f==-1) return 0;
  k=WRITE(f,s,sizeof *s,&n,0); CLOSE(f); return k&&n==sizeof *s;
}

/* ---- meniul MULTIPLAYER ---- */
USED void minit_(char*t){                       /* t+0x328 pozitia, t+0x32C culoarea */
  int i,k; char b[40]; 
  for(k=0;k<6;k++) for(i=0;i<4;i++){ sprintf_(b,(char*)0x676354,XPIC[k],i); PICS[i][k]=mask_(b); }
  load_(); I(t,0x328)=HAVE?CONT:1; I(t,0x32C)=0;
}
USED void mstep_(char*t,int d){                 /* t = obiect+0x40 */
  int n=HAVE?NLIST+1:NLIST,k=I(t,0x2E8)+d; I(t,0x2E8)=k<0?n-1:k>=n?0:k;
}
static int spic_(int*col){                      /* poza vehiculului salvat */
  int i,k; char*m=SV.model; for(i=0;m[i+1];i++); *col=m[i]>='1'&&m[i]<='4'?m[i]-'1':0;
  for(k=1;k<NLIST;k++) if(starts_(m,CAR[k].type)) return CAR[k].pic;
  for(k=0;k<6;k++) if(starts_(m,OTHER[k].pre)) return OTHER[k].pic;
  return -1;
}
USED void mdraw_(char*t){
  int s=I(t,-0x34),k=I(t,0x2E8),c=I(t,0x2EC)&3,p,h=0,f=I(0x6CDC84,0); char b[40]; const char*l=0;
  if(k==CONT) p=spic_(&c); else { p=CAR[k].pic; l=CAR[k].label==2?"CAMION":0; }
  if(p>=0&&p<11) h=I(t,0x134+(c+p*4)*4); else if(p>=11) h=PICS[c][p-11];
  if(h) blit_(s,0x168,0x86,h,-1);
  if(k==CONT){
    text_(s,0x1F6,0x134,f,"CONTINUA",6,0); sprintf_(b,"$%d",(int)SV.money); text_(s,0x1F6,0x143,f,b,6,0);
    if(p<0) text_(s,0x198,0xC8,f,same_(SV.tech,"Offroad")?"TOYOTA":SV.tech,6,0);
  } else {
    if(!k){ text_(s,0x19E,0xC0,f,"TOYOTA",6,0); text_(s,0x180,0xD2,f,"MASINA DE START",6,0); text_(s,0x180,0xE4,f,c&1?"    NEAGRA":"    VERDE",6,0); }
    if(k==1) text_(s,0x17C,0x112,f,"CAMION DE START",6,0); else if(l) text_(s,0x1A0,0x112,f,(char*)l,6,0);
    if(HAVE) text_(s,0x1F6,0x134,f,"JOC NOU",6,0);
  }
}
/* numele modelului ales; se cere o singura data, la pornirea partidei */
USED char* name_(void){
  char*m=(char*)I(0x6CDBF4,0),*b=(char*)0x6CD90C; int k=I(m,0x328),c=I(m,0x32C)&3;
  ON=0; RT=0; FRESH=0;
  if(k==CONT&&HAVE){ PEND=1; copy_(b,SV.model,32); return b; }
  if(k<0||k>=NLIST) k=1;
  PEND=2; if(!k) sprintf_(b,"%s%s",CAR[0].type,JEEP[c&1]); else sprintf_(b,"%s%d",CAR[k].type,c+1);
  return b;
}
USED int tech_(void){
  char*m=(char*)I(0x6CDBF4,0); int k=I(m,0x328),i,n=I(0x6CD28C,0); const char*t;
  if(k==CONT&&HAVE) t=SV.tech; else { if(k<0||k>=NLIST) k=1; t=CAR[k].tech; }
  for(i=0;i<n;i++) if(same_(t,(char*)0x6970C6+i*0x970)) return i;
  return 0;
}

/* ---- in joc, la fiecare cadru, pentru camionul meu ---- */
static int state_(char*n,save_t*s){
  int o=I(n,0x204),t=I(0x68BF38,0),x; if(bad_(o)||bad_(t)) return 0;
  if((u32)I(o,4)>=(u32)((I(0x68BF3C,0)-t)>>2)) return 0;
  x=I(t,I(o,4)*4); if(bad_(x)||bad_(I(x,8))||bad_(I(x,0x14))||bad_(I(I(x,8),0xC))) return 0;
  s->id=SAVE_ID; for(x=0;x<NST;x++) s->st[x]=0; x=I(t,I(o,4)*4); s->money=D(n,0x88); copy_(s->model,(char*)I(I(x,8),0xC),32); copy_(s->tech,(char*)I(x,0x14),24); return 1;
}
static int equal_(const save_t*a,const save_t*b){ return a->money==b->money&&same_(a->model,b->model); }
static u32 STT;
static int worn_(const save_t*a,const save_t*b){   /* benzina sau avariile s-au schimbat, cel mult o salvare la 10 s */
  int i; if(((u32 STD(*)(void))I(0x64A4BC,0))()-STT<10000) return 0;
  for(i=0;i<NST;i++) if(a->st[i]!=b->st[i]) return 1; return 0;
}
static char* other_(void){                      /* camionul celuilalt, daca e incarcat aici */
  char*e; int k=RVN-100000; if((u32)k>=500) return 0;
  e=(char*)I(I(0x695C00,0),0x2C0+400); if(!e) return 0; e=(char*)I(e,k*4); if(!e||I(e,0)!=1) return 0;
  e=(char*)I(e,0x1C); return e&&I(e,0x184)?e:0;
}
static float dist_(char*lv){ float x=RP[0]-F(lv,0x228),y=RP[1]-F(lv,0x22C); return __builtin_sqrtf(x*x+y*y); }
static void send_(int type,void*d,int n){ int m[16]; ctor(m); fill(m,type,d,n); post((void*)I(0x695C00,0),m); dtor(m); }

/* cate cadre pe secunda, in warn.log la 10 secunde: media si cea mai proasta secunda, cu locul ei */
static u32 PT,PF,PT1,PF1; static int PM,PX,PY;
static void fps_(char*lv){
  u32 t=((u32 STD(*)(void))I(0x64A4BC,0))(),f=FRAME; int k; char b[96];
  if(bg_||!PT||t-PT1>5000){ PT=PT1=t; PF=PF1=f; PM=999; return; }
  if(t-PT1>=1000){ k=(f-PF1)*1000/(t-PT1); if(k<PM){ PM=k; PX=(int)F(lv,0x228); PY=(int)F(lv,0x22C); } PT1=t; PF1=f; }
  if(t-PT>=10000){
    sprintf_(b,"cadre/s %d, minim %d la %d %d, harta %d, benzina %d%%",(int)((f-PF)*1000/(t-PT)),PM,PX,PY,I(I(0x6CDBCC,0),0x50C),I(lv,0x5460)?(int)(F(I(lv,0x5460),0x3F14)*100):-1);
    ((void(*)(char*,int))0x5D2250)(b,0); PT=t; PF=f; PM=999;
  }
}
/* Un NPC are fizica doar la sub 80 m de jucatorul care il conduce si o pierde la 100-300 m: dincolo e mutat pe sine, prin orice.
   In doi, conteaza cel mai apropiat dintre jucatori. */
static float gap_(char*v){
  char*o; float x,y; if(!MP||!(o=other_())) return 1e9f;
  x=F(v,0x228)-F(o,0x228); y=F(v,0x22C)-F(o,0x22C); return x*x+y*y;
}
/* ---- soferii conduc cat le tine camionul lor (v18.4) ----
   Fiecare sofer AI are in joc fisa camionului (nod +0x204): model, date tehnice si imbunatatiri, folosite de aceeasi fizica ca la jucator.
   Lista de imbunatatiri era mereu goala, iar viteza dorita era 108 km/h pentru orice concurent. */
static u32 seed_(char*n){ u32 h=(u32)(I(n,0x54)-100000)*2654435761u; return h>>8; }     /* firea soferului: mereu aceeasi pentru acelasi sofer */
static float VM[64],RV[500]; static int RN[500]; static u32 RS[500];
static float top_(int t,float load){             /* viteza maxima a camionului, calculata de joc din motor, cutie si greutate */
  int g; float a; if((u32)t>=64) return 40.0f;
  if(VM[t]==0) VM[t]=(float)((double(*)(int,float,int*,float*))0x506F90)(t,load,&g,&a); return VM[t]>10.0f?VM[t]:40.0f;
}
static int rec_(char*n){ int o=I(n,0x204); return bad_(o)||bad_(o=I(o,0x10))?0:o; }
#define TUNED(n) (rec_(n)&&I(rec_(n),0)>0)
#define VLIM 37.5f                               /* 135 km/h: cat pot opri in cei 150 m la care vad drumul */
/* viteza dorita pe drum liber; loc = vehiculul, daca e incarcat */
static float wish_(char*n,int tech,float load){
  float h=(seed_(n)&255)/255.0f,v;
  if(!(I(n,0x60)&0x80)) return 20.0f*(0.85f+0.35f*h);         /* sofer obisnuit: 61-86 km/h */
  v=top_(tech,load); if(TUNED(n)) v*=1.15f; if(v>VLIM) v=VLIM; return v*(0.92f+0.08f*h);
}
USED void aim_(char*n,double*a,double*b){        /* 0x4D4660: a = viteza in curbe si trafic, b = pe drum drept */
  int k=I(n,0x54)-100000,e; float v; if(!MP||(u32)k>=500||!(e=I(I(I(0x695C00,0),0x2C0+400),k*4))||bad_(e=I(e,0x1C))||I(n,0x5C)==1) return;
  k=I(e,0x5460); v=wish_(n,I(e,0x28B4),k?F(k,0x2640):7000.0f);
  if(I(n,0x60)&0x80){ if(*a>=29.9) *a=v; *b=v; } else if(*a>=19.9&&*a<=20.1) *a=v;
}
USED void up_(char*v){                           /* vehicul nou cu fizica: imbunatatirile soferului */
  char*n=(char*)I(v,0x509C); int r; u32 h;
  if(MP&&!bad_((int)n)&&n!=(char*)I(0x68A8F0,0)&&I(n,0x5C)==2&&(r=rec_(n))){ h=seed_(n)>>8; I(r,0)=h&1; I(r,13*16)=h&1; I(r,9*16)=(h&6)==2; }
  ((void(*)(char*))0x51F7E0)(v);
}
/* Un concurent incarcat merge mereu cu fizica, oricat de departe e; daca se blocheaza departe de jucatori, jocul il repune pe drum. */
static u32 RST[500];
static int opp_(char*v){ char*n=(char*)I(v,0x509C); return MP&&!bad_((int)n)&&n!=(char*)I(0x68A8F0,0)&&(I(n,0x60)&0x80)?(I(n,0x54)-100000)%500+1:0; }
#define NOW (((u32 STD(*)(void))I(0x64A4BC,0))())
USED int fin_(char*v){ int k; if(((int(*)(char*))0x4CEE00)(v)||gap_(v)<80.0f*80.0f) return 1; k=opp_(v); return k&&NOW-RST[k-1]>8000; }
USED int fout_(char*v){
  float g; int p,k; if(!((int(*)(char*))0x4CEEA0)(v)) return 0;
  g=gap_(v); if(g<100.0f*100.0f) return 0; p=I(v,0x5460);
  if((k=opp_(v))){ if(F(p,0x332C)>1.0f){ RS[k-1]=NOW; return 0; } if(NOW-RS[k-1]<10000) return 0; RST[k-1]=NOW; return 1; }
  if(g>300.0f*300.0f) return 1;
  return D(p,0x40B8)<=0.5&&D(p,0x40B8)>=-0.5&&!(I(p,0x4070)&2);
}
/* 0x41AAA0 da drumul facut intr-un pas de un sofer fara fizica. Viteza sarea direct la cea dorita; acum creste si scade ca la un camion. */
USED double go_(char*n){
  double d=((double(*)(char*))0x41AAA0)(n),dt=((double(*)(void))0x401000)()-D(0x68C050,0); int k=I(n,0x54)-100000,i,t; float v,u,a; char*o;
  if(!MP||!(dt>1e-4)||dt>5.0) return d; v=(float)(d/dt);
  if((u32)k<500&&!bad_(i=I(I(0x695C00,0),0x2C0+400))&&!bad_(i=I(i,k*4))&&I(i,0)==1){
    if(RN[k]!=(int)n){ RN[k]=(int)n; RV[k]=v; return d; }
    u=RV[k]; a=1.1f*(float)dt; if(TUNED(n)) a*=1.3f; if(v>u+a) v=u+a; a=5.0f*(float)dt; if(v<u-a) v=u-a; RV[k]=v; return v*dt;
  }
  if(I(n,0x60)&0x80){                            /* concurent neincarcat: media camionului sau pe drum */
    o=(char*)I(n,0x204); if(bad_((int)o)||bad_(i=I(0x68BF38,0))||bad_(i=I(i,I(o,4)*4))||bad_(i=I(i,0x14))) return d;
    for(t=0;t<I(0x6CD28C,0)&&!same_((char*)i,(char*)0x6970C6+t*0x970);t++);
    v=top_(t,7000.0f); if(TUNED(n)) v*=1.15f;                   /* masurat cu fizica: 56-76 km/h in medie, cu curbe, trafic si intersectii */
    v=(12.5f+0.12f*v)*(0.92f+0.08f*(seed_(n)&255)/255.0f); return v*dt*(d/dt/13.888889);
  }
  return d;
}
/* Traficul e sters cand e la peste 330 m de jucatorul care il conduce. Nu si daca celalalt jucator e langa el. n = nod + 8 */
USED void mark_(char*n,int bit){
  int k=I(n,0x4C)-100000,w,e; if(MP&&(u32)k<500&&(w=I(0x695C00,0))&&(e=I(I(w,0x2C0+400),k*4))&&I(e,0)==1&&(e=I(e,0x1C))&&gap_((char*)e)<330.0f*330.0f) return;
  I(n,0x58)|=bit;
}
NK void mark0_(void){ __asm__("push %esi; push %eax; call mark_; add $8,%esp; ret"); }
/* Soferii AI citesc locul si viteza altor masini din +0x50A0 (matrice) si +0x50DC. Doar masinile conduse aici le improspatau:
   copiile ramaneau unde au aparut, deci NPC-urile nu le vedeau si treceau prin ele. */
static void seen_(void){
  char*w=(char*)I(0x695C00,0),*t,*e; int i,k; if(!w||!(t=(char*)I(w,0x2C0+400))) return;
  for(i=0;i<500;i++){
    if(!(e=(char*)I(t,i*4))||I(e,0)!=1||!(e=(char*)I(e,0x1C))) continue;
    if((k=I(e,0x5460))&&I(I(e,0x509C),0x60)&1){ RN[i]=I(e,0x509C); RV[i]=F(k,0x332C); }
    if(!I(e,0x184)) continue;
    for(k=0;k<48;k+=4) I(e,0x50A0+k)=I(e,0x204+k);
    for(k=0;k<12;k+=4) I(e,0x50DC+k)=I(e,0x1B0+k);
  }
}
/* Doua masini intrate una in alta se tin pe loc la nesfarsit (viteza au, locul nu se schimba). Dupa 3 s de gaz pe loc,
   ciocnirile cu masina intrata lateral in camionul meu sunt ignorate pana ne despartim. STK = obiectul fizic (vehicul + 0x10). */
int stk_; static float KX,KY; static u32 KT;
static void unstick_(char*lv){
  char*t,*e,*b=0; int i; float x,y,d,m=49.0f; u32 now=((u32 STD(*)(void))I(0x64A4BC,0))();
  if(!(t=(char*)I(I(0x695C00,0),0x2C0+400))) return;
  if(stk_){                                      /* inca lipiti? masina poate sa fi disparut intre timp */
    for(i=0;i<500;i++) if((e=(char*)I(t,i*4))&&I(e,0)==1&&(e=(char*)I(e,0x1C))&&(int)(e+0x10)==stk_){ x=F(e,0x228)-F(lv,0x228); y=F(e,0x22C)-F(lv,0x22C); if(x*x+y*y<100.0f) return; }
    stk_=0; KT=now; return;
  }
  x=F(lv,0x228)-KX; y=F(lv,0x22C)-KY; i=I(lv,0x5460);
  if(x*x+y*y>0.04f||!i||!*(short*)(i+0x2714)){   /* se misca sau nu apasa pe gaz */ KX=F(lv,0x228); KY=F(lv,0x22C); KT=now; return; }
  if(now-KT<3000) return;
  for(i=0;i<500;i++) if((e=(char*)I(t,i*4))&&I(e,0)==1&&(e=(char*)I(e,0x1C))&&e!=lv){ x=F(e,0x228)-F(lv,0x228); y=F(e,0x22C)-F(lv,0x22C); d=x*F(lv,0x210)+y*F(lv,0x214); x=y*F(lv,0x210)-x*F(lv,0x214); if(d<4.5f&&d>-4.5f&&x<3.0f&&x>-3.0f&&d*d+x*x<m){ m=d*d+x*x; b=e; } }
  KT=now; if(b){ stk_=(int)(b+0x10); ((void(*)(char*,int))0x5D2250)("camion blocat in alta masina: eliberat",0); }
}
NK void pair_(void){ __asm__("movl stk_,%eax; testl %eax,%eax; je 1f; cmpl %eax,%esi; je 2f; cmpl %eax,%edi; je 2f; 1: movl $0x590c37,%eax; jmp *%eax; 2: movl $0x590d40,%eax; jmp *%eax"); }
/* ---- toata harta in memorie (v19) ----
   Jocul tine o lista de module (lume +0x1D4) si le leaga prin portaluri (nod tip 14, +0x28 bitul 2: +0x80 camera tinta, +0x84 numele modulului), dar inainte de fiecare incarcare le descarca pe cele vechi.
   Acum nu mai descarca nimic; cand incarcatorul din fundal e liber, primeste urmatorul modul legat de cele deja incarcate, pornind de la jucator. */
/* 0x57C0F0: numarul de ordine al unui obiect mobil (100-399). Cand toate cele 300 sunt ocupate jocul se inchidea; acum le imparte. */
USED int prio_(void){ u8*b=(u8*)0x6F5344; static u32 k; int i; for(i=0;i<300;i++) if(!b[i]) break; if(i<300) b[i]=1; else i=k++%300; return I(0x67C04C,0)=i+100; }
/* distanta de desenare: ceata si planul indepartat, de VAD ori mai departe decat scrie in WEATHER.INI pentru vremea de acum */
USED volatile float vadt;   /* test: alta valoare pusa din afara */
static void harta_(void);
USED void dep_(double*v){ if(!MP) harta_();   /* in multiplayer o cheama tick_ */
  float k=vadt; if(k<=0) k=6; v[2]*=k; v[3]*=k; if(k!=1) v[4]=v[2]; }
NK void s_dep(void){ __asm__("pushal; movl 0x50(%esi),%eax; pushl 0x1d8(%eax); call dep_; popl %eax; popal; movl 0x200(%esi),%eax; jmp 0x5a8f5f"); }   /* dupa ce cerul si-a luat ceata lui */
/* jocul crede ca un vehicul incarcat e langa jucator (asa era cand tinea doar zona lui). Aici: incarcat SI la sub 1 km de unul din jucatori */
USED int aprp_(int nr){
  char*e,*v,*lv=(char*)I(0x6952A0,0); int k=nr-100000; float x,y; if(!((int(*)(int))0x4D89A0)(nr)) return 0;
  if((u32)k>=500||!lv||!(e=(char*)I(I(0x695C00,0),0x2C0+400))||!(e=(char*)I(e,k*4))||!(v=(char*)I(e,0x1C))) return 1;
  x=F(v,0x228)-F(lv,0x228); y=F(v,0x22C)-F(lv,0x22C); if(x*x+y*y<1e6f) return 1;
  if(!I(0x68C27C,0)||!RT) return 0; x=F(v,0x228)-RP[0]; y=F(v,0x22C)-RP[1]; return x*x+y*y<1e6f;
}
static int WLD,NMOD,DONE; static char*WANT;
static int port_(char*n,int c){ if(I(n,0x10)==14&&(I(n,0x28)&2)&&!I(n,0x80)&&!WANT&&n[0x84]) WANT=n+0x84; return -1; }
/* 0x5D8D70, mutarea in alta zona (respawn, incarcarea unei salvari): daca zona e deja in memorie, doar schimba camera; altfel o incarca, fara sa mai descarce ceva */
USED int salt_(char*w,char*name,char*room){
  int l,m,r,i; if(!w||!(l=I(w,0x1E4))||!I(w,0x1E8)) return 0;
  if(I(l,0x14)){ for(i=0;i<3000&&!*(volatile int*)(l+0x10);i++) ((void STD(*)(int))I(0x64a298,0))(5); if(I(l,0x10)) ((void TH(*)(int))0x5E3AC0)(l); }
  if(!(m=((int TH(*)(char*,char*))0x5D8940)(w,name))) return 0;
  if((r=((int TH(*)(int,char*))0x5EE9C0)(m,room))) I(I(w,0x1E8),0x4C)=r;
  I(l,8)=-1; return m;
}
NK void s_salt(void){ __asm__("pushl 8(%esp); pushl 8(%esp); pushl %ecx; call salt_; popl %ecx; addl $8,%esp; testl %eax,%eax; jne 1f; subl $0x2a4,%esp; jmp 0x5d8d76; 1: ret $8"); }
typedef unsigned short u16; static volatile int QBY; static void nlog_(const char*f,int a,int b);   /* din net.c */
/* 0x5C2AB0 trimitea la fiecare cadru pozitia si starea tuturor obiectelor proprii (masini, semiremorci, tomberoane): cu cat mai multe cadre, cu atat mai mult trafic.
   De la v23 conteaza timpul: fiecare obiect pleaca la un numar de milisecunde, dupa distanta fata de celalalt jucator si dupa cat se misca.
   Treapta TR urca singura cand conexiunea nu tine pasul (octeti care asteapta, QBY) si coboara cand merge iar; pozitiile vechi nu se mai aduna in coada. */
static u8 RAR[14000]; static int STAT[2000]; static u16 SMIS[2000]; static u32 TN,TP,TSUS,TLIB; static int TR,FRV,TPEN;
static const u16 PER[7][4]={{0,0,33,66},{33,33,80,160},{66,133,250,400},{250,500,1000,1500},{800,1500,2500,4000},{500,1000,2000,3000},{4000,6000,8000,10000}};   /* camionul meu, sub 300 m, sub 1 km, sub 2,5 km, mai departe, pe loc, pe loc si departe */
static void treapta_(void){
  TP=TN; TN=((u32 STD(*)(void))I(0x64A4BC,0))(); FRV=FRAME; if(QBY>2500) TLIB=TN;
  if(QBY>7000&&TR<3&&TN-TSUS>400){ TR++; TSUS=TN; TPEN=TPEN?TPEN<32000?TPEN*2:TPEN:4000; nlog_("Internetul nu tine pasul: trimit mai rar (treapta %d, %d octeti in asteptare)",TR,QBY); }
  else if(TR&&(int)(TN-TLIB)>TPEN&&(int)(TN-TSUS)>TPEN){ TR--; TSUS=TN; nlog_("Internetul merge iar: treapta %d",TR,0); }
  else if(!TR&&TPEN&&TN-TSUS>120000) TPEN=0;
}
USED int rar_(char*o){
  int id=I(o,0xC),n=id/10-200000,s,h,eu,p; float m[12],x,y,d; if(!MP||n<0) return 1;
  if(FRV!=FRAME) treapta_();
  if(n<2000) s=n; else if((u32)(n-100000)<100000) s=2000+(n/1000*61+n%1000)%12000; else return 1;
  eu=100000+n==I((int)I(0x6952A0,0),0x168)||(I(0x6D0FD8,0)&&(p=I(I(0x6D0FD8,0),0x268))&&100000+n==I(p,0x168));
  if(I(o,0x10)==1&&I(o,0x14)&&id%10==1){
    ((void TH(*)(int,float*))0x5F1C30)(I(o,0x14),m); x=m[9]-RP[0]; y=m[10]-RP[1]; d=RT?x*x+y*y:2e6f;      /* celalalt inca incarca: fara graba */
    if(s>=2000) RAR[s]=d<22500.0f?2:6;
    else {
      h=((int)(m[9]*25)*73856093)^((int)(m[10]*25)*19349663)^((int)(m[11]*25)*83492791)^((int)(m[0]*300)*2654435)^((int)(m[1]*300)*40503);
      if(h!=STAT[s]){ STAT[s]=h; SMIS[s]=(u16)(TN>>4); }
      RAR[s]=d<9e4f?1:d<1e6f?2:d<6.25e6f?3:4;
      if((u16)((u16)(TN>>4)-SMIS[s])>62){ RAR[s]=RAR[s]<4?5:6; SMIS[s]=(u16)((TN>>4)-100); }   /* pe loc de peste o secunda */
    }
  }
  if(eu) return !(p=PER[0][TR])||TN/p!=TP/p;
  if(QBY>24000) return 0;
  if(!(p=PER[RAR[s]][TR])) return 1;
  h=(n*7919u)%p; return (TN+h)/p!=(TP+h)/p;
}
/* 0x46DEC1: mesajul 0x3E0, fisa AI a fiecarui sofer propriu (stare, drum, viteza), pleca la fiecare cadru pentru toti: peste jumatate din trafic.
   Acum: schimbare de stare -> imediat; doar pozitia/viteza -> dupa distanta; nimic schimbat -> la 2 secunde. n = nodul (locul la +0x138) */
static struct { int n,a,b; u32 t; } AIT[1024];
USED int ai_(int n,u8*b,int l){
  int i,k,a=5381,c=5381,p; float x,y,d; u32 dt; if(!MP||!RT) return 1; if(FRV!=FRAME) treapta_();
  for(k=4;k<l&&b[k];k++); k+=17; if(k>l) return 1;
  for(i=0;i<k;i++) a=a*33^b[i]; for(;i<l;i++) c=c*33^b[i];
  for(i=(u32)n/8%1024,p=0;AIT[i].n&&AIT[i].n!=n&&p<40;p++) i=(i+1)%1024;
  if(AIT[i].n!=n||AIT[i].a!=a) goto da;
  dt=TN-AIT[i].t; x=(float)D(n,0x138)-RP[0]; y=(float)D(n,0x140)-RP[1]; d=x*x+y*y;
  if(AIT[i].b==c?dt<2000:dt<(u32)((d<1e6f?100:500)<<TR)) return 0;
da: AIT[i].n=n; AIT[i].a=a; AIT[i].b=c; AIT[i].t=TN; return 1;
}
NK void s_ai(void){ __asm__("movl 0xc(%esp),%eax; movl 8(%esp),%edx; pushl %ecx; pushl %eax; pushl %edx; pushl 0x30(%esp); call ai_; addl $12,%esp; popl %ecx; testl %eax,%eax; je 1f; movl $fill,%eax; jmp *%eax; 1: ret $12"); }
NK void s_rar(void){ __asm__("pushl %ecx; pushl %ecx; call rar_; popl %ecx; popl %ecx; testl %eax,%eax; je 1f; movl $0x5c2b80,%eax; jmp *%eax; 1: ret $4"); }
static int LUNG; static u32 HN;
static void harta_(void){
  int w=I(0x695C00,0),l,m,k,n=0; char*q; u32 now=((u32 STD(*)(void))I(0x64A4BC,0))();
  if((int)(now-HN)<0||!w||!(l=I(w,0x1E4))||!(m=I(w,0x1D4))||!I(w,0x1E8)||!I(I(w,0x1E8),0x4C)) return;
  for(k=m;k&&n<99;k=I(k,8)) n++;
  if(WLD!=w||n<LUNG){ WLD=w; NMOD=DONE=LUNG=0; HN=now+3000; return; } LUNG=n; if(DONE){ HN=now+1000; return; }
  if(I(l,0x14)){ if(I(l,0x10)) ((int TH(*)(int,int,char*))0x5E3B00)(l,0xFFF,(char*)I(l,0x14)); return; }
  for(WANT=0,k=0;m&&k<64&&!WANT;m=I(m,8),k++) ((void TH(*)(int,void*,int))0x5EA330)(m,(void*)port_,0);
  if(!(q=WANT)){ DONE=1; return; }
  I(l,8)=0; ((int TH(*)(int,int,char*))0x5E3B00)(l,0xFFF,q); if(I(l,0x14)) NMOD++; HN=now+100;
}
/* ambuteiaje (v22): cand peste 2 masini stau blocate, jocul descarca TOT traficul aflat la peste 450 m de jucator (0x424E0D).
   Acum descarca doar masinile din coada, si numai daca sunt la peste 450 m si de celalalt jucator. 0x4202DA trece prin lista cozii. */
static int JN[64],jn_; static double JT;
USED void jamn_(int n){ double t=D(0x689780,0); if(t!=JT){ JT=t; jn_=0; } if(jn_<64) JN[jn_++]=n; }
USED int jam_(int n){
  int i,k; char*e,*v; float x,y; for(i=0;i<jn_&&JN[i]!=n;i++); if(i==jn_) return 0;
  k=I(n+8,0x4C)-100000; if(!MP||!RT||(u32)k>=500||!(e=(char*)I(I(0x695C00,0),0x2C0+400))||!(e=(char*)I(e,k*4))||!(v=(char*)I(e,0x1C))) return 1;
  x=F(v,0x228)-RP[0]; y=F(v,0x22C)-RP[1]; return x*x+y*y>450.0f*450.0f;
}
NK void s_jamn(void){ __asm__("movl (%eax),%ecx; addl $4,%eax; movl 0x60(%ecx),%edi; testl $2,%edi; je 1f; pushal; pushl %ecx; call jamn_; popl %ecx; popal; 1: jmp 0x4202e2"); }
NK void s_jam(void){ __asm__("pushl 0x10(%esp); call jam_; popl %ecx; testl %eax,%eax; je 1f; movl $0,0x14(%esp); movl $0,0x18(%esp); 1: jmp 0x424e1d"); }
/* completarea soferilor de angajat (doar la client, din v15) alegea si camionagii cu marfa la bord; jocul se inchidea cu "Internal error 742" */
/* locul de start: gazda in SouthGate, al doilea jucator in parcarea de camioane din WestWood (langa locul 3) */
USED void loc_(int st){ if(st==1){ D(0x68A900,0)=-4058.2; D(0x68A908,0)=-2246.2; D(0x68A910,0)=31.0; } else D(0x68A900,0)+=15.0*st; }
USED int gol_(char*p){       /* p = nod+8; bitul 1 de la +0x59: condus de celalalt calculator */
  int o,w,ok=0; if(p[0x59]&1) return 0;
  for(o=0x1FC;o<=0x200;o+=4){ w=I(p,o); if(w&&I(w,4)!=-1){ ok=1; if(I(w,0x1C)!=I(w,0x20)) return 0; } }  /* camionul si semiremorca */
  return ok&&((char(*)(char*))0x4190A0)(p)!=0;
}
/* misiuni in doi, din v20. Marfa: inregistrari de 0x90 la [camion sau semiremorca]+0x1C..0x20; +0xC = orasul de destinatie.
   CONVOI: amandoi livreaza in acelasi oras la cel mult 3 minute distanta: +20% din plata fiecaruia.
   DUEL (tasta K la amandoi, marfa spre acelasi oras): primul care livreaza ia +30%. */
#define MIS 0x53494D21
#define TCONV 180000
static int MT=0,HT=0,MR,HR,DU,DT,MD,HD,MDP,NRM,MB,DROPB,DROPT,KKEY; static u32 MDT,HDT,HST,DUT,DROP,SST;   /* orasele sunt tinute +1; 0 = nimic */
static u32 acum_(void){ return ((u32 STD(*)(void))I(0x64A4BC,0))(); }
static char*oras_(int t){ int b=I(0x68BE20,0),p; if(t<1||!b||t>(I(0x68BE24,0)-b)/4||!(p=I(b,(t-1)*4))||!I(p,0xC)) return "?"; return (char*)I(p,0xC); }
static int marfa_(char*n,int*t){
  int w=I(n,0x208),b,e; if(!w||I(w,4)==-1) w=I(n,0x204); *t=0; if(!w||I(w,4)==-1) return 0;
  b=I(w,0x1C); e=I(w,0x20); if(!b||e<=b) return 0; *t=I(b,0xC)+1; return (e-b)/0x90;
}
static void mis_(int cmd,int t,int v){ int b[0x26],i; for(i=0;i<0x26;i++) b[i]=0; b[0]=cmd; b[1]=t; b[2]=v; b[0x24]=MIS; send_(0x384,b,0x94); }
/* comanda luata de unul apare si la celalalt, la aceeasi poarta. Poarta: 16 octeti in [oras]+0x1C (nod, 1 = descarcare, comanda de camion, comanda de masina);
   comanda: marfa, -1, -1, orasul, +0x10 expira la, +0x18 termen in secunde, +0x20 cota */
static int GB[12],GO,GP,GS,ML,HL; static u32 GT;
static int SL;
static int slot_(char*n){ int w=I(n,0x204),c=I(I(I(0x68BF38,0),I(w,4)*4),0x20); if(c==2||c==3) return 2; return ((char(*)(char*))0x4418E0)(n+8)?0:3; }
static void luata_(char*n){
  int w=I(n,0x208),e,b[0x26],i; if(!w||I(w,4)==-1) w=I(n,0x204); e=I(w,0x20)-0x90; for(i=0;i<0x26;i++) b[i]=0;
  b[0]=5; b[1]=I(e,0xC)+1; b[2]=slot_(n); b[3]=I(e,0); b[4]=I(e,4); b[5]=I(e,8); b[6]=I(e,0x1C); b[7]=I(e,0x10); D(b,0x20)=D(e,0x58); D(b,0x28)=D(e,0x60); b[0x24]=MIS;
  if(b[2]&&b[6]>=0) send_(0x384,b,0x94);
}
static void poarta_(u32 now){
  int t,a,z,o,k; if(!GB[0]) return; if(now-GT>120000){ GB[0]=0; return; }
  k=GB[7]; if(k<0||k>=(I(0x68BE24,0)-I(0x68BE20,0))/4){ GB[0]=0; return; }
  t=I(I(0x68BE20,0),k*4); a=I(t,0x1C); z=I(t,0x20);
  for(k=1;a<z;a+=16,k++) if(I(a,0)==GB[6]&&!(I(a,4)&1)&&(o=I(a,GB[2]*4))){
    I(o,0)=GB[3]; I(o,4)=GB[4]; I(o,8)=GB[5]; I(o,0xC)=GB[1]-1; D(o,0x10)=((double(*)(void))0x401000)()+900.0; D(o,0x18)=D(GB,0x20); D(o,0x20)=D(GB,0x28);
    GO=GB[7]+1; GP=k; GS=GB[2]; GB[0]=0; return;
  }
}
/* linia dreapta pana la locul de descarcare din oras, cand jocul nu stie distanta pe drum */
static int linie_(int t){
  int o,a,z,p; char*lv=(char*)I(I(0x6D0FD8,0),0x268); float x,y; if(t<1||!lv||t>(I(0x68BE24,0)-I(0x68BE20,0))/4) return 0;
  o=I(I(0x68BE20,0),(t-1)*4); for(a=I(o,0x1C),z=I(o,0x20);a<z;a+=16) if(I(a,4)&1){
    p=I(I(0x68BE60,0),I(a,0)*4); x=(float)D(p,0x30)-F(lv,0x228); y=(float)D(p,0x38)-F(lv,0x22C); return (int)__builtin_sqrtf(x*x+y*y); }
  return 0;
}
static void mis3_(int t,int v,int l){ int b[0x26],i; for(i=0;i<0x26;i++) b[i]=0; b[1]=t; b[2]=v; b[3]=l; b[0x24]=MIS; send_(0x384,b,0x94); }
static void bonus_(char*n,int pay,int pc,const char*f){ char t[64]; int v=pay/100*pc; money_(n,D(n,0x88)+v); MB+=v; sprintf_(t,f,v); toast_(t); }
static void duel_(void){ char t[64]; DU=3; DT=MT; MD=HD=0; sprintf_(t,"DUEL! PRIMUL LA %s",oras_(DT)); toast_(t); }
static void livrat_(char*n,int t,int pay,u32 now){
  mis_(1,t,pay);
  if(DU==3&&t==DT){ DU=0; MD=HD=0; bonus_(n,pay,30,"AI CASTIGAT DUELUL: +$%d"); return; }
  if(HD==t&&now-HDT<TCONV){ MD=HD=0; bonus_(n,pay,20,"CONVOI REUSIT: +$%d"); return; }
  MD=t; MDP=pay; MDT=now;
}
static void misiuni_(char*n){
  u32 now=acum_(); int t,k=marfa_(n,&t),m=(int)D(n,0x88),g;
  if(k>NRM) luata_(n);
  poarta_(now);
  if(k<NRM){ DROP=now|1; DROPB=MB; DROPT=MT; }
  if(DROP){ if(m>DROPB){ livrat_(n,DROPT,m-DROPB,now); DROP=0; m=(int)D(n,0x88); } else if(m<DROPB||now-DROP>1500) DROP=0; }
  NRM=k; MB=m; MT=t; MR=(int)-D(n,0x1F8);
  if(HST&&now-HST>6000){ HT=0; HST=0; if(DU){ if(DU==3) toast_("DUEL ANULAT"); DU=0; } }
  if(DU==3&&!DROP&&MT!=DT){ DU=0; mis_(4,DT,0); toast_("AI RENUNTAT LA DUEL"); }
  if((DU==1||DU==2)&&(now-DUT>30000||MT!=HT)) DU=0;
  if(MD&&now-MDT>=TCONV) MD=0; if(HD&&now-HDT>=TCONV) HD=0;
  if(now-SST>=1000){ SST=now; SL=slot_(n); ML=linie_(MT); mis3_(MT,MR,ML); }
  g=((volatile u8*)0x6D08A8)['K'*2];
  if(g&&!KKEY&&HST&&DU!=3){
    if(!MT||MT!=HT) toast_("DUEL: LUATI AMANDOI MARFA SPRE ACELASI ORAS");
    else if(DU==2){ mis_(3,MT,0); duel_(); }
    else if(!DU){ DU=1; DUT=now; mis_(2,MT,0); toast_("AI PROVOCAT COLEGUL LA DUEL"); }
  }
  KKEY=g;
}
static void mprim_(int*b,char*n){
  u32 now=acum_(); int c=b[0],t=b[1];
  if(t<0||t>64) return;
  if(c==5&&t&&(b[2]==2||b[2]==3)){ int i; for(i=0;i<12;i++) GB[i]=b[i]; GT=now; GO=0; return; }
  if(c==0){ if(!t) GO=0; HT=t; HR=b[2]; HL=b[3]; HST=now|1; }
  if(c==1&&t){
    if(DU==3&&t==DT){ DU=0; MD=HD=0; toast_("COLEGUL A CASTIGAT DUELUL"); return; }
    if(MD==t&&now-MDT<TCONV){ MD=HD=0; bonus_(n,MDP,20,"CONVOI REUSIT: +$%d"); return; }
    HD=t; HDT=now;
  }
  if(c==2&&t&&t==MT&&DU!=3){ if(DU==1){ mis_(3,MT,0); duel_(); } else { DU=2; DUT=now; toast_("COLEGUL TE PROVOACA LA DUEL. APASA K"); } }
  if(c==3&&DU==1&&t==MT) duel_();
  if(c==4&&DU==3){ DU=0; toast_("COLEGUL A RENUNTAT LA DUEL"); }
}
static void rand_(int s){
  char b[112]; u32 now=acum_(); int r,d; b[0]=0;
  if(DU==3){
    d=MR>0&&HR>0?HR-MR:ML>0&&HL>0?HL-ML:0; r=d<0?-d:d;
    if(r>=100) sprintf_(b,d>0?"DUEL %s: AVANS %d.%d km":"DUEL %s: IN URMA CU %d.%d km",oras_(DT),r/1000,r/100%10); else sprintf_(b,"DUEL %s: UMAR LA UMAR",oras_(DT));
  }
  else if(DU==2) sprintf_(b,"K = ACCEPTI DUELUL (%s)",oras_(MT));
  else if(HD&&HD==MT){ d=(int)(TCONV-(now-HDT))/1000; sprintf_(b,"COLEGUL A LIVRAT. BONUS DE CONVOI: %d:%02d",d/60,d%60); }
  else if(MD&&HST&&HT==MD){ d=(int)(TCONV-(now-MDT))/1000; sprintf_(b,"ASTEPTI COLEGUL PENTRU BONUS: %d:%02d",d/60,d%60); }
  else if(HST&&HT&&HT==MT) sprintf_(b,"CONVOI %s +20%%    K = DUEL",oras_(MT));
  else if(HST&&HT&&GO&&!MT&&GS==SL) sprintf_(b,"COLEGUL MERGE LA %s. ACEEASI COMANDA: %s, POARTA %d",oras_(HT),oras_(GO),GP);
  else if(HST&&HT) sprintf_(b,"COLEGUL DUCE MARFA LA %s",oras_(HT));
  if(b[0]) text_(s,I(I(0x6CDBCC,0),0x50C)?300:12,74,I(0x6CDC84,0),b,6,0);
}
USED void tick_(char*lv){
  char*n=(char*)I(lv,0x509C),*o; save_t s; char b[0x98]; int i,g;
  harta_(); if(MP){ seen_(); unstick_(lv); }
  if(bad_((int)n)||n==(char*)I(0x68A8F0,0)||I(n,0x5C)!=1) return;
  fps_(lv);
  if(PEND){
    if(PEND==1){ money_(n,SV.money); if(SV.id==SAVE_ID&&I(lv,0x5460)) vset_(lv,SV.st); sprintf_(b,"CONTINUI CU $%d",(int)SV.money); toast_(b); }
    else if(state_(n,&NEW)) FRESH=1;
    PEND=0; ON=1;
  }
  if((o=other_())){ RP[0]=F(o,0x228); RP[1]=F(o,0x22C); RT=FRAME|1; }
  if(ON&&(FRAME&127)==5&&state_(n,&s)&&I(lv,0x5460)){
    vget_(lv,s.st);
    if(stok_(s.st)&&(FRESH?!equal_(&s,&NEW):!HAVE||!equal_(&s,&SV)||worn_(&s,&SV))){
      if(FRESH&&HAVE) store_(FILE2,&SV);        /* joc nou: progresul vechi ramane in mp_save_vechi.dat */
      if(store_(FILE1,&s)){ SV=s; HAVE=1; FRESH=0; STT=((u32 STD(*)(void))I(0x64A4BC,0))(); I(I(0x6CDBF4,0),0x328)=CONT; }  /* la urmatoarea partida, meniul porneste pe CONTINUA */
    }
  }
  g=((volatile u8*)0x6D08A8)['G'*2];
  if(g&&!GKEY&&RT){
    if(!o) toast_("COLEGUL NU E INCA IN JOC");
    else if(D(n,0x88)<SUM) toast_((char*)"NU AI DESTUI BANI");
    else { money_(n,D(n,0x88)-SUM); for(i=0;i<0x98;i+=4) I(b,i)=0; I(b,0)=SUM; I(b,0x90)=BANI; send_(0x384,b,0x94); sprintf_(b,"AI DAT COLEGULUI $%d",SUM); toast_(b); }
  }
  GKEY=g;
  if(ON) misiuni_(n);
}
/* laptopul joaca dupa regulile gazdei: arcade (1) sau simulator (0); jocul citea doar setarea locala */
static void mode_(int v){
  int m=v&1,lv,p; if((v>>8)!=0x4D4F44||*(volatile u8*)0x66E62A||I(I(0x6CDBCC,0),0x518)==m) return;
  I(I(0x6CDBCC,0),0x518)=m;
  if(!I(0x6D0FD8,0)||!(lv=I(I(0x6D0FD8,0),0x268))||!(p=I(lv,0x5460))) return;
  I(p,0x2768)=!m;
}
/* mesajele 0x384 cu semnul meu la +0x90; 1 = rezolvat, jocul nu mai creeaza nimic */
USED int msg_(char*b){
  int k=I(b,0x90),v; char*n,t[64];
  if(k==GIVE||k==GOT){ recv_(b); return 1; }
  if(k==BANI){
    v=I(b,0); if(v<=0||v>1000000||!ON) return 1;
    n=(char*)I(I(0x6D0FD8,0),0x268); if(!n) return 1; n=(char*)I(n,0x509C); if(bad_((int)n)) return 1;
    money_(n,D(n,0x88)+v); sprintf_(t,"AI PRIMIT DE LA COLEG $%d",v); toast_(t); return 1;
  }
  if(k==MIS){
    n=(char*)I(I(0x6D0FD8,0),0x268); if(!ON||!n) return 1; n=(char*)I(n,0x509C); if(!bad_((int)n)) mprim_((int*)b,n); return 1;
  }
  if(k!=KORT) return 0;
  mode_(I(b,0xB0));
  if(I(b,0x96)==RVN){ RP[0]=F(b,0x48+36); RP[1]=F(b,0x48+40); RT=FRAME|1; }
  return look_((char*)I(0x695C00,0)+0x1F28,I(b,0xA0))!=0;
}
/* ecranul de condus: cat de departe si in ce parte e colegul */
USED void hud_(int s){
  char*lv,b[48]; float x,y,d,c,z,*f; const char*w; int m; hud0_(s);
  if(!MP||!ON||!RT||!I(0x6D0FD8,0)) return;
  lv=(char*)I(I(0x6D0FD8,0),0x268); if(!lv) return;
  rand_(s);
  d=dist_(lv); if(d<30.0f) return;
  x=RP[0]-F(lv,0x228); y=RP[1]-F(lv,0x22C); f=&F(lv,0x204+12); z=x*f[0]+y*f[1]; c=x*f[1]-y*f[0];
  w=z>0&&c<d*0.38f&&c>d*-0.38f?"INAINTE":z<0&&c<d*0.38f&&c>d*-0.38f?"IN SPATE":c>0?"DREAPTA":"STANGA";
  m=(int)d; if(m<1000) sprintf_(b,"COLEG %d m %s",m/10*10,w); else sprintf_(b,"COLEG %d.%d km %s",m/1000,m/100%10,w);
  text_(s,I(I(0x6CDBCC,0),0x50C)?300:12,56,I(0x6CDC84,0),b,6,0);
}
/* Alt+Tab: prima bucla dupa pierderea ferestrei; tastele apasate atunci nu mai primesc niciodata "ridicat" */
/* fereastra e in spate: lumea merge, desenul nu */
USED int idle_(char*app){
  int i; if(bg_&&I(app,0x150)) bg_=0;
  if(bg_) SLEEP(10);
  if(I(app,0x148)) return 1;
  if(!MP) return 0;
  bg_=1;
  for(i=0;i<0x127;i++) ((volatile u8*)0x6D08A8)[i*2]=0;
  return 1;
}

NK void s_init(void){ __asm__("pushal; pushl %edi; call minit_; popl %eax; popal; movl 0x2c(%esp),%ecx; jmp 0x51a1fc"); }
NK void s_draw(void){ __asm__("pushl %esi; call mdraw_; popl %eax; popl %esi; ret $4"); }
NK void s_left(void){ __asm__("pushl $-1; pushl %esi; call mstep_; addl $8,%esp; jmp 0x51a470"); }
NK void s_right(void){ __asm__("pushl $1; pushl %esi; call mstep_; addl $8,%esp; jmp 0x51a470"); }
NK void s_idle(void){ __asm__("pushl %esi; call idle_; popl %ecx; ret"); }
/* in fundal: fara scena 3D, fara panouri, fara verificat si afisat imagini (jocul original se inchide cu "fail prim restore") */
NK void s_scene(void){ __asm__("cmpl $0,bg_; jne 1f; movl 4(%esp),%eax; pushl %ebx; jmp 0x5ea945; 1: ret $0x14"); }
NK void s_over(void){ __asm__("cmpl $0,bg_; jne 1f; movl 0x695c00,%eax; jmp 0x56c555; 1: ret"); }
NK void s_flip(void){ __asm__("cmpl $0,bg_; jne 1f; movl 0x71f84c,%eax; jmp 0x5d3b45; 1: ret"); }
NK void s_lost(void){ __asm__("xorl %eax,%eax; cmpl $0,bg_; jne 1f; movl 0x71f86c,%eax; 1: ret"); }

/* ---- texte: jocul urca pe placa video fiecare litera, la fiecare cadru (panoul ORDER: ~90 de operatii, de doua ori mai lent).
   Aici un text se compune o data intr-o imagine a lui, apoi se afiseaza dintr-o bucata. ---- */
#define NTXT 96
#define TW 512
#define TH_ 32
#define BACK I(0x71F85C,0)
#define VT(s,o) I(I(s,0),o)
typedef struct { int font,img,w,lim; u32 used; char t[64]; } txt_t;
static txt_t TX[NTXT]; static int TS[NTXT]; static u32 TCLK;
extern int TH width_(int,char*);
void txt0_(int,int,int,int,int,char*,int,int);
#define BLT(s,dr,src,sr,fl,fx) ((int STD(*)(int,void*,int,void*,u32,void*))VT(s,0x14))(s,dr,src,sr,fl,fx)
static int LS,LW,LH,LZ,LB; static u32 LT;
USED void tdrop_(void){                         /* inainte ca jocul sa inchida grafica */
  int i; for(i=0;i<NTXT;i++){ if(TS[i]) ((int STD(*)(int))VT(TS[i],8))(TS[i]); TS[i]=0; TX[i].font=0; }
  if(LS) ((int STD(*)(int))VT(LS,8))(LS); LS=LZ=LB=0;
}
static int tnew_(int w,int h){
  int d[31],key[2]={0,0},i,s=0,dd=I(0x71F86C,0); for(i=0;i<31;i++) d[i]=0;
  d[0]=0x7C; d[1]=7; d[2]=h; d[3]=w; d[26]=0x800;     /* la fel ca imaginea fontului: memorie obisnuita, nu se pierde la Alt+Tab */
  if(((int STD(*)(int,void*,int*,int))VT(dd,0x18))(dd,d,&s,0)||!s) return 0;
  ((int STD(*)(int,u32,void*))VT(s,0x74))(s,8,key); return s;
}
USED void txt_(int dst,int x,int y,int lim,int font,char*s,int col,int flag){
  int n,w,h,i,k,b,ox,oy,fx[25],r[4],q[4]; static int fake[40];
  if(!dst||!font||!s||bg_||!I(dst,0x74)||!I(font,0x24)||!BACK||!I(0x71F86C,0)) goto raw;
  for(n=0;s[n];n++) if(n>=63||s[n]=='\n') goto raw;
  ox=oy=0; if(I(dst,0x60)){ ox=I(dst,0x64); oy=I(dst,0x68); if(ox) goto raw; }   /* panourile au un decalaj */
  h=I(font,0x14); if(n<2||h<1||h>30) goto raw;
  w=width_(font,s);
  if(w>TW-16||x<8||y<h||x+w>(I(dst,0)&0xFFFF)||y>=((I(dst,0)>>16)&0xFFFF)) goto raw;
  TCLK++; b=0;
  for(k=-1,i=0;i<NTXT;i++){
    if(TX[i].font==font&&TX[i].img==I(font,0x24)&&TX[i].lim==lim&&same_(TX[i].t,s)){ k=i; break; }
    if(TX[i].used<TX[b].used) b=i;
  }
  for(i=0;i<25;i++) fx[i]=0; fx[0]=0x64; fx[2]=0xCC0020;
  if(k<0){
    k=b; TX[k].font=0; if(!TS[k]&&!(TS[k]=tnew_(TW,TH_))) goto raw;
    if(BLT(TS[k],0,0,0,0x1000400,fx)) goto raw;            /* sterge cu culoarea transparenta (0) */
    for(i=0;i<30;i++) fake[i]=I(dst,i*4);
    fake[0]=TW|TH_<<16; fake[0x60/4]=0; i=BACK; BACK=TS[k]; txt0_((int)fake,8,TH_-1,lim,font,s,col,flag); BACK=i;
    copy_(TX[k].t,s,64); TX[k].img=I(font,0x24); TX[k].font=font; TX[k].lim=lim;
  }
  TX[k].used=TCLK;
  r[0]=x-8; r[1]=y-h+oy; r[2]=x+w; r[3]=y+oy; q[0]=0; q[1]=TH_-1-h; q[2]=w+8; q[3]=TH_-1;
  if(!BLT(BACK,r,TS[k],q,0x1008000,fx)) return;
raw: txt0_(dst,x,y,lim,font,s,col,flag);
}
__asm__(".text; .globl txt0_; txt0_: subl $0xc4,%esp; jmp 0x5e97e6");
NK void s_gfx(void){ __asm__("call tdrop_; movl 0x71f86c,%eax; jmp 0x5d7915"); }
USED void tinv_(void){ int i; for(i=0;i<NTXT;i++) TX[i].font=0; LZ=0; }
NK void s_font(void){ __asm__("push %ecx; push %edx; call tinv_; pop %edx; pop %ecx; movl 0x71f86c,%eax; ret"); }   /* un font nou: imaginile vechi nu mai sunt valabile */

/* ---- harta (Tab): pictogramele si numele se deseneaza pe un strat al lor, refacut la 200 ms, apoi afisat dintr-o bucata.
   Drumurile raman desenate la fiecare cadru. ---- */
#define LKEYC 0xF81F
static int lblt_(void){
  int fx[25],i,r[4]; for(i=0;i<25;i++) fx[i]=0; fx[0]=0x64; fx[2]=0xCC0020;
  r[0]=r[1]=0; r[2]=LW; r[3]=LH; return BLT(BACK,r,LS,r,0x1008000,fx);
}
USED int lay0_(int dst,int zoom){                 /* 1 = jocul deseneaza (pe strat sau direct), 0 = stratul e deja afisat */
  int w,h,i,fx[25],key[2]; u32 t; LB=0;
  if(bg_||!dst||!I(dst,0x74)||!BACK||!I(0x71F86C,0)) return 1;
  w=I(dst,0)&0xFFFF; h=(I(dst,0)>>16)&0xFFFF; if(I(dst,0x60)){ w+=I(dst,0x64); h+=I(dst,0x68); }
  if(LS&&(LW!=w||LH!=h)){ ((int STD(*)(int))VT(LS,8))(LS); LS=0; }
  if(!LS){
    LZ=0; if(!(LS=tnew_(w,h))) return 1; LW=w; LH=h;
    key[0]=key[1]=LKEYC; ((int STD(*)(int,u32,void*))VT(LS,0x74))(LS,8,key);
  }
  t=((u32 STD(*)(void))I(0x64A4BC,0))();
  if(LZ==zoom+1&&t-LT<200){ if(!lblt_()) return 0; LZ=0; return 1; }
  for(i=0;i<25;i++) fx[i]=0; fx[0]=0x64; fx[20]=LKEYC;
  if(BLT(LS,0,0,0,0x1000400,fx)){ LZ=0; return 1; }
  LB=BACK; BACK=LS; LZ=zoom+1; LT=t; return 1;
}
USED void lay1_(void){ if(LB){ BACK=LB; LB=0; if(lblt_()) LZ=0; } }
NK void s_map0(void){ __asm__("movl $0x5b5840,%eax; call *%eax; pushl 0xc(%ebp); pushl 8(%ebp); call lay0_; addl $8,%esp; testl %eax,%eax; je 1f; jmp 0x529382; 1: jmp 0x52a2fb"); }
NK void s_map1(void){ __asm__("call lay1_; movl 0x228(%esp),%eax; jmp 0x52a1c1"); }

/* JOIN: jocul cauta gazda o singura data si renunta dupa 10 s. Acum cauta din nou la 2 s, timp de 60 s. */
USED const double jmax_=60000.0, jpas_=2000.0;
#include "net.c"
