def is_engulfing(prev, curr, direction):
    if direction == "bullish":
        return (
            curr['close'] > curr['open'] and
            curr['open'] < prev['close'] and
            curr['close'] > prev['open']
        )
    else:
        return (
            curr['close'] < curr['open'] and
            curr['open'] > prev['close'] and
            curr['close'] < prev['open']
        )

def inside_zone(candle, zone):
    return candle['low'] >= zone['low'] and candle['high'] <= zone['high']

def confirmation_entry(df_m15, order_block, fvg, bias):
    if len(df_m15) < 3:
        return False

    prev = df_m15.iloc[-2]
    curr = df_m15.iloc[-1]

    if not inside_zone(curr, order_block):
        return False

    if not inside_zone(curr, fvg):
        return False

    if not is_engulfing(prev, curr, bias):
        return False

    return True

