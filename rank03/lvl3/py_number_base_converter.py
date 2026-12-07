from string import digits, ascii_uppercase

def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    try:
        assert number.isalnum() and 2 <= from_base <= 36 and 2 <= to_base <= 36
        n = int(number, from_base)
    except (ValueError, AssertionError):
        return "ERROR"
    D = digits + ascii_uppercase
    res = ""
    while True:
        n, r = divmod(n, to_base)
        res = D[r] + res
        if n == 0:
            return res
