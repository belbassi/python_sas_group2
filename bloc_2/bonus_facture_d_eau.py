volume = float(input("Volume en m3 : "))
if volume < 0:
    print("le volume doit etre positive.")
else:
    if volume <= 6:
        price = volume * 2
    elif volume <= 20:
        price = 6 * 2 + (volume - 6) * 5
    else:
        price = 6 * 2 + 14 * 5 + (volume - 20) * 8
print(f"A payer : {price:.2f}")
