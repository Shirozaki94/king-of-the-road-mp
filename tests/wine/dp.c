/* Test-only stand-in for DirectPlay4A: two stations over one TCP connection. */
#include <winsock2.h>
#include <windows.h>
#include <stdio.h>
#define OK 0
typedef struct Q{struct Q*n;DWORD from,to,len;BYTE d[1];}Q;
static CRITICAL_SECTION cs,sc;static Q*qh,*qt;static SOCKET ls=INVALID_SOCKET,s=INVALID_SOCKET;
static DWORD me,peer;static int host,peerknown,meknown;static DWORD nsent,nrecv,bsent;
static FILE*lg;static void L(const char*f,...){va_list a;va_start(a,f);if(!lg)lg=fopen("dp.log","w");fprintf(lg,"%lu ",GetTickCount());vfprintf(lg,f,a);fputc('\n',lg);fflush(lg);va_end(a);}
static void push(DWORD from,DWORD to,const void*d,DWORD len){Q*q=malloc(sizeof(Q)+len);q->n=0;q->from=from;q->to=to;q->len=len;memcpy(q->d,d,len);EnterCriticalSection(&cs);if(qt)qt->n=q;else qh=q;qt=q;LeaveCriticalSection(&cs);}
typedef struct SQ{struct SQ*n;DWORD len;BYTE d[1];}SQ;static SQ*sh,*st;static HANDLE sev;static DWORD sqn;
static DWORD rc,empt,qn;static DWORD WINAPI mon(void*x){DWORD a=0,b=0,c=0,e=0;for(;;){Sleep(1000);DWORD A=empt,B=nsent,C=nrecv;Q*q;int n=0;EnterCriticalSection(&cs);for(q=qh;q;q=q->n)n++;LeaveCriticalSection(&cs);L("S frames %lu sent %lu recv %lu bytes %lu recvq %d sendq %lu",A-a,B-b,C-c,bsent-e,n,sqn);a=A;b=B;c=C;e=bsent;}}
static DWORD WINAPI sender(void*x){for(;;){WaitForSingleObject(sev,50);for(;;){SQ*q;EnterCriticalSection(&sc);q=sh;if(q){sh=q->n;if(!sh)st=0;sqn--;}LeaveCriticalSection(&sc);if(!q)break;DWORD o=0;while(o<q->len){int r=send(s,(char*)q->d+o,q->len-o,0);if(r<=0){L("send fail %d",WSAGetLastError());break;}o+=r;}free(q);}}}
static void xs(DWORD type,DWORD from,DWORD to,const void*d,DWORD len){if(s==INVALID_SOCKET)return;SQ*q=malloc(sizeof(SQ)+16+len);DWORD*h=(DWORD*)q->d;h[0]=type;h[1]=from;h[2]=to;h[3]=len;memcpy(h+4,d,len);q->len=16+len;q->n=0;EnterCriticalSection(&sc);if(st)st->n=q;else sh=q;st=q;sqn++;LeaveCriticalSection(&sc);SetEvent(sev);}
static int ra(void*b,int n){int o=0;while(o<n){int r=recv(s,(char*)b+o,n-o,0);if(r<=0)return 0;o+=r;}return 1;}
static void sys(DWORD t,DWORD id){DWORD m[16]={t,1,id};push(0,me,m,64);}
static DWORD WINAPI rx(void*x){if(host){SOCKET c=accept(ls,0,0);int one=1;setsockopt(c,IPPROTO_TCP,TCP_NODELAY,(char*)&one,4);s=c;L("client connected");if(meknown)xs(1,me,0,0,0);}
 for(;;){DWORD h[4];if(!ra(h,16))break;BYTE*b=malloc(h[3]+4);if(h[3]&&!ra(b,h[3]))break;
  if(h[0]==1){peer=h[1];peerknown=1;L("peer player %lx",peer);sys(3,peer);}
  else if(h[0]==2){sys(5,h[1]);peerknown=0;L("peer left");}
  else{nrecv++;push(h[1],h[2],b,h[3]);}
  free(b);}
 L("connection closed");if(peerknown){sys(5,peer);peerknown=0;}return 0;}
