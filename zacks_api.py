import requests
import json


URL_BASE='https://quote-feed.zacks.com/'

def get_info(ticker) :
    url = URL_BASE + ticker 
    res = requests.get(url)
    json_res = res.json()
    rank_text = json_res[ticker]['zacks_rank_text']
    rank = json_res[ticker]['zacks_rank']
    name = json_res[ticker]['name']
    return rank, rank_text, name

def compare_info(tickers) :
    for ticker in tickers :
        rank, rank_text, name = get_info(ticker)
        print(f"{ticker} ({name}) -> {rank}, {rank_text}")

tickers=["KO", "C"]
compare_info(tickers)

