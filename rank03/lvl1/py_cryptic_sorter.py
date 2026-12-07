import heapq

def cryptic_sorter(strings: list[str]) -> list[str]:
    key = lambda s: (len(s), s.lower(), sum(c in "aeiou" for c in s.lower()))
    return heapq.nsmallest(len(strings), strings, key=key)
