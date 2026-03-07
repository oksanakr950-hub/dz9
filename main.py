import urllib.request
import requests

opener = urllib.request.build_opener()

response = opener.open('https://next.privat24.ua/')
print(response)

dollar = 43.5

try:
    uah = float(input("Введіть кількість валюти (грн): "))
    UahInDollar = uah / dollar
    print(f"{uah}₴ в доларах — {round(UahInDollar, 2)}$")
except ValueError:
    print("Будь ласка, вводьте тільки цифри.")