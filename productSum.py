def productSum(array, multiplier=1):
    # Write your code here.
    finalSum = 0
    for i in range(len(array)) :
        #print(type(array[i]))        
        if type(array[i]) == list:
            finalSum += productSum(array[i], multiplier + 1)
        else:
            finalSum += array[i]
    
    return finalSum * multiplier

array = [5, 2, [7, -1], 3, [6, [-13, 8], 4]]
print(productSum(array))