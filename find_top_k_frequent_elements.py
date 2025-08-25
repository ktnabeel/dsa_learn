def find_top_k_frequent_elements(arr, k):
    """
    Args:
     arr(list_int32)
     k(int32)
    Returns:
     list_int32
    """
    # Write your code here.
    
    hashmap = {}
    
    for i in arr:
        if i in hashmap:
            hashmap[i] += 1
        else:
            hashmap[i] = 1
        
    temp = sorted(hashmap, key = hashmap.get, reverse = True ) [:k]
    print(sorted(hashmap, key = hashmap.get, reverse = True ))
    print(temp)
    return temp

arr = [1, 2, 3, 2, 4, 3, 1]
k = 2
result = find_top_k_frequent_elements(arr, k)
