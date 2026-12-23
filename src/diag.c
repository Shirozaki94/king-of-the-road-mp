typedef unsigned u32; typedef unsigned char u8;
#define CNT (*(volatile u32*)0x77EA80)
#define BUF ((char*)0x77EB00)
extern int g_sprintf(char*,const char*,...); extern void* g_fopen(const char*,const char*); extern int g_fputs(const char*,void*); extern int g_fclose(void*);
__attribute__((used,cdecl)) void trace(u32*sp){
  u32 top; void*f; u32 v;
  if(CNT>=80) return;
  CNT++;
  f=g_fopen((char*)0x66b4e8,(char*)0x66b4f4); if(!f) return;
  g_fputs("\nTRACE",f);
  __asm__("movl %%fs:4,%0":"=r"(top));
  if((u32)sp+2400<top) top=(u32)sp+2400;
  for(;(u32)sp<top;sp++){ v=*sp; if(v-0x401010<0x248000 && *(u8*)(v-5)==0xE8){ g_sprintf(BUF," %X",v); g_fputs(BUF,f);} }
  g_fclose(f);
}
