# tracking/report_generator.py
from tracking.roi_calculator import calculate_roi
from integrations.email_sender import send_email_html
import config, os, json

def generate_daily_html(sample=False):
    # If sample=True, produce realistic dummy stats
    if sample:
        stats = {'NBA':{'wins':3,'losses':1,'roi':42}, 'EPL':{'wins':2,'losses':1,'roi':25}, 'Overall':{'roi':35}}
        challenge = {'day':2,'balance':96,'start':50,'percent':92}
        html = f"""<html><body>
        <h2>WorldPuntersHub - Daily Performance</h2>
        <h3>Summary</h3>
        <p>NBA: {stats['NBA']['wins']}/{stats['NBA']['wins']+stats['NBA']['losses']} wins (ROI +{stats['NBA']['roi']}%)</p>
        <p>EPL: {stats['EPL']['wins']}/{stats['EPL']['wins']+stats['EPL']['losses']} wins (ROI +{stats['EPL']['roi']}%)</p>
        <p><b>Overall ROI:</b> +{stats['Overall']['roi']}%</p>
        <h3>$50 → $12K Challenge</h3>
        <p>Day {challenge['day']} — Current Balance: ${challenge['balance']} (Start ${challenge['start']}) — +{challenge['percent']}%</p>
        <hr>
        <h3>Top Multis Cashed</h3>
        <ul>
          <li>$45-1 NBA multi</li>
          <li>$25-1 EPL multi</li>
        </ul>
        <p>Slips are sent to members via email and posted to Discord (channel updates).</p>
        </body></html>"""
        return html
    else:
        stats = calculate_roi()
        html = f"""<html><body>
        <h2>WorldPuntersHub - Daily Performance</h2>
        <p>Total Staked: ${stats['total_staked']}</p>
        <p>Total Returned: ${stats['total_returned']}</p>
        <p>ROI: {stats['roi_percent']}%</p>
        <p>Wins: {stats['wins']} Losses: {stats['losses']}</p>
        </body></html>"""
        return html

def send_daily_report(recipients=None, sample=False):
    html = generate_daily_html(sample=sample)
    send_email_html('WorldPuntersHub - Daily Report', html, recipients or [config.GMAIL_SENDER])
