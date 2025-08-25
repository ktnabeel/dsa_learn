for i in range(len(arr)):
        # Find the ith smallest element and swap it with arr[i]
        min = i
        for inner in range(i, len(arr)):
            if arr[inner] < arr[min]:
                min = inner
        (arr[i],arr[min]) = (arr[min],arr[i])

    return arr