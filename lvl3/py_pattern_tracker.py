def pattern_tracker(text: str) -> int:
    return sum(a.isdigit() and b.isdigit() and int(b) == int(a) + 1
               for a, b in zip(text, text[1:]))
