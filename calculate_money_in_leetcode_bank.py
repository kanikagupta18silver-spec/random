# He starts by putting in $1 on Monday, the first day. Every day from Tuesday to Sunday, he will put in $1 more than the day before. On every subsequent Monday, he will put in $1 more than the previous Monday.

# Given n, return the total amount of money he will have in the Leetcode bank at the end of the nth day.

def totalMoney(n: int) -> int:
    stk = [1]
    summ = 0
    for i in range(n-1):
        if len(stk) == 7:
            summ += sum(stk)
            x = stk[0]
            stk.clear()
            stk.append(x+1)
        else:
            stk.append(stk[-1] + 1)

    if stk:
        summ += sum(stk)

    return summ

# print(totalMoney(4))  # 1 + 2 + 3 + 4