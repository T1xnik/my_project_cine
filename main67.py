# s = ("хлеб 40, молоко 60, сыр 120")
# d = {}
# for item in s.split(", "):
#     name, price = item.split(" ")
#     d[name] = int(price)
# print(d)  


import random
from collections import Counter

def roll_dice(count=1):
    return [random.randint(1, 6) for _ in range(count)]

def main():
    try:
        n = int(input("Сколько кубиков бросить? [1]: ") or "1")
        r = int(input("Сколько раз бросить? [1]: ") or "1")
    except ValueError:
        print("Неверный ввод")
        return

    totals = []
    for i in range(1, r + 1):
        res = roll_dice(n)
        total = sum(res)
        totals.append(total)
        print(f"Бросок {i}: {res} -> сумма {total}")

    print("\nСтатистика сумм:")
    for s, cnt in sorted(Counter(totals).items()):
        print(f"{s}: {cnt} раз(а)")

if __name__ == "__main__":
    main()
