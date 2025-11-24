#Calling libraries
import requests

#api_key = "YOUR_API_KEY_HERE"
api_key = "b6951277f299dab26f8a1344"

currency_type = input("Enter the currency type (USD, EUR, GBP): ").upper()
url = f"https://v6.exchangerate-api.com/v6/b6951277f299dab26f8a1344/latest/{currency_type}"

result = requests.get(url)
data = result.json()

usd_try_rate = data["conversion_rates"]["TRY"]

amount_text = input(f"How much {currency_type} do you want to convert? ")

try:
    amount = float(amount_text)
    total_value = amount * usd_try_rate
    print(f"{amount} {currency_type} is currently equal to {total_value:.2f} TRY")
    
except ValueError:
    print("Please enter a valid number.")