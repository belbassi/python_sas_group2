num_1 = float(input("entrer le premier nombre : "))
num_2 = float(input("entrer le second nombre  : "))
if num_1 == 0 or num_2 == 0:
    print("produit nul")
elif (num_1 > 0) == (num_2 > 0):
    print("produit positive")
else:
    print("produit negative")
