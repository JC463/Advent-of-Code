distances = [6,1,2,3,4,5]
mapping = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
inputText = input("Enter input: ")
inputText = list(inputText)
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