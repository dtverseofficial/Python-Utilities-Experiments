#max,min,mean value stored in a list
import statistics as s
n = int(input("ENTER TOTAL NUMBER OF ELEMENTS: "))
l = []
for i in range(n):
    e = int(input("ENTER ELEMENT " +str(i+1) + ':'))
    l.append(e)
print(l)
print(max(l))
print(min(l))
print(s.mean(l))
