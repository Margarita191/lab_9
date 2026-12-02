import math

def calc_sum(x):
    total_sum = 0
    for k in range(1, 10):
        numerator = math.log(x + 1)
        denominator = (x + k) ** k
        total_sum += numerator / denominator
    return total_sum

x = float(input("Введіть значення x (x > -1): "))

if x <= -1:
    print("Помилка! Значення x повинно бути більшим за -1.")
else:
    result = calc_sum(x)
    print(f"Значення суми: {result:.4f}")
