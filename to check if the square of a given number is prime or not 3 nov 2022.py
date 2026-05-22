import math
n = int(input("Enter a number: "))
sq = math.sqrt(n)
print (int(sq))
ctr = 0
#print (range (2,int(sq//2.0)+1))

for i in range (2,int(sq//2.0)+1):
    if sq%i == 0:
        ctr += 1
        break
if ctr == 0:
    print ("Given number is prime")
else:
    print ("Given number is not a prime")

