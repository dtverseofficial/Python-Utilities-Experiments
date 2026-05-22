pt1m = int(input("Enter maximum marks of PT-1: "))
pt2m = int(input("Enter maximum marks of PT-2: "))
hym = int(input("Enter maximum marks of H/Y: "))
while True:
    print("")
    print("Enter pT-1 marks '999' to EXIT")
    print("")
    pt1 = int(input("Enter marks scored in PT-1: "))
    if pt1 == 999:
        break
    pt2 = int(input("Enter marks scored in PT-2: "))
    hy = int(input("Enter marks scored in H/Y: "))
    x = (pt1/pt1m)*10
    y = (pt2/pt2m)*10
    z = (hy/hym)*30
    a = x+y+z
    r = (33-a)/0.5
    print("You need to score",r,"marks in annual exam")
    
