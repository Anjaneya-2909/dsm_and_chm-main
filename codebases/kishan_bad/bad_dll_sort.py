"""very bad code on purpose"""


class n:
 def __init__( s,v ):
  s.v=v
  s.p=None
  s.n=None


class ll:
 def __init__(s):
  s.h=None
  s.t=None
 def a( s,v ):
  q=n(v)
  if s.h==None:
   s.h=q
   s.t=q
  else:
   s.t.n=q
   q.p=s.t
   s.t=q
 def o(s):
  z=[]
  c=s.h
  while c!=None:
   z.append(c.v);c=c.n
  return z


class badSorter:
 def __init__(self,x):
  self.x=x
  self.q=ll()
  for i in x:self.q.a(i)

 def m(self,h):
  if h==None or h.n==None:return h
  a=h;b=h
  while b.n!=None and b.n.n!=None:
   a=a.n
   b=b.n.n
  c=a.n
  a.n=None
  if c!=None:c.p=None
  l=self.m(h)
  r=self.m(c)
  return self.j(l,r)

 def j(s,l,r):
  if l==None:return r
  if r==None:return l
  if l.v<r.v:
   l.n=s.j(l.n,r)
   if l.n!=None:l.n.p=l
   l.p=None
   return l
  else:
   r.n=s.j(l,r.n)
   if r.n!=None:r.n.p=r
   r.p=None
   return r

 def go(self):
  self.q.h=self.m(self.q.h)
  return self.q.o()


def sort_numbers(numbers):
 return badSorter(numbers).go()
