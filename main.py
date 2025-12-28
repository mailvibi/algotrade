import logging
import os
import urllib.request as rq

import pandas as pd

import volume

# logging.basicConfig(level=logging.DEBUG)
lg = logging.getLogger()


def import_stock_list():
    CSVFILE = "nasdaq_screener_1728587272082.csv"
    sl_csv_file = os.path.join("nasdaq_list", CSVFILE)
    sl = pd.read_csv(sl_csv_file)
    #    lg.debug(repr(sl))
    return sl


def get_stock_list():
    nasdaq_url = "https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqlisted.txt"
    #    other_url = "https://www.nasdaqtrader.com/dynamic/SymDir/otherlisted.txt"
    (nasdaq_file, _) = rq.urlretrieve(nasdaq_url)
    #    (other_file, _) = rq.urlretrieve(other_url)
    df_n = pd.read_csv(nasdaq_file, sep="|")
    #    df_o = pd.read_csv(other_file, sep="|")
    return df_n


if __name__ == "__main__":
    sl = import_stock_list()
    sl = get_stock_list()
    for s in sl["Symbol"]:
        print(s)
        volume.check_price_volume_for_period([s], "5d")
