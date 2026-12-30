Total = int(input("entrer un nomber entier : "))
for i in range(1, 4):
    Total += i
    print("Tour", i, "Total", Total)

for i in range(1, 11):
    if i == 4:
        continue
    if i == 8:
        break
    print(i)
        
while True:
    mot = input()
    if mot == "stop":
        break
