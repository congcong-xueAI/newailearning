import random

count = [0,0,0,0,0,0]
for i in range(60000):
    randomnum = random.randrange(1,7)
    count[randomnum-1]+=1

print(count)