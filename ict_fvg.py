#detect fair value gaps (FVG)

def detect_fvg(df):
    fvg_list = []

    for i in range(2, len(df)):
        c1 = df.iloc[i - 2]
        c3 = df.iloc[i]

        # Bullish FVG
        if c1['high'] < c3['low']:
            fvg_list.append({
                "type": "bullish",
                "time": df.index[i],
                "low": c1['high'],
                "high": c3['low']
            })

        # Bearish FVG
        elif c1['low'] > c3['high']:
            fvg_list.append({
                "type": "bearish",
                "time": df.index[i],
                "low": c3['high'],
                "high": c1['low']
            })

    return fvg_list

import MetaTrader5 as mt5
from market_data import get_candles

TIMEFRAMES = {
    "H4": mt5.TIMEFRAME_H4,
    "H1": mt5.TIMEFRAME_H1,
    "M30": mt5.TIMEFRAME_M30,
    "M15": mt5.TIMEFRAME_M15
}

def get_all_fvgs(symbol):
    all_fvgs = {}

    for tf_name, tf in TIMEFRAMES.items():
        df = get_candles(symbol, tf, 300)
        if df is None or len(df) < 10:
            continue

        all_fvgs[tf_name] = detect_fvg(df)

    return all_fvgs

