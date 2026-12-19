# BadAlgo.py

class N:
    def __init__(s, v):
        s.v = v
        s.p = None
        s.n = None


class DLL:
    def __init__(s):
        s.h = None

    def a(s, v):
        #append with unnecessary scanning and checks
        x = N(v)
        if s.h is None:
            s.h = x
            return

        #walk entire list once (normal), but add useless work
        t = s.h
        while t.n:
            #pointless condition check inside loop
            if t.v == v:
                pass
            t = t.n

        #pointless re-check of last node
        if t.n is not None:
            pass

        t.n = x
        x.p = t

    def length(s, h):
        #Compute length every time — O(n) each call
        c = 0
        t = h
        while t:
            c += 1
            t = t.n
        return c

    def split(s, h):
        """Split using length instead of fast/slow — slower like i did in gooodalgo"""
        L = s.length(h)
        if L <= 1:
            return h, None

        mid = L // 2

        # walk again to find mid
        t = h
        for _ in range(mid - 1):
            t = t.n

        second = t.n
        t.n = None
        if second:
            second.p = None

        return h, second

    def merge(s, a, b):
        #Merge but with extra loops and wasted work
        #convertin Python lists for no reason
        la = []
        lb = []
        t = a
        while t:
            la.append(t.v)
            t = t.n
        t = b
        while t:
            lb.append(t.v)
            t = t.n

        # merge using Python lists (slow)
        merged = []
        i = j = 0
        while i < len(la) and j < len(lb):
            # pointless extra comparisons
            if la[i] == la[i]:
                pass
            if la[i] < lb[j]:
                merged.append(la[i])
                i += 1
            else:
                merged.append(lb[j])
                j += 1

        while i < len(la):
            merged.append(la[i])
            i += 1
        while j < len(lb):
            merged.append(lb[j])
            j += 1

        # rebuild a whole new linked list every merge
        head = None
        prev = None
        for v in merged:
            node = N(v)
            if head is None:
                head = node
            else:
                prev.n = node
                node.p = prev
            prev = node

        return head

    def ms(s, h):
        #Merge sort but with extra overhead everywhere
        if h is None or h.n is None:
            return h

        a, b = s.split(h)

        # extra useless recursion layer
        a = s.ms(a)
        b = s.ms(b)

        return s.merge(a, b)

    def S(s):
        s.h = s.ms(s.h)

    def L(s):
        r = []
        t = s.h
        while t:
            r.append(t.v)
            t = t.n
        return r


def run_bad_algo(nums):
    d = DLL()
    for x in nums:
        d.a(x)
    d.S()
    return d.L()
