price = float(input("Prix a compteur : "))
if price < 0:
    exit("prix est negative")

heure = int(input("Heure (0 a 23) : "))
if not (0 <= heure <= 23):
    exit("heure est inacceptable!, enter 0 et 23")
if heure >=20 or heure < 6:
    to_pay = price * 1.5
    print(f"A payer : {to_pay:.2f}")
else:
    print(f"A payer : {price:.2f}")
