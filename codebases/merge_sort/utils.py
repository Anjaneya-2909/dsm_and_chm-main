from compare import less


def split(xs):
    mid = len(xs) // 2
    return xs[:mid], xs[mid:]


def merge(a, b):
    out = []
    i = j = 0
    while i < len(a) and j < len(b):
        if less(a[i], b[j]):
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    out.extend(a[i:]); out.extend(b[j:])
    return out
