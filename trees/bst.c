#include <stdio.h>
#include <stdlib.h>
typedef struct N{int v;struct N*l,*r;}N;
N* ins(N*t,int v){ if(!t){t=malloc(sizeof(N));t->v=v;t->l=t->r=NULL;return t;} if(v<t->v)t->l=ins(t->l,v); else t->r=ins(t->r,v); return t; }
void in(N*t){ if(t){in(t->l);printf("%d ",t->v);in(t->r);} }
int main(){ N*r=NULL; int a[]={5,3,8,1,4}; for(int i=0;i<5;i++) r=ins(r,a[i]); in(r); }
