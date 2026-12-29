note = float(input("enter une note : "))
if 0 <= note <= 20:
    if note >= 14:
        print("bien")
    elif note >= 10:
        print("passable")
    else:
        print("non admis")
else:
    print("fault note")
