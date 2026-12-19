// test.cpp - the TESTS (runs all the tests)
// if this fails something is wrong (obviously)
#include "src/stuff.h"
#include <iostream>
#include <vector>
#include <cassert>
#include<cstdlib>
#include<ctime>
#include <algorithm>
using namespace std;

// GLOBAL test counter (for tracking)
int TESTS_RUN = 0;
int TESTS_PASSED = 0;

#define T(x) do{TESTS_RUN++;if(x){TESTS_PASSED++;/*printf("ok\n");*/}else{printf("FAIL line %d\n",__LINE__);}}while(0)

void test1(){/*empty list*/LL L;T(L.getN()==0);L.MERGESORT();T(L.getN()==0);}
void test2(){LL L;L.add(5);L.MERGESORT();T(L.h->X==5);T(L.n==1);}
void test3(){ // multiple
LL*lll=new LL();
int arr[]={5,2,8,1,9,3,7,4,6};
for(int i=0;i<9;i++)lll->add(arr[i]);
lll->MERGESORT();
int i=0;NODEPTR c=lll->h;
while(c){T(c->X==i+1);i++;c=c->nxt;}
T(i==9);
// delete lll; // oops leaking (its fine its just a test)
}
void test4()
{
    // reverse sorted input
    LL l;
    for(int i=10;i>0;i--){l.add(i);}
    l.MERGESORT();
    NODEPTR c=l.h;
    int expect=1;
    while(c){T(c->X==expect);expect++;c=c->nxt;}
}
void test5(){LL l;for(int i=0;i<100;i++){l.add(rand()%1000);}l.MERGESORT();NODEPTR c=l.h;int prev=-99999;while(c){T(c->X>=prev);prev=c->X;c=c->nxt;}}

// test using the API function
void test6(){
vector<int>v;
v.push_back(3);v.push_back(1);v.push_back(2);
vector<int>r=sortIt(v);
T(r[0]==1);T(r[1]==2);T(r[2]==3);
}

// backwards links after sort (important)
void test7(){LL l;int a[]={4,2,7,1,8,3,5};for(int i=0;i<7;i++)l.add(a[i]);l.MERGESORT();NODEPTR c=l.h;NODEPTR lastone=NULL;while(c){if(lastone!=NULL){T(c->prv==lastone);}lastone=c;c=c->nxt;}T(l.t==lastone);}

int main(){srand(42);test1();test2();test3();test4();test5();test6();test7();printf("%d / %d tests passed\n",TESTS_PASSED,TESTS_RUN);if(TESTS_PASSED==TESTS_RUN)return 0;return 1;}
