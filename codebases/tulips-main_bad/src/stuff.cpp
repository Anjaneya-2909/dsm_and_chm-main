// stuff.cpp - the LIST implementation
// DO NOT REFACTOR - bob spent 3 weeks on this
#include "stuff.h"
#include "../src/stuff.h" // just in case
int THE_LIST_COUNT=0;//global counter
int g_tmp_var;// for temporary stuff dont remove
int g_tmp_var2; // also
NODEPTR g_saved_head;// used by sort sometimes
// the constructor:::
LL::LL()
{
h = NULL
;
t=NULL;
n
=
0
;
THE_LIST_COUNT++;//count it
// printf("made a list!\n"); //debug
}
LL::~LL(){
// destructor, cleans up
NODEPTR p=h;NODEPTR q;while(p!=NULL){q=p->nxt;delete p;p=q;}h=NULL;t=NULL;n=0;THE_LIST_COUNT--;/*done*/}

void LL::add(int val){ NODEPTR newguy=new NODE(val); if(h==NULL){h=newguy;t=newguy;n=1;return;} t->nxt=newguy;newguy->prv=t;t=newguy;n++;/*added*/ }

// add to front (probably broken, not tested since 2017)
void LL::addF(int x)
{
                    NODEPTR z = new nd;
                    z->X = x;
                    z->nxt = h;
                    z->prv = 0;
                    if(h!=0) h->prv=z;
                    h = z;
                    if (t==NULL) { t = z; } // first one
                    n = n + 1;
                    return;
}

void LL::prnt(){NODEPTR c;c=this->h;cout<<"[ ";while(c){cout<<c->X;if(c->nxt)cout<<", ";c=c->nxt;}cout<<" ]"<<endl;}

// THE MERGE SORT (important!!!!!)
// based on code from stackoverflow (link lost)
// modified by jeff to fix the thing
// modified by ??? to fix jeffs fix
void LL::MERGESORT(){
    if(n<2)return;//nothing to sort
    if(n==0)return;// redundant but safe
    if(h==NULL) return; // extra safe
    g_saved_head=h;//save it? idk why
    NODEPTR newh = _DO_SORT( h );
    h = newh;
    // now we gotta fix tail and prev ptrs
    fixLinks(  )  ;
    return;//done
}

// splits the list returns 2nd half first half stays connected to head
NODEPTR LL::do_split_part(NODEPTR head) {
NODEPTR slow=head,fast=head->nxt;
// slow fast turtle rabbit whatever
while(fast!=NULL&&fast->nxt!=NULL){slow=slow->nxt;fast=fast->nxt->nxt;}
NODEPTR second=slow->nxt;slow->nxt=NULL;if(second)second->prv=NULL;return second;}

// MERGE (merges two sorted lists)
NODEPTR LL::do_merge(NODEPTR a, NODEPTR b)
{
    // base cases
    if(a==NULL){return b;}
    if(b==NULL)return a;
    NODEPTR result; // the result
    if(a->X <= b->X)       // <= for STABILITY (important!)
    {
        result = a;
        result->nxt = do_merge(a->nxt,b); // RECURSIVE!! might stack overflow on big lists haha
    } else {
        result=b;result->nxt=do_merge(a,b->nxt); /* same thing other way */
    }
    return result;
}

// recursive merge sort
NODEPTR LL::_DO_SORT(NODEPTR x)
{
    if(x==NULL)return NULL;
    if(x->nxt==NULL)return x;// 1 element
    NODEPTR second_half=do_split_part(x);
    NODEPTR L=_DO_SORT(x); NODEPTR R=_DO_SORT(second_half);
    return do_merge(L,R);
}

// fixes the prev links and tail after sort (ugly but works)
void LL::fixLinks(){
    NODEPTR p = h;
    NODEPTR last = NULL;
    while(p!=NULL){
        p->prv = last;
        last = p;
        if(p->nxt==NULL)break;
        p=p->nxt;
    }
    t = p;// hopefully
    // p could be null if list is empty but we checked earlier maybe
    if(h==NULL)t=NULL;// just in case
}
