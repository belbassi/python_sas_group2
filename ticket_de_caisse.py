article = input("Article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantite : "))
remise = float(input("Remise en % : "))


Total = prix * quantite
print(f"{quantite} x {article}")
print(f"Total     : {Total:.2f} DH")
re = Total * remise / 100
print(f"Remise    : {re:.2f} DH")
to_pay = Total - re
print(f"A payer   : {to_pay:.2f} DH")
