import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_URL = "https://testnet.binancefuture.com"
    API_KEY = os.getenv("BINANCE_API_KEY")
    API_SECRET = os.getenv("BINANCE_API_SECRET")

    @staticmethod
    def validate():
        if not Config.API_KEY or not Config.API_SECRET:
            raise ValueError("Missing Binance API credentials in .env file")

print("API KEY FROM ENV:", repr(Config.API_KEY))
print("SECRET FROM ENV:", repr(Config.API_SECRET))
print("KEY LENGTH:", len(Config.API_KEY) if Config.API_KEY else None)