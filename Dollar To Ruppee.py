def dollartoruppee(d,p):
    r = d*p
    return r
d = int(input("Enter Dollar(s): "))
p = int(input("Enter currunt value of dollar(s): "))
v = dollartoruppee(d,p)
print(d,'$ =',v,'rs')
input()
