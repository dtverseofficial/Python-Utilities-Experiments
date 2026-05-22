import json

str1 = input("Enter a Paragraph or Line: ")
l1 = str1.split()
d = {}
for ch in l1:
    if ch not in d:
        d[ch] = l1.count(ch)

print(d)




  










































































#Sample: Once upon a time, there was a boy named Akka Miyan. He uses to get beaten by various classmates during
#Chemistry's period in the chemitry lab. Once a accha baccha named Devendra Tiwari beat Akka on which he
#reacted and then Devendra killed him.
