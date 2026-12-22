reachable = []
currentNum = [0]
currentNums = []


for _ in range(3):
    for n in currentNum:
        if n == 0:
            op1 = 0
            op2 = 0
            op3 = 1
            op4 = 0
            op5 = 6
            op6 = 0
            op7 = 8
            op8 = 0
            op9 = 0
        else:
            op1 = n // 3
            temp1 = list(map(int,str(n)))
            temp2 = list(map(int,str(n)))
            for i in range(0, len(temp1)):
                if temp1[i] == 1:
                    temp1[i] = 9
            op2 = int(''.join(map(str, temp1)))
            op3 = int(str(n) + str(1))
            op4 = n*5
            op5 = int(str(n) + str(6))
            if len(list(map(int,str(n)))) <= 1:
                op6 = 0
            else:
                op6 = int(str(n)[:-1])
            for j in range(0,len(temp2)):
                if temp2[j] == 0:
                    temp2[j] = 8
            op7 = int(''.join(map(str, temp2)))
            op8 = int(oct(n)[2:])
            op9 = n*7

        currentNums.append(op1)
        currentNums.append(op2)
        currentNums.append(op3)
        currentNums.append(op4)
        currentNums.append(op5)
        currentNums.append(op6)
        currentNums.append(op7)
        currentNums.append(op8)
        currentNums.append(op9)

    for x in currentNums:
        reachable.append(x)
    currentNum = currentNums
    currentNums = []





total = sum(list(dict.fromkeys(reachable)))
print(total)