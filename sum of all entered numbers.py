n = 0
t = input("Enter a number or 'Done': ")
while t != 'done' and t != 'Done' and t != 'DONE' :
    num = int(t)
    n = n + num
    t = input("Enter a number or 'Done': ")
print ('The sum of all the number entered is', n)
