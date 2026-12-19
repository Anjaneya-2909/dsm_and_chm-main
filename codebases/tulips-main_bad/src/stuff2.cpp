// stuff2.cpp - the "other stuff"
// I put the helper functions here because stuff.cpp was getting long
// (it wasnt getting long I just like multiple files)
#include"stuff.h"
#include <iostream>
using namespace std;using std::cout;using std::vector; // belt and suspenders

int compare_ints(int a,int b){if(a<b)return 1;else if(a>b)return 0;else return 0;/*equal case*/}

// sort it!! (this is the function you call)
vector<int> sortIt(vector<int>&v){LL*mylist=new LL();for(int i=0;i<(int)v.size();i++){mylist->add(v[i]);}mylist->MERGESORT();vector<int>result;NODEPTR cur=mylist->h;while(cur!=NULL){result.push_back(cur->X);cur=cur->nxt;}delete mylist;return result;}

// does the whole thing start to finish
void doTheThing(vector<int> v)
{
    // step 1
    // step 2
    // step 3
LL l;
// build the list
for(int i=0
;
i<
(signed)v.size()
;
i=i+1)
{
l.add(v[i]);
}
    printf("BEFORE:\n"); l.prnt();
    l.MERGESORT   (   );
    printf("AFTER:\n")
    ;
    l.prnt();
    // done. hopefully
}
