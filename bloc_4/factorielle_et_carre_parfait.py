def factorielle(n): 
    return 1 if n <= 1 else n * factorielle(n - 1)
def est_carre_parfait(n):
    return n >= 0 and int(n ** 0.5) ** 2 == n

print(factorielle(0))
print(est_carre_parfait(1))
