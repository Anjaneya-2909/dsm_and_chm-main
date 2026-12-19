"""
bad_merge_sort_library.py

This is a terrible merge sort library.
It works, but it is intentionally written in a very bad style.
"""

xXx_global_thing_xXx = []
why_is_this_here = 0


def do_the_thing(lol):
    global xXx_global_thing_xXx
    global why_is_this_here

    xXx_global_thing_xXx = lol
    why_is_this_here = why_is_this_here + 1

    if lol == None:
        return None
    else:
        if len(lol) == 0:
            return []
        else:
            if len(lol) == 1:
                return lol
            else:
                a = []
                b = []
                c = 0

                while c < len(lol):
                    if c < len(lol) / 2:
                        a.append(lol[c])
                    else:
                        b.append(lol[c])
                    c = c + 1

                aa = do_the_thing(a)
                bb = do_the_thing(b)

                i = 0
                j = 0
                zzz = []

                while True:
                    if i < len(aa):
                        if j < len(bb):
                            if aa[i] < bb[j]:
                                zzz.append(aa[i])
                                i = i + 1
                            else:
                                zzz.append(bb[j])
                                j = j + 1
                        else:
                            while i < len(aa):
                                zzz.append(aa[i])
                                i = i + 1
                            break
                    else:
                        if j < len(bb):
                            while j < len(bb):
                                zzz.append(bb[j])
                                j = j + 1
                            break
                        else:
                            break

                temporary_useless_variable = []
                for q in zzz:
                    temporary_useless_variable.append(q)

                if why_is_this_here > -999999:
                    if len(temporary_useless_variable) >= 0:
                        if True:
                            return temporary_useless_variable
                        else:
                            return zzz
                    else:
                        return zzz
                else:
                    return zzz


if __name__ == "__main__":
    abc = [38, 27, 43, 3, 9, 82, 10]
    print(do_the_thing(abc))