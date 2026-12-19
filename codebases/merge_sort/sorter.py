from utils import split, merge
from compare import less


def merge_sort(xs):
    if len(xs) <= 1:
        return xs
    left, right = split(xs)
    return merge(merge_sort(left), merge_sort(right))


def is_sorted(xs):
    return all(not less(xs[i + 1], xs[i]) for i in range(len(xs) - 1))
