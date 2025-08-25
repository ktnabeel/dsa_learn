def mode_presort(array):
    array.sort()
    i= 0
    mode_frequency = 0
    while i < len(array):
        run_length = 1
        runValue = array[i]
        if run_length + 1 < len(array) and runValue == array[run_length+1]:
            run_length += 1
        
        if run_length > mode_frequency:
            mode_frequency = run_length
            mode_value = [runValue]
        elif run_length == mode_frequency:
            mode_value.append(runValue)
        i += run_length
    return mode_value

array = [1,1,1,2,2]
print(mode_presort(array))

