def run_trade(cfg):
    mode = cfg.get("mode", "essence")
    if mode == "essence":
        print("🌱 Pure Essence strategy running...")
        # TODO: add risk-managed trading logic
    elif mode == "god":
        print("⚡ GOD MODE unleashed...")
        # TODO: add aggressive trading logic
    else:
        print("❓ Unknown mode:", mode)
