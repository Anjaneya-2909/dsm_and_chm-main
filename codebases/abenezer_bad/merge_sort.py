class MergeSort:
    def __init__(self, l):
        self.h = None
        p = None
        for x in l:
            n = type('N', (), {'v': x, 'p': None, 'n': None})()
            if not self.h: self.h = n
            if p: p.n = n; n.p = p
            p = n

    def merge_sort(self):
        def srt(h):
            if not h or not h.n: return h
            s, f = h, h
            while f.n and f.n.n: s = s.n; f = f.n.n
            r = s.n; s.n = None
            if r: r.p = None
            return mg(srt(h), srt(r))
        def mg(a, b):
            if not a: return b
            if not b: return a
            if a.v <= b.v: a.n = mg(a.n, b); a.n.p = a; return a
            b.n = mg(a, b.n); b.n.p = b; return b
        self.h = srt(self.h)
        r, c = [], self.h
        while c: r.append(c.v); c = c.n
        return r