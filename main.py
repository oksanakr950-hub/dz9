dollar = 43.5

try:
    uah = float(input("Введіть кількість валюти (грн): "))
    UahInDollar = uah / dollar
    print(f"{uah}₴ в доларах — {round(UahInDollar, 2)}$")
except ValueError:
    print("Будь ласка, вводьте тільки цифри.")