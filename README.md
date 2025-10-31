WorldPuntersHub v2 - AI Betting Bot
==================================

This package contains a Render-ready AI Betting Bot for WorldPuntersHub.
It includes:
- OddsAPI integration (your key embedded in config.py and .env)
- ML model scaffold (train_model.py)
- Bet generator for singles/multis/SGMs
- Email delivery via Gmail SMTP
- Scheduled daily report (sample)
- Render deployment file (render.yaml)

Important:
- Replace SMTP_PASSWORD with a Gmail App Password.
- Do NOT commit credentials to git. Use Render's environment variables for production secrets.
- This starter package is modular and intended for further development and testing.
