def findThreeLargestNumbers(array):
    # Write your code here.
    top3= []
    max = -1
    if len(array) > 0:
        max = array[0]
    for i in range(len(array)):
        if array[i] >= max:
            top3.append(array[i])
            max = array[i]
            #i += 1
    top3len = len(top3)            
    #if len(top3) > 3:
     #   return top3[top3len -3 :top3len]    
    return top3

array = [141,1,17,-7,-17,-27,18,541,8,7,7]
print(findThreeLargestNumbers(array))