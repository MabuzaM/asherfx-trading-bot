import MetaTrader5 as mt5

RISK_PERCENT = 1.0

def calculate_lot(symbol, stop_pips):
    account = mt5.account_info()
    balance = account.balance
    risk_amount = balance * (RISK_PERCENT / 100)

    symbol_info = mt5.symbol_info(symbol)
    pip_value = symbol_info.trade_tick_value

    lot = risk_amount / (stop_pips * pip_value)
    return round(lot, 2)
