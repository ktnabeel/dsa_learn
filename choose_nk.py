def ncr(n, r):
    """
    Args:
     n(int32)
     r(int32)
    Returns:
     int32
    """
    # Write your code here.
    temp = [[0] * r] * n
    
    for row in range(0,n):
        temp[row][0] =1
    
    for col in range(0,r):
        temp[0][col] =1
        
    for row in range(1,n):
        for col in range(min(row,r)):
            temp[row][col]= temp[row-1][col-1] + temp[row-2][col-2]
    
        
        
    return temp[n][r]


print(ncr(5, 3))