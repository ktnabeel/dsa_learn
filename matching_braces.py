#matching braces
from copy import deepcopy
def findMatchingbraces(n):
    i= 0
    n_open = 0
    n_close = 0
    slate =[]
    results = []
    return helper(n, i, n_open, n_close, slate, results)

def helper(n, i, n_open, n_close, slate, results):

    #base case
    if i == 2 * n :
        results.append(deepcopy(slate))
        #print(slate)
        return results
    
    if n_open < n :
        slate.append('(')
        helper(n, i+1, n_open +1 , n_close, slate, results)
        slate.pop()
    
    if n_open - n_close > 0 :
        slate.append (')')
        helper(n, i+1, n_open, n_close + 1, slate, results)
        slate.pop()
    return results

n = 3
print(findMatchingbraces(n))