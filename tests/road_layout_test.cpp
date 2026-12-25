// SPDX-License-Identifier: GPL-3.0-only
// Copyright (C) 2026 Pedro98XX (https://github.com/Pedro98XX/bmw-cic-hud-carplay)
#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include "hud_arrow.h"
int main(int c,char**v){char b[300];int mx=0,bad=0,n=0;while(fgets(b,300,stdin)){b[strcspn(b,"\r\n")]=0;int ty=0;char*r=b;if(b[0]=='@'){sscanf(b+1,"%d",&ty);r=strchr(b,' ')+1;}
 char cut[64];snprintf(cut,64,"%s",r);char t[80];hud_road_text(t,ty,cut);HudQueue q;memset(&q,0,sizeof q);hud_road(&q,2,t);HudCmd&k=q.c[0];if(k.len>mx)mx=k.len;
 char o[80];int m=0;for(int i=3;i+1<k.len;i+=2){unsigned u=k.b[i]<<8|k.b[i+1];o[m++]=u>255?'?':u;}
 // so bricht das HUD um
 char l[4][80]={{0}};int ln=0;long w=0;char*s=strtok(o," ");while(s){long x=0;for(char*z=s;*z;z++)x+=hud_width((unsigned char)*z);if(w&&w+278+x>9055){ln++;w=0;}if(x>9055)bad++;if(w){strcat(l[ln]," ");w+=278;}strcat(l[ln],s);w+=x;s=strtok(0," ");}
 if(ln>1)bad++;n++;if(k.b[k.len-1]||k.b[k.len-2])bad++;
 if(c<2)printf("%-46s | %-14s | %s%s\n",b,l[0],l[1],ln>1?"  !!!":"");}
 printf("%d Namen, laengste Nachricht %d, Fehler %d\n",n,mx,bad);}
