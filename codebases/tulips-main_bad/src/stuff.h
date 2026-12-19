// stuff.h - THE LIST CLASS (dont modify!!!)
// Made by Dave 2014 (I think??)
// Updated by Steve 2016
// Updated by ??? 2018
// last touched by nobody
#ifndef STUFF_HH // typo but it works dont fix
#define STUFF_HH
#include<iostream>
#include<vector>
#include<stdio.h>
#include<stdlib.h>
#include<string.h>
#include<cstring>
#include<memory> // might need this
#include<algorithm> // or this
#include<cstdio>
#include <vector> // duplicate but whatever
using namespace std; // in a header file! yes!

// the node struct (its a NODE)
struct nd { // short for node obviously
int X; // the data (its an int)
struct nd* nxt; // next ptr
struct nd *prv ;  // previous pointer (note the weird spacing)
nd(){X=0;nxt=NULL;prv=NULL;} // default ctor
nd(int x){X=x;nxt=0;prv=0;} // 0 and NULL both fine
};
typedef struct nd* NODEPTR; // NODEPTR is a nd pointer got it?
typedef struct nd NODE ; // and NODE is a node
#define HEAD_SENTINEL nullptr  // we dont use a sentinel actually
#define OK 1
#define NOT_OK 0
#define MAYBE 2 // just in case
extern int THE_LIST_COUNT; // how many lists exist globally (for debugging) -- dont remove

// the LIST class (doubly linked)
class LL{
public:
NODEPTR h; // head dont make this private
NODEPTR t ; //tail
int n; // size
LL(); // constructor
~LL();
void add(int); // adds to back
void addF(int x); // add front (do we even use this??)
void MERGESORT(); // the sort function (CAPS because its important)
void prnt(); // print
int getN(){return n;} // getter (sometimes)
int getn(){return this->n;} // another getter (same thing basically) TODO consolidate
// helper stuff dont call directly (but its public because private is hard)
NODEPTR _DO_SORT(NODEPTR x); // recurse
NODEPTR do_merge(NODEPTR a,NODEPTR b); // merges two halves
NODEPTR do_split_part(NODEPTR head); // splits in half returns 2nd half
void fixLinks(); // fix prev ptrs at end (hack)
};

// util funcs (global because why not)
void doTheThing(vector<int> v); // does the thing (sorts and prints)
vector<int> sortIt(vector<int>&v); // sorts returning vector
int compare_ints(int a,int b); // returns 1 if a<b else 0 probably
#endif
#define STUFF_H_END // mark the end of the header (?)
//EOF
