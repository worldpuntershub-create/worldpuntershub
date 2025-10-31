# tracking/roi_calculator.py
import csv, os
BETS_LOG = 'data/bets_log.csv'
def calculate_roi():
    total_staked = 0.0
    total_returned = 0.0
    wins = 0
    losses = 0
    if not os.path.exists(BETS_LOG):
        return {'total_staked':0,'total_returned':0,'roi_percent':0,'wins':0,'losses':0}
    with open(BETS_LOG,'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            stake = float(row.get('stake') or 0)
            total_staked += stake
            if row.get('status') == 'win':
                total_returned += float(row.get('potential_return') or 0)
                wins += 1
            elif row.get('status') == 'loss':
                losses += 1
    roi = ((total_returned - total_staked) / total_staked * 100) if total_staked > 0 else 0.0
    return {'total_staked':round(total_staked,2),'total_returned':round(total_returned,2),'roi_percent':round(roi,2),'wins':wins,'losses':losses}
