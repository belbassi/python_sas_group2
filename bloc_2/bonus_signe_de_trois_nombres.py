num_1 = float(input("a : "))
num_2 = float(input("b : "))
num_3 = float(input("c : "))
if num_1 == 0 or num_2 == 0 or num_3 == 0:
    print("nul")
elif (num_1 > 0) == (num_2 > 0) == (num_3 > 0):
    print("positif")
else:
    print("negatif")
