t=0
while True:
    t += 1
    n = int(input("Ton nomber : "))
    if n == 37:
        print(f"Bravo , Trouve en {t} essais")
        break
    else:
        if n > 37:
            print("Trop grand")
        else:
            print("Trop petit")
