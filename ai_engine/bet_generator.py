# ai_engine/bet_generator.py
from datetime import datetime
def build_single(fixture, market, odds, stake=10):
    return {
        "id": f"single_{fixture.get('id')}_{market}",
        "sport": fixture.get('sport'),
        "type": "single",
        "market": market,
        "odds": odds,
        "stake": stake,
        "potential_return": round(odds*stake,2),
        "created_at": datetime.utcnow().isoformat()
    }

def build_multi(legs, stake=10):
    total = 1.0
    for l in legs:
        total *= l['odds']
    return {
        "id": f"multi_{int(datetime.utcnow().timestamp())}",
        "type": "multi",
        "legs": legs,
        "odds": round(total,2),
        "stake": stake,
        "potential_return": round(total*stake,2),
        "created_at": datetime.utcnow().isoformat()
    }

def build_sgm(fixture, legs, stake=10):
    # SGM odds are calculated multiplicatively here
    return build_multi(legs, stake)
