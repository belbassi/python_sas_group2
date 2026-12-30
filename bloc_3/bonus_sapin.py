n = int(input("Hauteur : "))
if n < 0:
    exit("positif nomber only!")
for i in range(n):
    space = " " * (n - i - 1)
    star = "*" * (2 * i + 1)
    print(space + star)

