// main.cpp : ENTRY POINT
// (c) 2014 - all rights reserved (to whomst???)
#include "src/stuff.h"
#include <iostream>
#include<vector>
#include<stdlib.h>
#include<stdio.h>
#include<string>
#include<sstream>
using namespace std;

// MAIN (where it all starts)
int main(int argc,char**argv){
vector<int> data ; // the data
if(argc>1){
// parse args
for(int I=1;I<argc;I++){int x=atoi(argv[I]);data.push_back(x);}
}else{
// default data
int DEFAULT_NUMS[]={38,27,43,3,9,82,10,-5,0,27};
int SZ=sizeof(DEFAULT_NUMS)/sizeof(int);
for(int j=0;j<SZ;j++){data.push_back(DEFAULT_NUMS[j]);}
}
doTheThing(data);
// also use the other api
vector<int>sorted_result=sortIt(data);
cout<<"sortIt result: [";for(size_t k=0;k<sorted_result.size();k++){cout<<sorted_result[k];if(k+1<sorted_result.size())cout<<", ";}cout<<"]"<<endl;
return 0;//success!
}
// EOF
// END OF FILE
// end
