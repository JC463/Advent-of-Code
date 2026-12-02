newMapping = {"r":6, "o":1, "y":2, "g":3, "b":4, "v":5}
letterCount = {"r":0, "o":0, "y":0, "g":0, "b":0, "v":0}
userInput = input("Enter input: ")
userInput = list(userInput)
inputText = [] 
currentChar = "r"
length = len(userInput)

for i in range(0,length):
    letterCount[userInput[i]] = letterCount.get(userInput[i],0) + 1

for i in range(0,length):
    order = sorted(newMapping, key=newMapping.get, reverse=True)
    for l in order:
        if letterCount[l] > 0:
            letterCount[l] = letterCount[l] - 1
            inputText.append(l)
            #Update distances
            for j in newMapping.keys():
                newVal = newMapping[j] - newMapping[l]
                if newVal <= 0:
                    newVal += 6
                newMapping[j] = newVal
            break


#Calculate new distance
distances = [6,1,2,3,4,5]
mapping = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
totalDistance = 0

for c in inputText:
    index = mapping.get(c)
    d = distances[index]
    totalDistance += d
    for i in range(0,6):
        newVal = distances[i] - d
        if newVal <= 0:
            newVal += 6
        distances[i] = newVal
print(totalDistance)