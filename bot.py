from mt5_connector import connect, shutdown
from market_data import detect_symbols, get_candles
from ict_orderblocks import detect_order_blocks
import MetaTrader5 as mt5

if __name__ == "__main__":
    connect()
    symbols = detect_symbols()

    for pair, symbol in symbols.items():
        df = get_candles(symbol, mt5.TIMEFRAME_M15)
        print(pair, df.tail(1))

    shutdown()

#test order block detection
connect()
symbols = detect_symbols()

symbol = symbols["EURUSD"]
df_h1 = get_candles(symbol, mt5.TIMEFRAME_H1, 300)

obs = detect_order_blocks(df_h1)
for ob in obs[-5:]:
    print(ob)

shutdown()
