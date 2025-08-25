def powerSet(nums):
    result = []
    slate = []
    i = 0 
    return powerSetHelper(nums, i, slate, result)

def powerSetHelper(nums, i, slate, result):
    # Base case
    if i == len(nums):
        result.append(str(slate))
        return result
    
    #exclude case
    powerSetHelper(nums, i+1, slate, result)
    #include case
    slate.append(nums[i])
    powerSetHelper(nums, i+1, slate, result)
    slate.pop()
    return result
    
    
nums = [1,1,2]
print (powerSet(nums))

