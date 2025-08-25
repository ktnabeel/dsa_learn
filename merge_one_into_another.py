def merge_one_into_another(first, second):
    """
    Args:
     first(list_int32)
     second(list_int32)
    Returns:
     list_int32
    """
    # Write your code here.
    i = len(first) - 1 
    j = len(first) - 1
    k= len(second) - 1
    
    while i >=0 and j >=0:
        if first[i] <= second[j]:
            second[k] = second[j]
            k -= 1
            j -=1
        else:
            second[k] = first[i]
            k -= 1
            i -= 1
    while i >= 0 :
        second [k] = first[i]
        k -= 1
        i -= 1
        
            
    return second

first =  [1, 3, 5]
second = [2, 4, 6, 0, 0, 0]    

print(merge_one_into_another(first,second))