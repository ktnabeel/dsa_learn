def twoNumberSum(array, targetSum):
    # Write your code here.
    hashTable  = set()
    result  = []
    for i in range(0,  len(array)):
        print(i,targetSum - array[i])
        if (targetSum - array[i]) in hashTable:
            result.append(array[i]) 
        print("Current Hashtable", hashTable)
        hashTable.add(array[i])
    
    print(result)

    return result;
            
twoNumberSum([3, 5, -4, 8, 11, 1, -1, 6], 10)