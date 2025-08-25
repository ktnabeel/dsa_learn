"""
def staircaseTraversal(height, maxSteps):
    # Write your code here.
    results = [x * 0 for x in range(height +1 ) ]
    results[0],results[1] = 1,1
    for i in range(2, height+ 1):
        results[i] = results[i-2] + results[i-1]
        
    return results[height]

"""

# def staircaseTraversal(height,maxSteps):
#     return numberOfWaysToTraverse(height, maxSteps)

# def numberOfWaysToTraverse(height, maxSteps):
#     if height <= 1:
#         return 1
#     ways = 0
#     for step in range(1,min(height,maxSteps) + 1):
#         ways += numberOfWaysToTraverse(height - step,maxSteps)

#     return ways

# def staircaseTraversal(height,maxSteps):
#     return numberOfWaysToTraverse(height, maxSteps, {0: 1, 1: 1})

# def numberOfWaysToTraverse(height, maxSteps, result):
#     if height in result:
#         return result[height]
#     ways = 0
#     for step in range(1,min(height,maxSteps) + 1):
#         ways += numberOfWaysToTraverse(height - step,maxSteps,result)
    
#     result[height] = ways
#     return ways

# def staircaseTraversal(height, maxSteps):
#     # Write your code here.
#     results = [0 for _ in range(height +1) ]
#     results[0]= results[1] = 1
#     for currentHeight in range(2, height + 1):
#         step = 1
#         while step <= maxSteps and step <= currentHeight:
#             results[currentHeight] = results[currentHeight] + results[currentHeight-step]
#             step += 1
        
#     return results[height]

def staircaseTraversal(height, maxSteps):
    currentNumberOfWays = 0
    waysToTop = [1]
    for currentHeight in range(1,height + 1):
        startOfWindow = currentHeight - maxSteps  - 1
        endOfWindow = currentHeight - 1
        if startOfWindow >= 0:
            currentNumberOfWays -= waysToTop[startOfWindow]
        
        currentNumberOfWays += waysToTop[endOfWindow]
        waysToTop.append(currentNumberOfWays)
    return waysToTop[height]

    

height = 6
maxSteps = 2
print(staircaseTraversal(height, maxSteps))