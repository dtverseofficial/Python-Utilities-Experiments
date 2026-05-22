#WITH PARAMETER AND RETURN TYPE
print("WITH PARAMETER AND RETURN TYPE")
def gstcalcul1(rate,amt):
    gst = (rate*amt)/100
    return gst
rate = int(input("Enter rate: "))
amt = int(input("Enter amount: "))
gst = gstcalcul1(rate,amt)
print(gst)
print("")

#WITH PARAMETER AND NO RETURN TYPE
print("WITH PARAMETER AND NO RETURN TYPE")
def gstcalcul2(rate,amt):
    gst = (rate*amt)/100
    print(gst)
rate = int(input("Enter rate: "))
amt = int(input("Enter amount: "))
gst = gstcalcul2(rate,amt)
print("")

#WITHOUT PARAMETER AND RETURN TYPE
print("WITHOUT PARAMETER AND RETURN TYPE")
def gstcalcul3():
    rate = int(input("Enter rate: "))
    amt = int(input("Enter amount: "))
    gst = (rate*amt)/100
    return gst
gst = gstcalcul3()
print(gst)
print("")

#WITHOUT PARAMETER AND NO RETURN TYPE
print("WITHOUT PARAMETER AND NO RETURN TYPE")
def gstcalcul4():
    rate = int(input("Enter rate: "))
    amt = int(input("Enter amount: "))
    gst = (rate*amt)/100
    print(gst)
gst = gstcalcul4()

