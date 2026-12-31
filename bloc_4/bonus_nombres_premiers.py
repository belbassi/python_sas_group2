def est_premier(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
def compter_premiers(limite):
    c = 0
    for i in range(1, limite + 1):
        if est_premier(i):
            c += 1
    return c

print(est_premier(91))
print(compter_premiers(100))
