n = int(input("Введіть ціле число n (n ≥ 2): ").strip())
if n < 2:
    print("Помилка: n повинно бути не менше за 2.")
    exit()
t = 0
for i in range(1, n):
    t += i * (i + 1)
print(f"Вираз дорівнює: {t}")