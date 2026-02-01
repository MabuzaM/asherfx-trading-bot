import MetaTrader5 as mt5
from datetime import datetime
import pytz

UTC = pytz.utc

def prepare_symbol(symbol):
    info = mt5.symbol_info(symbol)
    if info is None:
        raise RuntimeError(f"Symbol {symbol} not found")

    if not info.visible:
        if not mt5.symbol_select(symbol, True):
            raise RuntimeError(f"Failed to select symbol {symbol}")

    return info


def calculate_sl_tp(ob, entry_price, direction, rr=2.0):
    if direction == "bullish":
        sl = ob["low"]
        risk = entry_price - sl
        tp = entry_price + risk * rr
    else:
        sl = ob["high"]
        risk = sl - entry_price
        tp = entry_price - risk * rr

    return sl, tp


def calculate_lot(symbol, entry, sl, risk_percent=1.0):
    acc = mt5.account_info()
    info = mt5.symbol_info(symbol)

    risk_amount = acc.balance * (risk_percent / 100)
    point_value = info.trade_tick_value / info.trade_tick_size

    stop_distance = abs(entry - sl)
    lot = risk_amount / (stop_distance * point_value)

    lot = max(info.volume_min, min(lot, info.volume_max))
    lot = round(lot, info.volume_digits)

    return lot


def place_market_order(symbol, direction, ob, rr=2.0):
    prepare_symbol(symbol)

    tick = mt5.symbol_info_tick(symbol)
    entry_price = tick.ask if direction == "bullish" else tick.bid

    sl, tp = calculate_sl_tp(ob, entry_price, direction, rr)
    volume = calculate_lot(symbol, entry_price, sl)

    order_type = mt5.ORDER_TYPE_BUY if direction == "bullish" else mt5.ORDER_TYPE_SELL

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": volume,
        "type": order_type,
        "price": entry_price,
        "sl": sl,
        "tp": tp,
        "deviation": 20,
        "magic": 20250201,
        "comment": "ICT_BOS_FVG_BOT",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request)

    if result.retcode != mt5.TRADE_RETCODE_DONE:
        print("❌ Order failed:", result.retcode, result.comment)
        return None

    print(f"✅ ORDER PLACED: {symbol} {direction.upper()} {volume} lots")
    return result
