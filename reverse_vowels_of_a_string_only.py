class Soluion:
    def reverseVowels(self, s: str) -> str:
        vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
        hashmap = {}
        l = []

        for i in range(len(s)):
            l.append(s[i])
            if s[i] in vowels:
                hashmap[i] = s[i]

        indices = list(hashmap.keys())
        reversed_vowels = list(hashmap.values())
        reversed_vowels.reverse()

        for i in range(len(indices)):
            l[indices[i]] = reversed_vowels[i]

        return ''.join(l) 

    # print(reverseVowels('IceCream'))  #  I e e a   
                                    #  a e e I
                                    #  aceCreIm
