def getNthFib(n):
    # Write your code here.
    return addSeq(n, 0,1)    

def addSeq(n, b1, b2):
    if n == 0 :
        return b1
    else:
        return addSeq(n-1, b2, b1+ b2)

n = 6
print( getNthFib(n))        