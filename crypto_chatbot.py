# crypto_chatbot.py
# CryptoBuddy: A simple rule-based cryptocurrency advisor chatbot.
#by Aimtech
import sys
import time
import random

crypto_db = {
    "Bitcoin": {
        "symbol": "BTC",
        "price_trend": "rising",
        "market_cap": "high",
        "energy_use": "high",
        "sustainability_score": 3.0
    },
    "Ethereum": {
        "symbol": "ETH",
        "price_trend": "stable",
        "market_cap": "high",
        "energy_use": "medium",
        "sustainability_score": 6.0
    },
    "Cardano": {
        "symbol": "ADA",
        "price_trend": "rising",
        "market_cap": "medium",
        "energy_use": "low",
        "sustainability_score": 8.0
    },
    "Polkadot": {
        "symbol": "DOT",
        "price_trend": "falling",
        "market_cap": "medium",
        "energy_use": "low",
        "sustainability_score": 7.0
    },
    "Solana": {
        "symbol": "SOL",
        "price_trend": "rising",
        "market_cap": "medium",
        "energy_use": "medium",
        "sustainability_score": 5.5
    }
}

BOT_NAME = "AimCrypto"

def breathe_print(text, delay=0.02):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()

def find_most_sustainable(db):
    return max(db.keys(), key=lambda k: db[k]["sustainability_score"])

def find_trending_up(db):
    return [k for k, v in db.items() if v["price_trend"] == "rising"]

def recommend_for_growth(db):
    candidates = [k for k,v in db.items() if v["price_trend"]=="rising"]
    if not candidates:
        caps_order = {"high": 3, "medium": 2, "low": 1}
        return max(db.keys(), key=lambda k: caps_order[db[k]["market_cap"]])
    def score(k):
        v = db[k]
        score = 0
        if v["market_cap"] == "high":
            score += 2
        if v["market_cap"] == "medium":
            score += 1
        score += v["sustainability_score"] / 10
        return score
    return max(candidates, key=score)

def is_user_asking_about_sustainability(text):
    keywords = ["sustain", "eco", "environment", "green", "energy"]
    return any(k in text.lower() for k in keywords)

def is_user_asking_about_trend(text):
    keywords = ["trend", "trending", "rising", "falling", "up", "down", "growth"]
    return any(k in text.lower() for k in keywords)

def is_user_asking_for_specific_coin(text, db):
    txt = text.lower()
    for coin in db.keys():
        if coin.lower() in txt or db[coin]["symbol"].lower() in txt:
            return coin
    return None

def show_coin_info(coin):
    v = crypto_db[coin]
    return f"{coin} ({v['symbol']}): trend={v['price_trend']}, market_cap={v['market_cap']}, energy_use={v['energy_use']}, sustainability_score={v['sustainability_score']}/10"

def main():
    breathe_print(f"Hello! 👋 I'm {BOT_NAME}. Ask me about sustainable or trending cryptos!")
    print("Disclaimer: Aimtech is not responsible for any loses Crypto is risky. Do your own research (DYOR).")
    while True:
        try:
            user = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if user.lower() in ["exit", "quit", "bye"]:
            print("CryptoBuddy: Goodbye! Trade safe. 👋")
            break

        specific = is_user_asking_for_specific_coin(user, crypto_db)
        if specific:
            print("CryptoBuddy:", show_coin_info(specific))
            continue

        if is_user_asking_about_sustainability(user):
            best = find_most_sustainable(crypto_db)
            print(f"CryptoBuddy: Invest in {best}! 🌱 Most sustainable with score {crypto_db[best]['sustainability_score']}/10.")
            continue

        if is_user_asking_about_trend(user):
            trending = find_trending_up(crypto_db)
            if trending:
                print("CryptoBuddy: Trending up:", ", ".join(trending))
                rec = recommend_for_growth(crypto_db)
                print(f"CryptoBuddy: For long-term growth, consider {rec}.")
            else:
                print("CryptoBuddy: No rising trends right now.")
            continue

        if "recommend" in user.lower() or "best" in user.lower():
            rec = recommend_for_growth(crypto_db)
            print(f"CryptoBuddy: I recommend {rec} ({crypto_db[rec]['symbol']}).")
            continue

        print("CryptoBuddy: Sorry, I didn't understand. Try asking about 'sustainable' or 'trending'.")

if __name__ == "__main__":
    main()
