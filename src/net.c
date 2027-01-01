/* Conexiunea proprie, in locul DirectPlay: doua calculatoare, o singura legatura TCP, port 47624 deschis doar la gazda.
   Inclus in v17.c. Fara biblioteci: functiile Windows vin din tabela de importuri a jocului. */
#ifndef NETVER
#define NETVER 0
#endif
#define NPORT 47624
#define IAT(a) (*(int*)(a))
#define HALLOC(n) ((void* STD(*)(int,u32,u32))IAT(0x64A124))(HEAP,0,n)
#define HFREE(p) ((int STD(*)(int,u32,void*))IAT(0x64A120))(HEAP,0,p)
#define LOCK(c) ((void STD(*)(void*))IAT(0x64A1E4))(c)
#define UNLOCK(c) ((void STD(*)(void*))IAT(0x64A1E8))(c)
#define NSLEEP(n) ((void STD(*)(u32))IAT(0x64A298))(n)
#define TICK() ((u32 STD(*)(void))IAT(0x64A4BC))()
#define BAD (-1)
typedef struct nq { struct nq*n; int from,to; u32 len; u8 d[4]; } nq;
static int HEAP,NRDY,NLOG,CSQ[6],CSS[6],SEV;
static nq*volatile QH_,*volatile QT_,*volatile SH_,*volatile ST_;
static volatile int GEN,SK,LSK,HOST,ME,MEK,PEER,PEERK; static volatile int QBY;      /* QBY = octeti care asteapta sa plece */
#define QADD(x) __sync_fetch_and_add(&QBY,x)
static int (STD*w_socket)(int,int,int),(STD*w_connect)(int,void*,int),(STD*w_bind)(int,void*,int),(STD*w_listen)(int,int),
 (STD*w_accept)(int,void*,int*),(STD*w_send)(int,void*,int,int),(STD*w_recv)(int,void*,int,int),(STD*w_close)(int),
 (STD*w_opt)(int,int,int,void*,int),(STD*w_ioctl)(int,int,int*),(STD*w_select)(int,void*,void*,void*,void*),(STD*w_err)(void),
 (STD*w_down)(int,int),(STD*k_set)(int),(STD*k_wait)(int,int);
static int (*u_fmt)(char*,const char*,...);

