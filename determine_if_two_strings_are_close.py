def closeStrings(word1: str, word2: str) -> bool:
    
    if len(word1) != len(word2):
        return False
    
    word1 = list(word1)
    word2 = list(word2)
    n = len(word1)

    for i in range(1, n):
        if word1[i-1] != word2[i-1]:
            word1[i], word1[i-1] = word1[i-1], word1[i]

    if word1 == word2:
        return True, ''.join(word1), ''.join(word2)
    
    
        

    
print(closeStrings('cabbba', 'abbccc'))
#1, 2, 3
# 1, 2, 3
    


        

