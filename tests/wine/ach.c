#include <windows.h>
#include <stdio.h>
__declspec(dllexport) int Ht2Ach_Attach(void){return 1;}
static FILE*f;static int n;
static BOOL CALLBACK en(HWND w,LPARAM l){DWORD p;char t[80]="",c[80]="";RECT r;GetWindowThreadProcessId(w,&p);if(p!=GetCurrentProcessId())return 1;GetWindowTextA(w,t,80);GetClassNameA(w,c,80);GetWindowRect(w,&r);int W=GetSystemMetrics(0),H=GetSystemMetrics(1);
if(n<40)fprintf(f,"%p '%s' [%s] vis%d %ld,%ld,%ld,%ld scr %dx%d st %lx\n",w,t,c,IsWindowVisible(w),r.left,r.top,r.right,r.bottom,W,H,GetWindowLongA(w,-16)),fflush(f),n++;
if(IsWindowVisible(w)&&strncmp(c,"Afx",3)==0&&W<1024&&(r.left||r.top||r.right!=W||r.bottom!=H)){BOOL b=SetWindowPos(w,0,0,0,W,H,SWP_NOZORDER|SWP_NOACTIVATE|SWP_NOSENDCHANGING);if(n<60)fprintf(f,"set %d err %ld\n",b,GetLastError()),fflush(f),n++;}return 1;}
static DWORD WINAPI th(void*x){f=fopen("win.log","w");for(;;){Sleep(500);EnumWindows(en,0);}}
BOOL WINAPI DllMain(HINSTANCE h,DWORD r,LPVOID x){if(r==1)CreateThread(0,0,th,0,0,0);return TRUE;}
