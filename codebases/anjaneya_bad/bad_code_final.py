class N:
    def __init__(self, d):
        self.d = d
        self.n = None
        self.p = None

class S:
    def mkdll(self, x):
        if not x: 
            return None
        h = N(x[0])
        c = h
        for i in range(1, len(x)):
            nn = N(x[i])
            c.n = nn
            nn.p = c
            c = nn
        return h
    
    def mid(self, h):
        if not h or not h.n: 
            return h
        s = f = h
        pv = None
        while f and f.n:
            pv = s
            s = s.n
            f = f.n.n
        if pv:
            pv.n = None
            s.p = None
        return s
    
    def mg(self, l, r):
        if not l: 
            return r
        if not r: 
            return l
        m = None
        c = None
        while l and r:
            if l.d <= r.d:
                nd = l
                l = l.n
            else:
                nd = r
                r = r.n
            nd.n = None
            nd.p = None
            if not m:
                m = c = nd
            else:
                c.n = nd
                nd.p = c
                c = nd
        rem = l if l else r
        if rem:
            if c:
                c.n = rem
                rem.p = c
            else:
                m = rem
        return m
    
    def ms(self, h):
        if not h or not h.n: 
            return h
        md = self.mid(h)
        l = self.ms(h)
        r = self.ms(md)
        return self.mg(l, r)
    
    def cvt(self, h):
        c = h
        while c:
            c.p = None
            c = c.n
        return h
    
    def arr(self, h):
        res = []
        c = h
        while c:
            res.append(c.d)
            c = c.n
        return res
    
    def run(self, nums):
        h = self.mkdll(nums)
        h = self.ms(h)
        h = self.cvt(h)
        return self.arr(h)

s = S()
n = [64, 34, 25, 12, 22, 11, 90, 88]
print("Input:", n)
print("Output:", s.run(n))

n2 = [50, 30, 70, 20, 80, 10]
print("\nInput:", n2)
print("Output:", s.run(n2))

n3 = [5, 2, 8, 1, 9, 3]
print("\nInput:", n3)
print("Output:", s.run(n3))

n4 = [100]
print("\nInput:", n4)
print("Output:", s.run(n4))

n5 = [15, 7, 19, 3, 11]
print("\nInput:", n5)
print("Output:", s.run(n5))
