from string import ascii_lowercase as a, ascii_uppercase as A

def whisper_cipher(text: str, shift: int) -> str:
    s = shift % 26
    return text.translate(str.maketrans(a + A, a[s:] + a[:s] + A[s:] + A[:s]))
