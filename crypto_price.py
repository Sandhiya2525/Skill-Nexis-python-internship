
# Skill Nexis - Week 4
# Task 5: Live Cryptocurrency Price Fetcher

import urllib.request
import json

def get_crypto_prices():

    url = (
        "https://api.coingecko.com/api/v3/simple/price"
        "?ids=bitcoin,ethereum,dogecoin"
        "&vs_currencies=usd"
    )

    try:
        response = urllib.request.urlopen(url)
        data = json.loads(response.read().decode())

        print("\n===== LIVE CRYPTOCURRENCY PRICES =====")

        print("Bitcoin (BTC): $", data["bitcoin"]["usd"])
        print("Ethereum (ETH): $", data["ethereum"]["usd"])
        print("Dogecoin (DOGE): $", data["dogecoin"]["usd"])

        print("\nPrices fetched successfully!")

    except Exception as e:
        print("Unable to fetch cryptocurrency prices.")
        print("Error:", e)

# Main program
get_crypto_prices()
