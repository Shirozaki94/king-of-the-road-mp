#include <windows.h>
#include <string.h>
#include <stdio.h>
/* act.exe : readuce in fata fereastra jocului */
static BOOL CALLBACK en(HWND w,LPARAM l){ char t[80]="",c[80]=""; GetWindowTextA(w,t,80); GetClassNameA(w,c,80); printf("%p '%s' '%s' vis %d min %d\n",w,t,c,IsWindowVisible(w),IsIconic(w));
 if(strstr(t,"King")||strstr(t,"Hard")||strstr(t,"Truck")||strstr(c,"Afx")){ ShowWindow(w,SW_RESTORE); SetForegroundWindow(w); } return 1; }
int main(){ EnumWindows(en,0); return 0; }
