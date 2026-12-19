class N:
    def __init__(self, x):
        self.x = x
        self.p = None
        self.n = None


class L:
    def __init__(self):
        self.h = None

    def add(self, x):
        a = N(x)

        if self.h == None:
            self.h = a
        else:
            b = self.h
            while b.n != None:
                b = b.n
            b.n = a
            a.p = b

    def show(self):
        a = self.h
        while a != None:
            print(a.x, end=" ")
            a = a.n
        print()

    def cut(self, h):
        a = h
        b = h

        while b.n != None and b.n.n != None:
            a = a.n
            b = b.n.n

        c = a.n
        a.n = None

        if c != None:
            c.p = None

        return c

    def mix(self, a, b):
        if a == None:
            return b

        if b == None:
            return a

        if a.x <= b.x:
            a.n = self.mix(a.n, b)
            if a.n != None:
                a.n.p = a
            a.p = None
            return a
        else:
            b.n = self.mix(a, b.n)
            if b.n != None:
                b.n.p = b
            b.p = None
            return b

    def sortit(self, h):
        if h == None or h.n == None:
            return h

        z = self.cut(h)
        a = self.sortit(h)
        b = self.sortit(z)

        return self.mix(a, b)


l = L()

try:
    n = int(input("Enter number of elements: "))

    if n <= 0:
        print("Wrong number. Run again.")
    else:
        d = input("Enter numbers: ")
        v = list(map(float, d.split()))

        if len(v) != n:
            print("Wrong amount of numbers. Run again.")
        else:
            for i in v:
                l.add(i)

            print("Before:")
            l.show()

            l.h = l.sortit(l.h)

            print("After:")
            l.show()

except:
    print("Wrong input. Run again.")
