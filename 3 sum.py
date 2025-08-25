
def find_zero_sum(arr):
    """
    Args:
     arr(list_int32)
    Returns:
     list_str
    """
    # Write your code here.
    i = j = k = 0
    arr.sort()
    index = []
    temp = 0
    for i in range(len(arr) -1):
        for j in range(i+1,len(arr) -1 ):
            for k in range(j+1, len(arr) -1):
                if arr[i] + arr[j] + arr[k] == 0:
                    op = ["", arr[i],arr[j],arr[k],"" ]
                    index.append( op) 
                    #temp += 1
                
    print(index)
    
                
        
    return index

    {
"arr": [10, 3, -4, 1, -6, 9]
}