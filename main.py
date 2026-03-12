import requests

response = requests.get("https://api.privatbank.ua/p24api/pubinfo?exchange&coursid=5")
text = response.text

usdIndex = text.find('"USD"')
saleIndex = text.find('"sale":"', usdIndex) + len('"sale":"')
endIndex = text.find('"', saleIndex)
usd = float(text[saleIndex:endIndex])

print("Курс долара:", usd, "UAH")

def func():
    grn = float(input("Введіть суму в гривнях: "))
    dollar = grn / usd
    print("Ваша сума в доларах:", round(dollar, 2), "$")

func()