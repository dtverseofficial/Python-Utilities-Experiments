n = int(input("Enter the number till what want to show table: "))
for r in range(1,11):
    for c in range (1,n + 1):
        p = r*c
        if p < 10:
            print (' ',p,' ',end ='  ')
        else:
            print (p,' ',end = '  ')
    print (  )
