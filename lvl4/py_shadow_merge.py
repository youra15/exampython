from heapq import merge

def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    return list(merge(list1, list2))
