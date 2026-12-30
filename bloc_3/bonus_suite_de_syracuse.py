n = int(input("Depart : "))
if n < 0:
    exit("only positif numbers.")
c= 0
maxi = n
while n != 1:
    if n % 2 == 0:
        n //= 2
    else:
        n = n * 3 + 1
    c += 1
    if n > maxi:
        maxi = n
        
print(f"{c} etapes, maximum {maxi}")
