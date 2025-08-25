def generate_palindromic_decompositions(s):
    res=[]
    lastString = s[0]
    slate = s[0]
    def helper(i, slate, lastString):
        # base case
        if i == len(s):
            if is_palli(lastString):
                res.append(slate)
            return
        else:
                
            slate = slate + s[i] 
            print (slate)   
            helper(i + 1, slate, lastString + s[i])
            slate=slate[:-1]
            print (slate)   
            
            if not is_palli(lastString):
                return
            slate = slate + "|" + s[i]
            #after partition next character will be the last string
            helper(i + 1, slate, s[i])
            slate = slate[:-2]

    helper(1, slate, lastString)
    return res  
def is_palli(str):
    l = 0
    r = len(str) - 1
    while l < r:
        if str[l] != str[r]:
            return False
        l += 1
        r -= 1
    return True

s = "abracadabra"
print(generate_palindromic_decompositions(s))
