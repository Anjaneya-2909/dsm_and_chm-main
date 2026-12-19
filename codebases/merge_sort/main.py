from sorter import merge_sort, is_sorted


def run():
    data = [5, 2, 9, 1, 7, 3]
    result = merge_sort(data)
    assert is_sorted(result)
    return result


if __name__ == "__main__":
    print(run())
