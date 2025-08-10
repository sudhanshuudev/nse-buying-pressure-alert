
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dummy NSE live data fetch function
def get_buying_pressure():
    # In real deployment, replace with NSE API call & logic
    # Example: higher buy quantity vs sell quantity
    return [
        {"symbol": "RELIANCE", "buy_pressure": 75},
        {"symbol": "TCS", "buy_pressure": 60},
        {"symbol": "INFY", "buy_pressure": 40},
    ]

@app.get("/buying-pressure")
def buying_pressure():
    return get_buying_pressure()
