def allCombinations (inputString):
    partialSol = []
    result = []
    index = 0
    return helperCombi(inputString,index, partialSol, result)

# def helperCombi(inputString,index, partialSol, result):
#     if len(inputString) == index :
#         result .append([ partialSol])
#         return result
#     else:
#         if inputString[index].isalpha() :
#             helperCombi(inputString ,index + 1, partialSol +  inputString[index].lower() , result)
#             helperCombi(inputString ,index + 1, partialSol  + inputString[index].upper() , result)
#         else:
#             helperCombi(inputString ,index + 1, partialSol + inputString[index] , result)

#     return result

def helperCombi(inputString,index, partialSol , result):
    #base case
    if index == len(inputString):
        result.append("".join(partialSol))
        return result
    #rec case
    if inputString[index].isalpha():
        partialSol.append(inputString[index].lower())
        helperCombi(inputString, index + 1, partialSol, result)
        partialSol.pop()
        partialSol.append(inputString[index].upper())
        helperCombi(inputString, index + 1, partialSol , result)
        partialSol.pop()
    else:
        partialSol.append(inputString[index])
        helperCombi(inputString, index + 1, partialSol, result)
        partialSol.pop()
    
    return result


string = "a1b2"
print(allCombinations(string))