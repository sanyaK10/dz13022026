numbers = list(map(int, input("Введіть числа: ").split()))
x = int(input("Введіть кількість зсувів"))
for i in range(x):
    last = numbers.pop()
    numbers.insert(0,last)
print(numbers)