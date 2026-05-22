import random as r
def randnogen(n1,n2):
    n = r.randint(n1,n2)
    print(n)

n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))
for i in range(3):
    randnogen(n1,n2)
