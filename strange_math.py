def evalRPN( tokens: list[str]) -> int:

        stk = []
        import math
        

        for x in tokens:
            if x not in  ['+', '-', '*', '/']:
                stk.append(x)
            else:
                r = int(stk.pop())
                l = int(stk.pop())
                if x =='+':
                    res = l + r 
                elif x =='-':
                    res = l - r 
                elif x =='*':
                    res = l * r 
                else:
                    res = l / r 

                res = math.ceil(res) if res < 0 else math.floor(res) 

                stk.append(res)

        return stk[0]

print(evalRPN(['2', '3', '+', '2', '-']))

                
                