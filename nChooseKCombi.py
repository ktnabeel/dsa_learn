def find_combinations(n, k):
    """
    Args:
     n(int32)
     k(int32)
    Returns:
     list_list_int32
     
           /    \
          / \   / \
         /\ /\ /\ /\
        
     
    """
    return_list = []
    input_list = list(range(1, n+1))
    running_list = []
    helper(input_list, return_list, k, running_list)
    return return_list

def helper(input_list, return_list, k, running_list):
    if len(input_list) == k:
        return_list.append(running_list + input_list)
        return 
    
    if k == 1:
        for i in input_list:
            return_list.append(running_list + [i])
        return

    first_element = input_list[0]            
    input_list = input_list[1:]
    #include
    helper(input_list, return_list, k-1, running_list + [first_element])
    #exclude 
    helper(input_list, return_list, k, running_list)







n = 6
k = 2

print(find_combinations(n, k))


# def helper(input_list, return_list, k, running_list):
#     if k == len(input_list):
#         return_list.append(running_list + input_list)
#         return
#     if k == 1:
#         for item in input_list:
#             return_list.append(running_list + [item])
#         return
#     current_number = input_list[0]
#     input_list = input_list[1:]
#     print("Current Number=" ,current_number)
#     print("Input List" , input_list)
#     helper(input_list, return_list, k-1, running_list + [current_number])
#     helper(input_list, return_list, k, running_list)
