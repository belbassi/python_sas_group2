def calculation(a, b):
    somme = a + b
    diff = a - b
    return somme, diff
somme, difference = calculation(17, 7)
assert calculation(12, 5) == (17, 7)
assert calculation(5, 12) == (17 ,-7)

print("its working")
