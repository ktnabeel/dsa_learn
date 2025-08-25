def swap(balls , left , right):
    balls[left], balls[right] = balls[right], balls[left]
    return balls


def dutch_flag_sort(balls):
    """
    Args:
     balls(list_char)
    Returns:
     list_char
    """
    if len(balls) <=1 :
        return balls
    
    # Write your code here.
    red = -1
    green = -1
    for blue in range(len(balls)):
        if balls[blue] == "G":
            print(" Blue = %3d Green = %3d" % (blue, green)   ) 
            green += 1
            swap(balls,blue,green) 
            print(balls)
        elif balls[blue] == "R":
            green += 1
            print(" green = %3d blue = %3d" % (green, blue)   ) 
            swap(balls, blue, green)
            red += 1
            swap(balls, red, green)
        
    return balls

localballs = ["G", "B", "G", "G", "R", "B", "R", "G"]
print (dutch_flag_sort(localballs))