static void nlog_(const char*f,int a,int b){            /* net.log, langa joc; fereastra neagra il citeste */
  char s[256]; int n,w; if(!u_fmt) return;
  n=u_fmt(s,f,a,b); s[n++]='\r'; s[n++]='\n';
  if(NLOG!=BAD&&NLOG) ((int STD(*)(int,void*,int,int*,int))IAT(0x64A128))(NLOG,s,n,&w,0);
}
static void ncopy_(void*d,const void*s,u32 n){ u8*a=d; const u8*b=s; while(n--) *a++=*b++; }
static void nthread_(void*f,int a){
  int id,h=((int STD(*)(int,int,void*,int,int,int*))IAT(0x64A1D8))(0,0,f,a,0,&id);
  if(h) ((int STD(*)(int))IAT(0x64A240))(h);
}
static void rpush_(int from,int to,const void*d,u32 len){
  nq*q=HALLOC(sizeof(nq)+len); if(!q) return; q->n=0; q->from=from; q->to=to; q->len=len; ncopy_(q->d,d,len);
  LOCK(CSQ); if(QT_) QT_->n=q; else QH_=q; QT_=q; UNLOCK(CSQ);
}
static void nsys_(int type,int id){ int m[16],i; for(i=0;i<16;i++) m[i]=0; m[0]=type; m[1]=1; m[2]=id; rpush_(0,ME,m,64); }
static void spush_(int type,int from,int to,const void*d,u32 len){
  nq*q; int*h; if(SK==BAD) return; q=HALLOC(sizeof(nq)+16+len); if(!q) return;
  h=(int*)q->d; h[0]=type; h[1]=from; h[2]=to; h[3]=len; ncopy_(h+4,d,len); q->len=16+len; q->n=0;
  LOCK(CSS); if(ST_) ST_->n=q; else SH_=q; ST_=q; QADD(q->len); UNLOCK(CSS); k_set(SEV);
}
static void sclear_(void){ nq*q,*n; LOCK(CSS); q=SH_; SH_=ST_=0; UNLOCK(CSS); for(;q;q=n){ n=q->n; QADD(-(int)q->len); HFREE(q); } }
static void rclear_(void){ nq*q,*n; LOCK(CSQ); q=QH_; QH_=QT_=0; UNLOCK(CSQ); for(;q;q=n){ n=q->n; HFREE(q); } }
static void nkill_(volatile int*p,int s){                /* inchide o data, oricine ajunge primul */
  if(s!=BAD&&__sync_bool_compare_and_swap(p,s,BAD)){ w_down(s,2); w_close(s); }
}
static int nput_(int s,void*b,int n){ int r,o=0; while(o<n){ r=w_send(s,(u8*)b+o,n-o,0); if(r<=0) return 0; o+=r; } return 1; }
static int nget_(int s,void*b,int n){ int r,o=0; while(o<n){ r=w_recv(s,(u8*)b+o,n-o,0); if(r<=0) return 0; o+=r; } return 1; }
static void nopt_(int s,int ms){ int one=1,sb=24576; w_opt(s,6,1,&one,4); w_opt(s,0xFFFF,0x1006,&ms,4); w_opt(s,0xFFFF,0x1001,&sb,4); }   /* coada mica in Windows: ce nu incape asteapta la mine, unde se vede */
static void STD nsend_(int x){                           /* un singur fir trimite; leaga mesajele mici intre ele */
  static u8 buf[16384]; nq*q,*n; int s,k; u32 last=0; (void)x;
  for(;;){
    k_wait(SEV,50); s=SK; if(s==BAD){ sclear_(); continue; }
    if(TICK()-last>2000){ last=TICK(); spush_(4,0,0,0,0); }
    LOCK(CSS); q=SH_; SH_=ST_=0; UNLOCK(CSS);
    for(k=0;q;q=n){
      n=q->n;
      if(s!=BAD){
        if(k+q->len>sizeof buf&&k){ if(!nput_(s,buf,k)){ nkill_(&SK,s); s=BAD; } QADD(-k); k=0; }
        if(s!=BAD&&q->len<=sizeof buf){ ncopy_(buf+k,q->d,q->len); k+=q->len; }
        else { if(s!=BAD&&!nput_(s,q->d,q->len)){ nkill_(&SK,s); s=BAD; } QADD(-(int)q->len); }
      } else QADD(-(int)q->len);
      HFREE(q);
    }
    if(s!=BAD&&k&&!nput_(s,buf,k)) nkill_(&SK,s);
    if(k) QADD(-k);
  }
}
static int hello_(int s){                                /* 1 = acelasi mod, 0 = altceva, 2 = alta versiune */
  int m[4]={0x52544F4B,NETVER,0,0},t[4];
  if(!nput_(s,m,16)||!nget_(s,t,16)||t[0]!=m[0]) return 0;
  if(t[1]!=m[1]){ nlog_("ALTA VERSIUNE la celalalt: %d, aici %d. Porniti amandoi din scurtatura, ca sa se actualizeze.",t[1],m[1]); return 2; }
  return 1;
}
static void nrecv_(int g,int s){
  int h[4]; u8*b; nopt_(s,20000);
  while(g==GEN&&nget_(s,h,16)){
    if((u32)h[3]>0x100000) break;
    if(!(b=HALLOC(h[3]+4))) break;
    if(h[3]&&!nget_(s,b,h[3])){ HFREE(b); break; }
    if(g==GEN){
      if(h[0]==1){ PEER=h[1]; PEERK=1; nsys_(3,PEER); }
      else if(h[0]==2){ if(PEERK){ PEERK=0; nsys_(5,PEER); } }
      else if(h[0]==3) rpush_(h[1],h[2],b,h[3]);
    }
    HFREE(b);
  }
  nkill_(&SK,s);
  if(g==GEN){ nlog_("Legatura s-a inchis",0,0); if(PEERK){ PEERK=0; nsys_(5,PEER); } }
}
static void STD ncli_(int g){ nrecv_(g,SK); }
static void STD nhost_(int g){
  int c,l=LSK,a[4],n;
  while(g==GEN&&LSK==l){
    n=16; c=w_accept(l,a,&n); if(c==BAD){ NSLEEP(100); continue; }
    if(g!=GEN){ w_close(c); break; }
    { char ip[24]; u8*b=(u8*)&a[1]; u_fmt(ip,"%d.%d.%d.%d",b[0],b[1],b[2],b[3]); nlog_("Suna cineva de la %s",(int)ip,0); }
    nopt_(c,5000); if(hello_(c)!=1){ w_down(c,2); w_close(c); nlog_("Refuzat: nu e modul nostru sau are alta versiune",0,0); continue; }
    SK=c; nlog_("CONECTAT cu celalalt jucator",0,0);
    if(MEK) spush_(1,ME,0,0,0);
    nrecv_(g,c);
  }
}
/* ---- crash.log: unde a cazut jocul (adresa, registre, lantul de apeluri, pozitia jucatorului) ---- */
static int (STD*k_mod)(int,char*,int),(STD*k_query)(int,void*,int); static int NCR,CRL;
static int STD ncrash_(int**ep){
  int*rec=ep[0],*cx=ep[1],code=rec[0],i,n,h,w,mbi[7]; u32*sp; char b[400]; int lv;
  if(((u32)code>>28)!=0xC||code==0xC0000008||NCR>=40||rec[3]==CRL) return 0;       /* doar erori grave, cel mult 40, fiecare loc o data la rand */
  CRL=rec[3];
  NCR++;
  h=((int STD(*)(const char*,u32,int,int,int,int,int))IAT(0x64A23C))("crash.log",4,3,0,4,0x80,0);   /* adauga la sfarsit */
  if(h==BAD) return 0;
#define CW(...) (n=u_fmt(b,__VA_ARGS__),((int STD(*)(int,void*,int,int*,int))IAT(0x64A128))(h,b,n,&w,0))
  CW("\r\n== versiunea %d, tick %u, cadru %d, rol %s\r\ncod %08X la %08X, acces %d la %08X\r\n",NETVER,TICK(),IAT(0x77EFBC),(int)(HOST?"gazda":"client"),code,rec[3],rec[4]>1?0:(rec[5]),rec[4]>1?rec[6]:0);
  for(i=0;i<7;i++) mbi[i]=0; k_query(rec[3],mbi,28); b[0]=0;
  if(mbi[1]){ char m[260]; m[0]=0; k_mod(mbi[1],m,259); m[259]=0; CW("modul %s baza %08X\r\n",(int)m,mbi[1]); }
  CW("edi %08X esi %08X ebx %08X edx %08X ecx %08X eax %08X ebp %08X esp %08X\r\n",cx[39],cx[40],cx[41],cx[42],cx[43],cx[44],cx[45],cx[49]);
  sp=(u32*)cx[49]; mbi[0]=mbi[3]=0; k_query((int)sp,mbi,28);
  { u32 end=mbi[0]+mbi[3]; int k=0; CW("lant"); for(i=0;i<1500&&(u32)(sp+i+1)<=end&&k<40;i++) if((sp[i]>=0x401000&&sp[i]<0x64A000)||(sp[i]>=0x7BC000&&sp[i]<0x7C0000)){
      u8*c=(u8*)sp[i]; if(c[-5]==0xE8||c[-2]==0xFF||c[-3]==0xFF||c[-6]==0xFF){ CW(" %X",sp[i]); k++; } } }
  lv=IAT(0x6D0FD8); if(lv) lv=IAT(lv+0x268);
  if(lv) CW("\r\npozitie %d %d, coleg %d %d\r\n",(int)F(lv,0x228),(int)F(lv,0x22C),(int)RP[0],(int)RP[1]);
  ((int STD(*)(int))IAT(0x64A240))(h); return 0;
}
static void ninit_(void){
  static const char*const W[]={"socket","connect","bind","listen","accept","send","recv","closesocket","setsockopt","ioctlsocket","select","WSAGetLastError","shutdown"};
  int(STD**const P[])()={(void*)&w_socket,(void*)&w_connect,(void*)&w_bind,(void*)&w_listen,(void*)&w_accept,(void*)&w_send,(void*)&w_recv,(void*)&w_close,(void*)&w_opt,(void*)&w_ioctl,(void*)&w_select,(void*)&w_err,(void*)&w_down};
  int STD(*lib)(const char*)=(void*)IAT(0x64A254); int STD(*gp)(int,const char*)=(void*)IAT(0x64A258);
  int i,k,w; static u8 wd[512]; if(NRDY) return; NRDY=1; SK=LSK=BAD;
  k=lib("kernel32.dll"); w=lib("ws2_32.dll");
  HEAP=((int STD(*)(void))gp(k,"GetProcessHeap"))();
  k_set=(void*)gp(k,"SetEvent"); k_wait=(void*)gp(k,"WaitForSingleObject");
  SEV=((int STD(*)(int,int,int,int))gp(k,"CreateEventA"))(0,0,0,0);
  u_fmt=(void*)gp(lib("user32.dll"),"wsprintfA");
  for(i=0;i<13;i++) *(int*)P[i]=gp(w,W[i]);
  ((void STD(*)(void*))IAT(0x64A1F0))(CSQ); ((void STD(*)(void*))IAT(0x64A1F0))(CSS);
  ((int STD(*)(int,void*))gp(w,"WSAStartup"))(0x202,wd);
  NLOG=((int STD(*)(const char*,u32,int,int,int,int,int))IAT(0x64A23C))("net.log",0x40000000,3,0,2,0x80,0);
  k_mod=(void*)gp(k,"GetModuleFileNameA"); k_query=(void*)gp(k,"VirtualQuery");
  ((int STD(*)(int,void*))gp(k,"AddVectoredExceptionHandler"))(1,ncrash_);
  nlog_("conexiune proprie, versiunea %d, port %d",NETVER,NPORT);
  nthread_(nsend_,0);
}
static int nip_(u32*out){                                /* IP-ul scris la JOIN; accepta spatii in jur */
  const u8*s=(u8*)0x722EE8; u32 r=0,v; int i,k; while(*s==' ') s++;
  for(i=0;i<4;i++){ for(v=0,k=0;*s>='0'&&*s<='9'&&k<3;k++) v=v*10+*s++-'0'; if(!k||v>255||(i<3&&*s++!='.')) return 0; r|=v<<(8*i); }
  while(*s==' ') s++; if(*s) return 0; *out=r; return 1;
}
/* ---- obiectul IDirectPlay4A, doar ce foloseste jocul ---- */
typedef struct { void**v; int r; } nobj;
static int STD n_qi(nobj*t,int g,int*o){ (void)g; *o=(int)t; t->r++; return 0; }
static int STD n_add(nobj*t){ return ++t->r; }
static int STD n_rel(nobj*t){ return --t->r; }
static int STD n_close(nobj*t){
  int i; (void)t; for(i=0;i<30&&SH_&&SK!=BAD;i++) NSLEEP(10);
  GEN++; nkill_(&LSK,LSK); nkill_(&SK,SK); MEK=PEERK=0; sclear_(); rclear_(); return 0;
}
static int STD n_player(nobj*t,int*id,int n,int e,int d,int l,int f){
  (void)t;(void)n;(void)e;(void)d;(void)l;(void)f; ME=HOST?0x23451001:0x34562002; *id=ME; MEK=1; spush_(1,ME,0,0,0); return 0;
}
static int STD n_unplay(nobj*t,int id){ (void)t; spush_(2,id,0,0,0); MEK=0; return 0; }
static int STD n_enump(nobj*t,int g,int STD(*cb)(int,int,void*,int,int),int c,int f){
  int nm[4]={16,0,(int)"p",(int)"p"}; (void)t;(void)g;
  if(PEERK) cb(PEER,1,nm,f,c); if(!(f&0x10)&&MEK) cb(ME,1,nm,f,c); return 0;
}
static int STD n_enums(nobj*t,int*sd,int to,int STD(*cb)(void*,int*,int,int),int c,int f){
  int d[20],i,s,one=1,zero=0,ok=0,tm=1000,ad[4]={0,0,0,0},tv[2]={4,0},ws[65],es[65]; u32 ip; (void)t;(void)to;(void)f;
  GEN++; nkill_(&LSK,LSK); nkill_(&SK,SK); PEERK=MEK=0; HOST=0; sclear_(); rclear_();
  if(!nip_(&ip)){ nlog_("JOIN: IP scris gresit: %s",0x722EE8,0); goto no; }
  nlog_("JOIN: sun la %s, port %d",0x722EE8,NPORT);
  ad[0]=2|((NPORT>>8|(NPORT&0xFF)<<8)<<16); ad[1]=ip;
  s=w_socket(2,1,6); if(s==BAD){ nlog_("JOIN: eroare Windows %d",w_err(),0); goto no; }
  w_ioctl(s,0x8004667E,&one); w_connect(s,ad,16);
  ws[0]=es[0]=1; ws[1]=es[1]=s;
  if(w_select(0,0,ws,es,tv)>0&&ws[0]) ok=1;
  if(!ok){ w_close(s); nlog_(es[0]&&es[1]==s?"JOIN: calculatorul raspunde, dar portul e inchis (nu e inca la Wait for everybody)":"JOIN: niciun raspuns (firewall la gazda sau IP gresit)",0,0); goto no; }
  w_ioctl(s,0x8004667E,&zero); nopt_(s,5000);
  if(hello_(s)!=1){ w_down(s,2); w_close(s); nlog_("JOIN: gazda nu a acceptat",0,0); goto no; }
  SK=s; nlog_("CONECTAT la gazda",0,0); nthread_(ncli_,GEN);
  for(i=0;i<100&&!PEERK&&SK!=BAD;i++) NSLEEP(10);
  for(i=0;i<20;i++) d[i]=sd[i]; d[10]=8; d[11]=1; d[12]=(int)"session"; cb(d,&tm,0,c); return 0;
no: cb(0,&tm,1,c); return 0;
}
static int STD n_open(nobj*t,int sd,int f){
  int ad[4]={0,0,0,0},s; (void)t;(void)sd; if(!(f&2)) return 0;
  GEN++; nkill_(&LSK,LSK); nkill_(&SK,SK); PEERK=MEK=0; sclear_(); rclear_(); HOST=1;
  ad[0]=2|((NPORT>>8|(NPORT&0xFF)<<8)<<16); s=w_socket(2,1,6);
  if(s==BAD||w_bind(s,ad,16)||w_listen(s,4)){ nlog_("HOST: portul %d e ocupat (eroare %d). Inchide celalalt joc sau reporneste Windows.",NPORT,w_err()); if(s!=BAD) w_close(s); return 0x80004005; }
  LSK=s; nlog_("HOST: astept pe portul %d",NPORT,0); nthread_(nhost_,GEN); return 0;
}
static int STD n_recv(nobj*t,int*from,int*to,int f,void*b,u32*l){
  nq*q; int r=0; (void)t;(void)f; LOCK(CSQ); q=QH_;
  if(!q) r=0x887700BE;
  else { *from=q->from; *to=q->to; if(!b||*l<q->len) r=0x8877001E,*l=q->len; else { *l=q->len; ncopy_(b,q->d,q->len); QH_=q->n; if(!QH_) QT_=0; } }
  UNLOCK(CSQ); if(q&&!r) HFREE(q); return r;
}
static int STD n_send(nobj*t,int from,int to,int f,void*d,u32 len,int pr,int tm,int c,int id){
  (void)t;(void)f;(void)pr;(void)tm;(void)c;(void)id; if(to==ME&&to){ rpush_(from,to,d,len); return 0; } spush_(3,from,to,d,len); return 0;
}
static const int G_IP[4]={0x36E95EE0,0x11CF8577,0x80000C96,0x824E53C7},G_IPX[4]={0x685BC400,0x11CF9D2C,0xAA00CDA9,0xE3866800};
static int STD n_conn(nobj*t,int g,int STD(*cb)(const int*,void*,int,void*,int,int),int c,int f){
  int nm[4]={16,0,(int)"Internet TCP/IP Connection For DirectPlay",0}; static u8 con[64]; (void)t;(void)g;(void)f;
  if(cb(G_IP,con,64,nm,1,c)){ nm[2]=(int)"IPX Connection For DirectPlay"; cb(G_IPX,con,64,nm,1,c); } return 0;
}
static int STD n_init(nobj*t,int a,int f){ (void)t;(void)a;(void)f; return 0; }
static int STD l_types(nobj*t,int cb,int g,int c,int f){ (void)t;(void)cb;(void)g;(void)c;(void)f; return 0; }
static int STD l_addr(nobj*t,int e,int n,int b,u32*l){ (void)t;(void)e;(void)n; if(!b||*l<16){ *l=16; return 0x8877001E; } *l=16; return 0; }
static void nbad_(void){ nlog_("functie de retea lipsa",0,0); }
static void*NV[64],*LV[64]; static nobj NOBJ,LOBJ;
__attribute__((used,stdcall)) int ncreate_(const int*cls,int un,int ctx,int iid,int*out){
  int i; (void)un;(void)ctx;(void)iid; ninit_();
  if(!NV[0]){
    for(i=0;i<64;i++) NV[i]=LV[i]=nbad_;
    NV[0]=LV[0]=n_qi; NV[1]=LV[1]=n_add; NV[2]=LV[2]=n_rel; NV[4]=n_close; NV[6]=n_player; NV[9]=n_unplay; NV[12]=n_enump;
    NV[13]=n_enums; NV[24]=n_open; NV[25]=n_recv; NV[35]=n_conn; NV[38]=n_init; NV[49]=n_send; LV[6]=l_types; LV[14]=l_addr;
  }
  NOBJ.v=NV; LOBJ.v=LV; *out=(int)((int)cls==0x654340?&NOBJ:&LOBJ); return 0;
}
