def twoNumberSum(array, targetSum):
    # Write your code here.
    start = 0
    end = len(array) -1
    array.sort()
    result =[]
    while start < end:
        tot = array[start] + array [end]
        if  tot == targetSum :
            result.append(array[start])
            result.append(array[end])
            start += 1
            end -= 1
        elif tot > targetSum :
            end -= 1            
        else:
            start += 1       
            
    return result