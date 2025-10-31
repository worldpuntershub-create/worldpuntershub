# ai_engine/data_fetcher.py
# Fetch odds from TheOddsAPI (https://the-odds-api.com/)
import requests
import config, os
from urllib.parse import urlencode

BASE = config.ODDS_API_BASE
API_KEY = os.getenv('ODDS_API_KEY') or config.ODDS_API_KEY

def get_sports():
    url = f"{BASE}/sports?apiKey={API_KEY}"
    r = requests.get(url)
    r.raise_for_status()
    return r.json()

def get_odds(sport_key, region='us', markets=['h2h','spreads','totals']):
    params = {
        'apiKey': API_KEY,
        'regions': region,
        'markets': ','.join(markets),
        'oddsFormat': 'decimal'
    }
    url = f"{BASE}/sports/{sport_key}/odds?" + urlencode(params)
    r = requests.get(url)
    r.raise_for_status()
    return r.json()
