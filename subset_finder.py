def generate_all_subsets(s):
    """
    Args:
     s(str)
    Returns:
     list_str
    """
    # Write your code here.
    results = []
    partial_res = ''
    helper(s, 0, partial_res, results)
    return results
    
def helper(s, idx, partial_res, results):
    #base case
    if idx == len(s):
        results.append(partial_res)
        return results
        
    #recursive_case
    #include
    #print (partial_res)
    helper(s, idx+1, partial_res + str(s[idx]), results)
    #exclude
    helper(s, idx+1, partial_res, results)


array = [1,2,3]
print(generate_all_subsets(array))
