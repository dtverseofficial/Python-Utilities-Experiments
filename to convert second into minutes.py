s = int(input("Enter number of seconds: "))
m = s//60
remaining_seconds = s%60
if s >= 0:
    print (m,"minute and ", remaining_seconds , "second"  )
else:
    print ("Please enter a valid input")
input()
