import numpy as np

def matrix(nums):

    

    # Create a 2D array
    array = np.array(nums)

    # Display the array as a matrix
    print(np.matrix(array))
        

def unique_paths(n, m):
    """
    Args:
     n(int32)
     m(int32)
    Returns:
     int32
    """
    # Write your code here.
    result = [[0] * (m+1)] * (n +1)
    
    for row in range(0,n):
        result[row][0] = 1
    #for col in range(0,m):
     #   result[0][col] = 1
    print("After Initializing", matrix(result))   
    rows = len(result)
    cols = len(result[0])
    row = col = 0 
    for row in range(0,rows):
        for col in range(0,cols):
            
            if col == 0 or row == col:
                result[row][col] = 1
            else:
                result[row][col] = result[row-1][col-1] + result[row][col-1]
            #col += 1
        #row += 1
    print("Final Result",matrix(result))



        
    
    

print(unique_paths(5,3))