def how_many_bsts(n):
    """
    Args:
     n(int32)
    Returns:
     int64
    """
    # Write your code here.
    cache = {0:1, 1:1}
    def helper(num):
        if num in cache:
            return cache[num]
    
        count = 0  
        for i in range(1,num+1):
            #print("When count = ",count, "helper=", helper(i -1))
            count += helper(i-1) * helper(num-i)
            
        cache[num] = count   
        return count
        
    return helper(n)

n = 3

print(how_many_bsts(n))
