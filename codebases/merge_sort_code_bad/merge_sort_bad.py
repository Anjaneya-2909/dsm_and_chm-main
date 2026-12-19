import time
from testdaten import create_numbers

class lIIlIl:
    def __init__(self, lllIII):
        self.lllIII = lllIII
        self.IlIlIl = None
        self.lIllII = None


class IllIlI:
    def __init__(self):
        self.IIllIl = None
        self.llIIll = None

    def IIllILLLLI(self, IlIIIl):
        lIIllI = lIIlIl(IlIIIl)

        if self.IIllIl == None:
            self.IIllIl = lIIllI
            self.llIIll = lIIllI
        else:
            IlllII = self.IIllIl

            while IlllII.lIllII != None:
                IlllII = IlllII.lIllII

            IlllII.lIllII = lIIllI
            lIIllI.IlIlIl = IlllII
            self.llIIll = lIIllI

    def IlIIlIlI(self, llIlII):
        for IlIIIl in llIlII:
            self.IIllILLLLI(IlIIIl)

    def IlIllIlIIlI(self):
        IIlIll = []
        IlIIIl = self.IIllIl

        while IlIIIl != None:
            IIlIll.append(IlIIIl.lllIII)
            IlIIIl = IlIIIl.lIllII

        print(IIlIll)

    def IllIIlIL(self):
        IIlIll = []
        IlIIIl = self.llIIll

        while IlIIIl != None:
            IIlIll.append(IlIIIl.lllIII)
            IlIIIl = IlIIIl.IlIlIl

        print(IIlIll)

    def IlIllIIlIIlIII(self, lIlIIl):
        IlIIll = 0

        while lIlIIl != None:
            IlIIll = IlIIll + 1
            lIlIIl = lIlIIl.lIllII

        return IlIIll

    def IlIlIIlIlIlll(self, llIlII):
        lllIlI = self.IlIllIIlIIlIII(llIlII)
        IIllll = lllIlI // 2
        IlIIIl = llIlII
        llIIII = 0

        while llIIII < IIllll - 1:
            IlIIIl = IlIIIl.lIllII
            llIIII = llIIII + 1

        return IlIIIl

    def IlIIlIlIIlIl(self, IllIIl):
        if IllIIl == None:
            return IllIIl

        if IllIIl.lIllII == None:
            if IllIIl.lIllII == None:
                if IllIIl.lIllII == None:
                    IllIIl.IlIlIl = None
                    return IllIIl

        IIllll = self.IlIlIIlIlIlll(IllIIl)
        lIllIl = IIllll.lIllII
        IIllll.lIllII = None

        if lIllIl != None:
            if lIllIl != None:
                if lIllIl != None:
                    lIllIl.IlIlIl = None

        IlIllI = self.IlIIlIlIIlIl(IllIIl)
        llIllI = self.IlIIlIlIIlIl(lIllIl)

        return self.IllIIlIllIIIl(IlIllI, llIllI)

    def IllIIlIllIIIl(self, lllIlI, IIlIlI):
        lIIIlI = IllIlI()

        while lllIlI != None and IIlIlI != None:
            if lllIlI.lllIII <= IIlIlI.lllIII:
                IllllI = lllIlI.lllIII
                lllIlI = lllIlI.lIllII
                lIIIlI.IIllILLLLI(IllllI)
            else:
                IllllI = IIlIlI.lllIII
                IIlIlI = IIlIlI.lIllII
                lIIIlI.IIllILLLLI(IllllI)

        while lllIlI != None:
            lIIIlI.IIllILLLLI(lllIlI.lllIII)
            lllIlI = lllIlI.lIllII

        while IIlIlI != None:
            lIIIlI.IIllILLLLI(IIlIlI.lllIII)
            IIlIlI = IIlIlI.lIllII

        return lIIIlI.IIllIl

    def IlIllILIIILI(self):
        self.IIllIl = self.IlIIlIlIIlIl(self.IIllIl)
        self.llIIll = self.IIllIl

        if self.llIIll == None:
            return

        self.llIIll.IlIlIl = None

        while self.llIIll.lIllII != None:
            self.llIIll.lIllII.IlIlIl = self.llIIll
            self.llIIll = self.llIIll.lIllII


lIlIlI = IllIlI()
IIllII = create_numbers(10)
lIlIlI.IlIIlIlI(IIllII)

start = time.perf_counter()
lIlIlI.IlIllILIIILI()
end = time.perf_counter()

print("Schlechte Version:", end - start)

print("nachher")
lIlIlI.IlIllIlIIlI()

lllIIl = [10, 4, 6]
lIlIlI.IlIIlIlI(lllIIl)

print("nach neuem einfuegen")
lIlIlI.IlIllIlIIlI()

lIlIlI.IlIllILIIILI()

print("nach nochmal sortieren")
lIlIlI.IlIllIlIIlI()