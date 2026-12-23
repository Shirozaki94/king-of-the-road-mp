typedef unsigned u32; typedef unsigned char u8;
#define MP (*(volatile u8*)0x68C27C)
struct ent{u32 vt,a,b; int id; int type; void*ptr; float sx,sy;};
#define FAR 1e30f
/* pozitia primita: semiremorca celuilalt sta ascunsa pana cand a fost mutata 16 m */
__attribute__((used,thiscall)) int recv_(void*list,int id,int type,float*m,int size){
  if(type==1 && (u32)(id-2010001)<10000 && MP){
    struct ent*e=((struct ent*(__attribute__((thiscall))*)(void*,int))0x5C2840)(list,id);
    if(e && e->type==1 && e->sx!=FAR){
      float dx,dy;
      if(e->sx==0){e->sx=m[9]; e->sy=m[10];}
      dx=m[9]-e->sx; dy=m[10]-e->sy;
      if(dx*dx+dy*dy>256.0f) e->sx=FAR; else m[11]-=8.0f;
    }
  }
  return ((int(__attribute__((thiscall))*)(void*,int,int,float*,int))0x5C2880)(list,id,type,m,size);
}
/* mesajul de asezare de la creare: ignorat pentru semiremorci */
__attribute__((used,thiscall)) void place_(int*veh,void*d){
  if(MP && (u32)(veh[0x5A]-101000)<1000) return;
  ((void(__attribute__((thiscall))*)(void*,void*))0x545620)(veh,d);
}
/* aceeasi marfa pe toate statiile: generatorul porneste din ID-urile sesiunii */
__attribute__((used,cdecl)) void gen_(u32 a,u32 b){
  u32*r=(u32*)0x68A928, sv[57], x=0x2545F491, *p, i; int mp=MP;
  if(mp){
    for(p=*(u32**)0x68C268;p<*(u32**)0x68C26C;p+=3) x^=p[2];
    for(i=0;i<57;i++){ sv[i]=r[i]; x=x*1664525+1013904223; r[i]=x^(x>>15); }
    r[55]=0; r[56]=31;
  }
  ((void(*)(u32,u32))0x41D430)(a,b);
  if(mp) for(i=0;i<57;i++) r[i]=sv[i];
}

/* ---- v9: meniurile nu mai opresc lumea in multiplayer ---- */
#define WORLD (*(int**)0x695C00)
#define SHOT  (*(void*volatile*)0x6CD454)     /* captura facuta la deschiderea unui meniu */
#define RUN   (*(volatile int*)0x77EAF0)
#define VT(o,off) (*(void(__attribute__((thiscall))**)(void*))(*(char**)(o)+(off)))
/* inainte de cadru: daca un meniu a oprit lumea, o pornim la loc */
__attribute__((used,thiscall)) void pre_(int*app){
  int*w=WORLD; RUN=0;
  if(MP && SHOT && w && !(w[4]&2)){ w[4]|=2; RUN=1; }
  VT(app,0xAC)(app);
}
/* lumea se executa prima, apoi meniul se deseneaza peste ea */
__attribute__((used,cdecl)) int exec_(int*app){
  int*w=WORLD;
  if(RUN && w){
    VT(w,0x3C)(w); VT(w,0x30)(w);
    w=WORLD; if(w && SHOT) w[4]&=~2;
  }
  return app[0x3C];
}
/* F3: panoul ramane pana la urmatoarea apasare */
__attribute__((used,cdecl)) void f3_(void){
  ((void(*)(void))0x5686A0)();
  *(double*)0x6F2370=1e30;
}
