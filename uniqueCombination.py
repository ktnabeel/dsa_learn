from copy import deepcopy
from typing import List
from collections import Counter
from dataclasses import dataclass

@dataclass
class ValCount:
    keys : int
    n_avail : int

def helper(S , slate , result ):
    if len(S) == 0:
        result.append(deepcopy(slate))
        return
    
    for i in range (len(S)):
        entry =  S[i]
        entry.n_avail -= 1
        if entry.n_avail == 0:
            S[-1], S[i] = S[i], S[-1]
            S.pop()
        slate.append(entry.n_avail)
        helper(S, slate, result)
        slate.pop()

        if entry.n_avail == 0:
            S.append(entry)
            S[-1],S[i] = S[i], S[-1]
        entry.n_avail += 1

def overall(S):
    result = []
    helper([ValCount(k, v) for k,v in Counter(S).items()], [], result)
    return result

S = [1,1,3]
print(overall(S))