money = int(input("Monnaie a rendre : "))
b_50 = money // 50
print(f"Billets de 50 : {b_50}")
r = money % 50

b_20 = r // 20
print(f"Billets de 20 : {b_20}")
r %= 20

p_10 = r // 10
print(f"Pieces de 10 : {p_10}")
r %= 10

p_5 = r // 5
print(f"Pieces de 5 : {p_5}")
r %= 5

p_2 = r // 2
print(f"Pieces de 2 : {p_2}")

p_1 = r % 2
print(f"Pieces de 1 : {p_1}")

