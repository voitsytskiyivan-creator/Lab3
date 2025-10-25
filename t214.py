pos = neg = zer = 0
while True:
    s = input("Введіть число (щоб закінчити вводити числа, залиште пустим):")
    if s == "":
        break
    x = int(s)
    if x > 0:
        pos += 1
    elif x < 0:
        neg += 1
    else:
        zer += 1
print(f"Кількість додатніх, від`ємних та нулів: {pos}, {neg}, {zer}")