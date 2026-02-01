from mt5_connector import connect
from market_data import detect_symbols, get_candles
from ict_orderblocks import detect_order_blocks
from ict_fvg import get_all_fvgs
from strategy import confirmation_entry
from news_filter import get_forex_factory_news, news_block
from session_filter import in_session
from fundamental_bias import build_currency_bias, aligned_bias
from mt5_connector import shutdown
import MetaTrader5 as mt5
from trade_executor import place_market_order


import time

# if __name__ == "__main__":
#     connect()
#     symbols = detect_symbols()

#     for pair, symbol in symbols.items():
#         df = get_candles(symbol, mt5.TIMEFRAME_M15)
#         print(pair, df.tail(1))

#     shutdown()

# #test order block detection
# connect()
# symbols = detect_symbols()

# symbol = symbols["EURUSD"]
# df_h1 = get_candles(symbol, mt5.TIMEFRAME_H1, 300)

# obs = detect_order_blocks(df_h1)
# for ob in obs[-5:]:
#     print(ob)

# shutdown()


#test fvg detection
# connect()
# symbols = detect_symbols()

# symbol = symbols["GBPUSD"]
# fvgs = get_all_fvgs(symbol)

# for tf, gaps in fvgs.items():
#     print(tf, gaps[-2:])

# shutdown()




connect()
symbols = detect_symbols()

while True:
    if not in_session():
        time.sleep(60)
        continue

    news = get_forex_factory_news()
    fundamental = build_currency_bias(news)

    for pair, symbol in symbols.items():
        if news_block(pair, news):
            continue

        df_h1 = get_candles(symbol, mt5.TIMEFRAME_H1)
        df_m15 = get_candles(symbol, mt5.TIMEFRAME_M15)

        obs = detect_order_blocks(df_h1)
        fvgs = get_all_fvgs(symbol)

        if not obs or not fvgs.get("M15"):
            continue

        ob = obs[-1]
        fvg = fvgs["M15"][-1]

        bias = ob["type"]
        if not aligned_bias(pair, bias, fundamental):
            continue

        if confirmation_entry(df_m15, ob, fvg, bias):
            print(f"🔥 TRADE SIGNAL: {pair} {bias.upper()}")

            # automatic trade execution
            place_market_order(symbol, bias, ob)

    time.sleep(60)