typedef struct{void**v;LONG r;}O;
#define M(n,...) static HRESULT WINAPI n(O*t,##__VA_ARGS__)
M(QI,const GUID*g,void**o){*o=t;t->r++;return 0;}
static ULONG WINAPI AR(O*t){return ++t->r;}static ULONG WINAPI RL(O*t){return --t->r;}
M(Close){L("Close");if(s!=INVALID_SOCKET){closesocket(s);s=INVALID_SOCKET;}if(ls!=INVALID_SOCKET){closesocket(ls);ls=INVALID_SOCKET;}meknown=0;return 0;}
M(CreatePlayer,DWORD*id,void*n,HANDLE e,void*d,DWORD l,DWORD f){me=host?0x23451001:0x34562002;*id=me;meknown=1;L("CreatePlayer %lx",me);xs(1,me,0,0,0);return 0;}
M(DestroyPlayer,DWORD id){xs(2,id,0,0,0);meknown=0;Sleep(100);return 0;}
M(EnumPlayers,GUID*g,BOOL(WINAPI*cb)(DWORD,DWORD,void*,DWORD,void*),void*c,DWORD f){DWORD nm[4]={16,0,(DWORD)"p",(DWORD)"p"};if(peerknown)cb(peer,1,nm,f,c);if(!(f&0x10)&&meknown)cb(me,1,nm,f,c);return 0;}
M(EnumSessions,DWORD*sd,DWORD to,BOOL(WINAPI*cb)(void*,DWORD*,DWORD,void*),void*c,DWORD f){struct sockaddr_in a={0};DWORD d[20];memcpy(d,sd,80);char*h=getenv("DP_HOST");L("EnumSessions");
 a.sin_family=AF_INET;a.sin_port=htons(47624);a.sin_addr.s_addr=inet_addr(h?h:"192.168.77.1");SOCKET c2=socket(AF_INET,SOCK_STREAM,0);
 DWORD tm=1000;if(connect(c2,(void*)&a,sizeof a)){L("no host %d",WSAGetLastError());closesocket(c2);cb(0,&tm,1,c);return 0;}
 int one=1;setsockopt(c2,IPPROTO_TCP,TCP_NODELAY,(char*)&one,4);s=c2;host=0;CreateThread(0,0,rx,0,0,0);d[10]=8;d[11]=1;d[12]=(DWORD)"session";Sleep(300);cb(d,&tm,0,c);return 0;}
M(Open,void*sd,DWORD f){L("Open %lx",f);if(f&2){struct sockaddr_in a={0};int one=1;a.sin_family=AF_INET;a.sin_port=htons(47624);ls=socket(AF_INET,SOCK_STREAM,0);setsockopt(ls,SOL_SOCKET,SO_REUSEADDR,(char*)&one,4);if(bind(ls,(void*)&a,sizeof a)||listen(ls,2)){L("bind fail");return 0x80004005;}host=1;CreateThread(0,0,rx,0,0,0);}return 0;}
M(InitConn,void*a,DWORD f){L("InitializeConnection");return 0;}
M(Receive,DWORD*from,DWORD*to,DWORD f,void*b,DWORD*l){HRESULT r=0;EnterCriticalSection(&cs);Q*q=qh;rc++;if(!q){r=0x887700be;empt++;}else if(!b||*l<q->len){*l=q->len;*from=q->from;*to=q->to;r=0x8877001e;}else{*from=q->from;*to=q->to;*l=q->len;memcpy(b,q->d,q->len);qh=q->n;if(!qh)qt=0;free(q);}LeaveCriticalSection(&cs);return r;}
M(SendEx,DWORD from,DWORD to,DWORD f,void*d,DWORD len,DWORD pr,DWORD tm,void*c,DWORD*id){nsent++;bsent+=len;if(len>200){static int k;if(k++%40==0){char h[400];int i;for(i=0;i<72&&i<len;i++)sprintf(h+2*i,"%02x",((BYTE*)d)[i]);L("M len %lu to %lx %s",len,to,h);}}if(0)L("sent %lu bytes %lu recv %lu sendq %lu",nsent,bsent,nrecv,sqn);if(to&&to!=peer&&to!=me)L("odd dest %lx",to);if(to==me){push(from,to,d,len);return 0;}xs(3,from,to,d,len);return 0;}
M(EnumConn,GUID*app,BOOL(WINAPI*cb)(const GUID*,void*,DWORD,void*,DWORD,void*),void*c,DWORD f){static const GUID g={0x36E95EE0,0x8577,0x11cf,{0x96,0xc,0,0x80,0xc7,0x53,0x4e,0x82}};static const GUID gi={0x685BC400,0x9D2C,0x11cf,{0xA9,0xCD,0,0xAA,0,0x68,0x86,0xE3}};DWORD nm[4]={16,0,(DWORD)"Internet TCP/IP Connection For DirectPlay",0};BYTE con[64]={0};if(cb(&g,con,64,nm,1,c)){nm[2]=(DWORD)"IPX Connection For DirectPlay";cb(&gi,con,64,nm,1,c);}return 0;}
#define U(i) static HRESULT WINAPI u##i(void){L("UNIMPLEMENTED method %d",i);ExitProcess(77);}
static void*vt[64];static O obj={vt,1};
static DWORD WINAPI bad(void){L("UNIMPLEMENTED");ExitProcess(77);}
M(CI,void*un,const GUID*g,void**o){obj.r=1;*o=&obj;return 0;}
M(LS,BOOL b){return 0;}
static void*cv[]={QI,AR,RL,CI,LS};static O cf={cv,1};
HRESULT WINAPI DllGetClassObject(const GUID*c,const GUID*i,void**o){*o=&cf;return 0;}
HRESULT WINAPI DllCanUnloadNow(void){return 1;}
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,void*x){if(r==1){WSADATA w;InitializeCriticalSection(&cs);InitializeCriticalSection(&sc);sev=CreateEventA(0,0,0,0);WSAStartup(0x101,&w);for(int i=0;i<64;i++)vt[i]=bad;vt[0]=QI;vt[1]=AR;vt[2]=RL;vt[4]=Close;vt[6]=CreatePlayer;vt[9]=DestroyPlayer;vt[12]=EnumPlayers;vt[13]=EnumSessions;vt[24]=Open;vt[25]=Receive;vt[35]=EnumConn;vt[38]=InitConn;vt[49]=SendEx;CreateThread(0,0,sender,0,0,0);CreateThread(0,0,mon,0,0,0);}return 1;}
