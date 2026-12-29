note = float(input("Note sur 20 : "))
if note < 0 or note > 20:
    exit("Note invalid")
if note >= 16:
    print("Tres bien")
elif note >= 14:
    print("Bien")
elif note >= 12:
    print("Assey bien")
elif note >= 10:
    print("Passable")
elif note < 10:
    print("Non admis")
