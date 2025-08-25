numbers = [10,20,30,40,50,60,70,80,90]
result = 0
for num in numbers:
    result += num

#print( result)

#print(sum(numbers))

#for idx,value in enumerate(numbers, start = 1):
     #print(idx,value)

a = [1,2,3]
b = ["a","b","c","d"]

#for val1, val2 in zip(a,b):
 #   print(val1, val2)

events = [("learn", 5),("learn",10),("relaxed",20)]
minutes_studied = 0
for event in events:
    if event[0] == "learn":
        minutes_studied += event[1]
#print(minutes_studied)        

study_time = [event[1] for event in events if event[0] == "learn"]
minutes_studied = sum(study_time)
print(minutes_studied)

minutes_studied = sum(study_time)
print(minutes_studied)

