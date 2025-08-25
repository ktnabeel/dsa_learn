def ncr(n, r):
    """
    Args:
     n(int32)
     r(int32)
    Returns:
     int32
    """
    # Write your code here.
    result = [[0] * (r+1) ] * (n+1)
    print(result)
    row =0
    col =0
    '''for row in range(n+1):
        result[row][0] =1
    
    for col in range(r):
        print(col)
        result[0][col] =1
    '''
    print(result)
    
    for row in range(0,n):
        for col in range(0,min(row,r)):
            if row == col or col == 0:
                result[row][col] =1
            else:
                result[row][col] = result[row-1][col-1]+result[row-1][col]
    print(result)
    return result[n-1][r-1]

print(ncr(5, 3))


'''
for(int i = 0; i <= n; ++i){
        for(int j = 0; j <= r && j <= i; ++j){
            if(i == j || j == 0){
                dp[i][j] = 1;
            }
            else{
                dp[i][j] = (dp[i - 1][j] + dp[i - 1][j - 1]) % P;
            }
        }
    }
    return dp[n][r];
'''