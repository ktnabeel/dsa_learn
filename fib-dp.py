
def find_fibonacci(n):
    """
    Args:
     n(int32)
    Returns:
     int32
    """
    # Write your code here.
    result= [0 for i in range(3)]
    result[0] = 0
    result[1] = 1
    #for i in range(2,n):
     #   result.append( result[i-1] + result[i-2])
        
    #return result[n-1]
        
    for i in range(2,n+1):
        print("Value of i",i %3, (i-1) %3 , (i-2)%3 )
        result[i%3] = result[(i-1)%3] + result[(i-2)%3]


    print(result)    
    return result[n%3]


print(find_fibonacci(4))