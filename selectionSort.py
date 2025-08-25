def selectionSort(array):
    for i in range(len(array) -1):
        minIndex = i                    
        for j in range(i+1, len(array)):
            if array[j] < array[minIndex]:
                minIndex = j
        array[i],array[minIndex] = array[minIndex],array[i]


array = [1, 2, 3]
selectionSort(array)
print(array)

print(all (array[i] <= array[i+1] for i in range (len(array) -1) ))