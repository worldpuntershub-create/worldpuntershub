# main.py - entrypoint for WorldPuntersHub v2 (demo)
from ai_engine.data_fetcher import get_sports, get_odds
from ai_engine.bet_generator import build_single, build_multi, build_sgm
from tracking.report_generator import send_daily_report
import config, os

def demo_run():
    # Demo flow: fetch sports list (requires valid ODDS_API_KEY), build a sample SGM and send a sample report
    try:
        sports = get_sports()
        # pick one sport for demo if available
        if sports:
            sport_key = sports[0]['key']
            odds = get_odds(sport_key)
            print('Fetched odds for', sport_key)
    except Exception as e:
        print('Odds fetch failed (this environment may not have network):', e)
    # create sample bets and send sample report (sample=True)
    send_daily_report(recipients=[config.GMAIL_SENDER], sample=True)
    print('Demo complete. If SMTP configured, you will receive an email.')

if __name__ == '__main__':
    demo_run()
