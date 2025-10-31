# tracking/bet_tracker.py
import csv, os, datetime
DATA_DIR = 'data'
BETS_LOG = os.path.join(DATA_DIR,'bets_log.csv')
RESULTS_LOG = os.path.join(DATA_DIR,'results.csv')

def init():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(BETS_LOG):
        with open(BETS_LOG,'w') as f:
            f.write('id,sport,type,odds,stake,potential_return,created_at,status\n')
    if not os.path.exists(RESULTS_LOG):
        with open(RESULTS_LOG,'w') as f:
            f.write('id,result,settled_at\n')

def log_bet(bet):
    init()
    with open(BETS_LOG,'a') as f:
        f.write('{id},{sport},{type},{odds},{stake},{potential_return},{created_at},open\n'.format(**bet))

def settle_bet(bet_id, result):
    # mark as win/loss and append to results
    rows = []
    with open(BETS_LOG,'r') as f:
        rows = f.readlines()
    out = []
    for r in rows:
        if r.startswith(bet_id + ','):
            parts = r.strip().split(',')
            parts[-1] = result
            out.append(','.join(parts)+'\n')
        else:
            out.append(r)
    with open(BETS_LOG,'w') as f:
        f.writelines(out)
    with open(RESULTS_LOG,'a') as f:
        f.write(f"{bet_id},{result},{datetime.datetime.utcnow().isoformat()}\n")
