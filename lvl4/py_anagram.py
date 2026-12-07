def anagram(s1: str, s2: str) -> bool:
    f = lambda s: sorted(s.lower().replace(" ", ""))
    return f(s1) == f(s2)
