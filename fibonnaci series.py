
print ("☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺☺")
n = int(input("Enter the value of n: "))
a = int(input("Enter the starting value: "))
b = int(input("Enter the ending value: "))

print (a,b , end = ' ' )

i = 1
while i <= (n-2):
    c = a+b
    print (c , end = ' ')
    a = b
    b = c
    i = i+1
