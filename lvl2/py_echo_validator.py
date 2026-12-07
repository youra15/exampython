def echo_validator(text: str) -> bool:
    s = "".join(c.lower() for c in text if c.isalpha())
    return s != "" and s == s[::-1]
