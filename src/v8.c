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
