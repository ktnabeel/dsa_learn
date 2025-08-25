def binarySearch(array, target):
    location = 0
    mid = len(array) // 2
    while mid > 0:
        mid = len (array) // 2
        left, right = array[:mid], array[mid:]
        print(left, right , mid)
        if right[0] == target:
            return location + len(left)
        elif right[0] < target:
            location += len(left)
            array = right
        else:
            array = left
    return -1
        


array = [0, 1, 21, 33, 45, 45, 61, 71, 72, 73]
target =  33

print(binarySearch(array, target))
