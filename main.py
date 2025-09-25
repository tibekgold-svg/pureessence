import time, json
from trade import run_trade
from report import send_report

def load_config():
    with open("config.json") as f:
        return json.load(f)

def main():
    cfg = load_config()
    print(f"🚀 Autobot Whiterock started in {cfg['mode']} mode")

    while True:
        try:
            run_trade(cfg)         # core trading logic
            send_report(cfg)       # alerts / reports
        except Exception as e:
            print("❌ Error:", e)
        time.sleep(cfg.get("interval", 10))

if __name__ == "__main__":
    main()
