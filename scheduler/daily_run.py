# scheduler/daily_run.py
# This script is intended to be run on the cloud as a scheduled job (Render cron).
from tracking.report_generator import send_daily_report
import config

def run_daily():
    # For safety, run a sample report; in production, set sample=False to use real stats
    send_daily_report(recipients=[config.GMAIL_SENDER], sample=True)

if __name__ == '__main__':
    run_daily()
