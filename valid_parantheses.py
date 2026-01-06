def isValid(s: str) -> bool:
        
        d =  {'[':']', '{':'}', '(': ')'}

        l = 0
        t = 1
        r = len(s) - 1

        while l < r:
            if s[l] in d and s[r] == d[s[l]]:
                l += 1
                r -= 1
                continue
            
            elif s[l] in d and s[t] == d[s[l]]:
                t += 2
                l += 2
                continue

            return False
                  
        return True

print(isValid('((((((((({{{{{{{{}}}}}}}})))))))))'))
print(isValid('(((((({{{{{{(}}}}}))))))'))
print(isValid('(){}'))



