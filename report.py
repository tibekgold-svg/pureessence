import requests

def send_report(cfg):
    alerts = cfg.get("alerts", {})
    msg = "📊 Whiterock Autobot running report..."

    # Telegram
    token = alerts.get("telegram_token")
    chat_id = alerts.get("telegram_chat_id")
    if token and chat_id:
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        requests.post(url, data={"chat_id": chat_id, "text": msg})

    # Email (placeholder)
    if alerts.get("email"):
        print("📧 Email report would be sent to:", alerts["email"])
