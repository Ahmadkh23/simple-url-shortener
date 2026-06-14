import string

BASE62 = string.ascii_letters + string.digits

def encode_base62(num: int) -> str :
    if num == 0 :
        return BASE62[0]
    base62 = []
    base = len(BASE62)

    while num > 0 :
        num , rem = divmod(num , base)
        base62.append(BASE62[rem])
    return ''.join(reversed(base62))

def decode_base62(short: str) -> int :
    base = len(BASE62)
    num = 0 

    for char in short:
        num = num * base + BASE62.index(char)
    
    return num