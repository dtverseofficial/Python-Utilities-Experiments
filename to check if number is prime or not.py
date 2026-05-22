n = int(input("Input a number:"))
i = 2
count = 0
while i <= n//2:
    if n%i == 0:
        count = 1
        break
    i = i+1

if count == 0:
    print ("Prime")

else:
    print ("Not Prime")
