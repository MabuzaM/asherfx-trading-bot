from mt5_connector import connect, shutdown
from market_data import detect_symbols, get_candles
import MetaTrader5 as mt5

if __name__ == "__main__":
    connect()
    symbols = detect_symbols()

    for pair, symbol in symbols.items():
        df = get_candles(symbol, mt5.TIMEFRAME_M15)
        print(pair, df.tail(1))

    shutdown()
