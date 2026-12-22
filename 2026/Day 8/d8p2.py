seed = ["q","s","j","d","p","k","m","v"]
answer = ""
passwordStart = 100000000000000+1457
passwordLength = 16
step = 1
start = -1
while len(seed) <= (passwordStart+passwordLength):
    for i in range(step,0,-1):
        seed.append(seed[start+i])

    start += 1
    step += 1

for j in range(passwordStart-1,(passwordStart+passwordLength-1)):
    answer = answer + seed[j]

print(answer)