import sys, json
from fetch_data import fetch
from render import render

if __name__ == "__main__":
    # `python main.py sample.json` renders from a file (for testing); no args = live NSE data
    data = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else fetch()
    print("Data:", data)
    print("Saved:", render(data))
