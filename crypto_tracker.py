# Cryptocurrency Price Tracker - Level 2 Project
# Author: Olayemi Peter
# Codveda Technologies Internship (Level 2 - Intermediate)

import requests
import time

def get_crypto_price(coin_id):
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        'ids': coin_id,
        'vs_currencies': 'usd',
        'include_24hr_change': 'true'
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

def display_price(coin_name, data):
    if not data or coin_name not in data:
        print("Error: Could not retrieve price data.")
        return

    price = data[coin_name]['usd']
    change_24h = data[coin_name].get('usd_24h_change', 0)

    print(f"\n{coin_name.capitalize()} Price Tracker")
    print("-" * 35)
    print(f"Current Price (USD): ${price:,.2f}")
    print(f"24-Hour Change: {change_24h:+.2f}%")
    print("-" * 35)

def main():
    print("Welcome to Codveda Cryptocurrency Tracker!")
    print("Track real-time cryptocurrency prices (powered by CoinGecko API)")

    while True:
        coin = input("\nEnter the cryptocurrency (e.g., bitcoin, ethereum, dogecoin): ").lower().strip()
        if not coin:
            print("Please enter a valid cryptocurrency name.")
            continue

        data = get_crypto_price(coin)
        display_price(coin, data)

        again = input("\nCheck another crypto? (Y/N): ").lower()
        if again not in ['y', 'yes']:
            print("\nThank you for using Codveda Crypto Tracker! Goodbye! 👋")
            time.sleep(1)
            break

if __name__ == "__main__":
    main()
