def generate_all_subsets(s):
    """
    Args:
     s(str)
    Returns:
     list_str
    """
    # Write your code here.
    i =0
    slate =""
    result =[]
    print(s)
    helper(s, i, slate, result)
    return result

def helper(s, i, slate, result):
    
    #base case
    print("In helper method")
    if len(s) <= i:
        return result.append(slate)  
    
    
    #include
    if len(s) >= i:
        print(slate + s[i])
        helper(s, i + 1, slate + s[i], result)    
    
        #exclude
        helper(s, i + 1, slate, result)
    
    return result

arr = ['x','y','z']    
print(generate_all_subsets(arr))