import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime
import pytz

MAJORS = [
    "EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "NZDUSD",
    "GBPJPY", "AUDJPY", "NZDJPY", "USDCAD", "USDCHF"
]

def detect_symbols():
    symbols = mt5.symbols_get()
    available = [s.name for s in symbols]

    detected = {}
    for pair in MAJORS:
        for s in available:
            if s.startswith(pair):
                detected[pair] = s
                break

    return detected

#Fetching candle data (H1 and )
TIMEZONE = pytz.utc

def get_candles(symbol, timeframe, bars=300):
    rates = mt5.copy_rates_from_pos(symbol, timeframe, 0, bars)
    if rates is None:
        return None

    df = pd.DataFrame(rates)
    df['time'] = pd.to_datetime(df['time'], unit='s')
    df.set_index('time', inplace=True)
    return df


#Usage example
symbol = "EURUSD"
df_h1 = get_candles(symbol, mt5.TIMEFRAME_H1)
df_m15 = get_candles(symbol, mt5.TIMEFRAME_M15)
