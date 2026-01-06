def stringCount( s: str) -> int:
    d = {}
    i = 0
    while i < len(s):
        if not s[i] in d:
            d[s[i]] = 1
        else:
            d[s[i]] += 1
        i += 1
    
    return len(d.keys())

print(stringCount("pwwkew"))
