def input_array(name):
    n = int(input(f"Введіть кількість елементів масиву {name}: "))
    arr = []
    for i in range(n):
        element = int(input(f"{name}[{i}] = "))
        arr.append(element)
    return arr

def calc_sum(arr):
    total = 0
    for num in arr:
        if num > 0:
            total += num ** 2
    return total

array_a = input_array("A")
array_b = input_array("B")

sum_a = calc_sum(array_a)
sum_b = calc_sum(array_b)

print("Масив A:", array_a)
if sum_a > 0:
    print("Сума квадратів додатних елементів:", sum_a)
else:
    print("Додатних елементів немає.")

print("-" * 50)

print("Масив B:", array_b)
if sum_b > 0:
    print("Сума квадратів додатних елементів:", sum_b)
else:
    print("Додатних елементів немає.")
