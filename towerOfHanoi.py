
third_dict = {
    (1, 2): 3,
    (2, 1): 3,
    (1, 3): 2,
    (3, 1): 2,
    (2, 3): 1,
    (3, 2): 1,
}

memos = dict()

def helper(n, src, dst):
    if (n, src, dst) in memos:
        return memos[(n, src, dst)]

    if n == 0:
        return [[]]

    if n == 1:
        return [[src, dst]]

    aux = third_dict[(src, dst)]
    res = helper(n - 1, src, aux)
    res.append([src, dst])
    res.extend(helper(n - 1, aux, dst))

    memos[(n, src, dst)] = res[:]
    return res


def tower_of_hanoi(n):
    """
    Args:
     n(int32)
    Returns:
     list_list_int32
    """
    return helper(n, 1, 3)

print( tower_of_hanoi(3)    )