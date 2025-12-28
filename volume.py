import time

import yfinance as yf

import myticker


def get_current_price(ticker_name):
    tkr = yf.Tickers(ticker_name)
    return tkr.tickers[ticker_name].info["currentPrice"]


def display_prices(tnames):
    prev_price = None
    dollar_to_euro_conv_factor = 0.9442
    tname_to_price = dict()
    for tname in tnames:
        tname_to_price[tname] = 0
    while True:
        time.sleep(1)
        for tname in tnames:
            p = get_current_price(tname)
            #            print("price = ", {p}, tname)
            if tname_to_price[tname] == p:
                continue
            tname_to_price[tname] = p
            print(
                "Current Price of ",
                tname,
                "Dollar :",
                p,
                ", Euro",
                p * dollar_to_euro_conv_factor,
            )


def report_price_volume_increment(tkr, f, printer=None):
    prev_vol = f["Volume"].iloc[0]
    prev_close = f["Close"].iloc[0]
    #    print("*" * 50)
    #    print(f)
    #    print("*" * 50)
    for i in range(1, len(f["Volume"])):
        cur_vol = f["Volume"].iloc[i]
        cur_close = f["Close"].iloc[i]
        if cur_close > prev_close and cur_vol > prev_vol:
            print("Possible increment on ", f.index[i])
            print(
                "prev_vol = ",
                prev_vol,
                ", prev_close = ",
                prev_close,
                ",cur_vol = ",
                cur_vol,
                ",cur_close = ",
                cur_close,
            )
        prev_vol = f["Volume"].iloc[i]
        prev_close = f["Close"].iloc[i]


def check_price_volume(tickers, period, interval):
    for ticker in tickers:
        print("*" * 20, ticker, "*" * 20)
        t = yf.Ticker(ticker)
        print("--" * 20)
        if t is not None:
            h = t.history(period, interval=interval)
            if not h.empty:
                report_price_volume_increment(ticker, h)


def check_price_volume_for_period(tickers, period):
    check_price_volume(tickers, period, "1d")


if __name__ == "__main__":
    tkrs = myticker.get_mytickers()
    # check_price_volume_for_period(["AVGO", "NOW", "MU", "CRM"], "6mo")
    check_price_volume_for_period(tkrs, "5d")
