
def intToRoman( n: int) -> str:
    
    val = {'3000':'MMM','2000':'MM','1000':'M', '900':'CM', '800':'DCCC', '700':'DCC', '600':'DC',
            '500':'D', '400':'CD', '300':'CCC', '200':'CC', '100':'C',  '90':'XC',  '80':'LXXX',  '70':'LXX',
            '60':'LX',  '50':'L',  '40':'XL',  '30':'XXX',  '20':'XX',  '10':'X',   '9':'IX',   '8':'VIII',
        '7':'VII',   '6':'VI',   '5':'V',   '4':'IV',   '3':'III',   '2':'II',   '1':'I', }
    
    i = 0
    n = str(n)
    j = len(n) - 1
    r = ''

    while i < len(n):
        
        d = int(n[i]) * (10 ** j) 
        if d == 0:
            i  += 1
            j  -= 1
            continue
        r += val[str(d)]
        i  += 1
        j  -= 1

    return r

print(intToRoman(10))  # Output: "MCMXCIV"
print(intToRoman(11))  # Output: "MCMXCIV"

