while True:
    def volfinder(l,w,h):
        v = w*h*l
        return v
    l = int(input("Enter length(in cms): "))
    w = int(input("Enter Width(in cms): "))
    h = int(input("Enter Height(in cms): "))
    v = volfinder(l,w,h)
    if l == w and w == h:
        print("Volume of cube = ",v,"cubic cm")
    else:    
        print("Volume of cuboid = ",v,"cubic cm")
