#detect swings and order blocks based on break of structure (BOS)
import pandas as pd

def find_swings(df, lookback=2):
    swings_high = []
    swings_low = []

    for i in range(lookback, len(df) - lookback):
        high = df['high'].iloc[i]
        low = df['low'].iloc[i]

        if high == max(df['high'].iloc[i - lookback:i + lookback + 1]):
            swings_high.append((df.index[i], high))

        if low == min(df['low'].iloc[i - lookback:i + lookback + 1]):
            swings_low.append((df.index[i], low))

    return swings_high, swings_low

# Detect order blocks based on break of structure (BOS)
def detect_order_blocks(df):
    swings_high, swings_low = find_swings(df)

    order_blocks = []

    for i in range(2, len(df)):
        close = df['close'].iloc[i]
        time = df.index[i]

        # Bullish BOS
        for sh_time, sh_price in swings_high:
            if time > sh_time and close > sh_price:
                # find last down candle before BOS
                for j in range(i - 1, 0, -1):
                    if df['close'].iloc[j] < df['open'].iloc[j]:
                        ob = {
                            "type": "bullish",
                            "time": df.index[j],
                            "high": df['high'].iloc[j],
                            "low": df['low'].iloc[j]
                        }
                        order_blocks.append(ob)
                        break
                break

        # Bearish BOS
        for sl_time, sl_price in swings_low:
            if time > sl_time and close < sl_price:
                # find last up candle before BOS
                for j in range(i - 1, 0, -1):
                    if df['close'].iloc[j] > df['open'].iloc[j]:
                        ob = {
                            "type": "bearish",
                            "time": df.index[j],
                            "high": df['high'].iloc[j],
                            "low": df['low'].iloc[j]
                        }
                        order_blocks.append(ob)
                        break
                break

    return order_blocks
