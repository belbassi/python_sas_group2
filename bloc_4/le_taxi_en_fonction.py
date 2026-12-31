def prix_course(compteur, heure):
    if compteur < 0:
        return "prix est negative"
    if not (0 <= heure <= 23):
        return "heure est inacceptable!, entre 0 et 23"
    if heure >=20 or heure < 6:
        to_pay = compteur * 1.5
        return to_pay
    else:
        return compteur

assert prix_course(10, 19) == 10    # Avant 20 h
assert prix_course(10, 20) == 15.0  # À 20 h pile
assert prix_course(10, 5) == 15.0   # Tôt le matin
print("all works")
