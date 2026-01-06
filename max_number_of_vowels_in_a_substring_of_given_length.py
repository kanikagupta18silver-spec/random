def maxVowels(s: str, k: int) -> int:
    n = len(s)
    vowel_count = 0
    vowels = ['a', 'e', 'i', 'o', 'u']
    for i in range(k):
        if s[i] in vowels:
            vowel_count += 1

    max_count = vowel_count

    for i in range(k, n):
        if s[i] in vowels:
            vowel_count += 1
        if s[i-k] in vowels:
            vowel_count -= 1

        max_count = max(max_count, vowel_count)

    return max_count


            