# FII/DII daily creative automation

## Setup (once)
    pip install -r requirements.txt
    playwright install chromium

## Run
    python main.py                # live NSE data -> output/FII_DII_YYYY-MM-DD.png
    python main.py sample.json    # test with fixed data

## Artwork
Export from Figma into templates/default/ : logo.png, hero.png (bull + bear + rupee, transparent PNG).
Adjust .logo / .hero position in template.html if needed.

## Schedule (NSE publishes provisional data ~6-7 PM IST; Mon-Fri)
Linux/Mac cron (server in IST):   30 19 * * 1-5  cd /path/fiidii && python main.py
Windows Task Scheduler: daily trigger 7:30 PM, action: python main.py, start in this folder.
Skip NSE holidays: the script's date comes from NSE, so on a holiday you will get the previous day's data -
add a check if you want (compare data['date'] with today).

## Monthly redesign
Copy templates/default -> templates/january, edit template.html + images, set ACTIVE_TEMPLATE = "january" in config.py.
Placeholders: {{DATE}} {{DII_BUY}} {{DII_SELL}} {{FII_BUY}} {{FII_SELL}} {{NET}} {{BASE}}
