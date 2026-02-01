import MetaTrader5 as mt5

def connect():
    if not mt5.initialize():
        raise RuntimeError("MT5 initialization failed")

    account = mt5.account_info()
    if account is None:
        raise RuntimeError("No MT5 account found")

    print(f"Connected to MT5 | Balance: {account.balance}")
    return True

def shutdown():
    mt5.shutdown()
